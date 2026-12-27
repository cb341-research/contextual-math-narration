#!/usr/bin/env python3
"""Store public source PDFs and project-authored annotations through Zotero's local API.

AI author: Codex (OpenAI). Public files are staged outside Git. Only verified
project items are changed, and the local API key stays in process memory.
"""
import argparse
import concurrent.futures
import hashlib
import importlib.util
import json
import re
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("zotero_sync", ROOT / "scripts/zotero-sync.py")
sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)
MANIFEST = ROOT / "literature/zotero-manifest.json"
PDF_RECORDS = ROOT / "literature/zotero-pdfs.json"
SOURCES = ROOT / "literature/zotero-annotations.json"
LIBRARY = "/users/0"
LOCAL_BASE = "http://127.0.0.1:23119"


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pdf_details(path):
    if not path.exists() or path.stat().st_size < 1000:
        return None
    with path.open("rb") as stream:
        if stream.read(5) != b"%PDF-":
            return None
    result = subprocess.run(["pdfinfo", str(path)], capture_output=True, text=True)
    pages = re.search(r"^Pages:\s+(\d+)", result.stdout, re.M)
    if result.returncode or not pages:
        return None
    return {
        "bytes": path.stat().st_size,
        "sha256": sha256(path),
        "md5": hashlib.md5(path.read_bytes()).hexdigest(),
        "pages": int(pages[1]),
    }


def download_sources(folder, specs):
    folder.mkdir(parents=True, exist_ok=True)

    def download(pair):
        key, spec = pair
        url = spec["pdf"]
        dest = folder / (key + ".pdf")
        details = pdf_details(dest)
        if not details:
            result = subprocess.run(
                ["curl", "-L", "--fail", "--silent", "--show-error", "--max-time", "55", "--retry", "1", "-o", str(dest), url],
                capture_output=True, text=True,
            )
            if result.returncode:
                return {"citation_key": key, "source_url": url, "status": "failed", "error": result.stderr.strip()[:250]}
            details = pdf_details(dest)
        if not details:
            return {"citation_key": key, "source_url": url, "status": "failed", "error": "Invalid PDF"}
        return {"citation_key": key, "source_url": url, "filename": dest.name, "status": "downloaded", **details}

    pairs = [(k, v) for k, v in specs.items() if v.get("pdf")]
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        return list(executor.map(download, pairs))


def raw_local_request(method, url, data=None, headers=None):
    parsed = urllib.parse.urlsplit(url)
    if parsed.scheme != "http" or parsed.hostname not in {"localhost", "127.0.0.1", "::1"} or parsed.port != 23119:
        raise RuntimeError("Refusing an upload outside the Zotero local server")
    request = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(request, timeout=120) as response:
            return response.status, response.read(), response.headers
    except urllib.error.HTTPError as error:
        # Keep API keys and one-time upload tokens out of logs.
        message = error.read().decode("utf-8", errors="replace")[:240]
        raise RuntimeError(f"Zotero local file request: HTTP {error.code} {message}") from None


def form_write(api, path, form, condition):
    if api.write_key is None:
        api.authorize()
    headers = {
        "Content-Type": "application/x-www-form-urlencoded",
        "Zotero-API-Key": api.write_key,
        "Zotero-Server-ID": api.server_id,
        "Zotero-API-Version": "3",
        **condition,
    }
    try:
        status, raw, _ = raw_local_request("POST", LOCAL_BASE + "/api" + path, urllib.parse.urlencode(form).encode(), headers)
    finally:
        if not api.remember:
            api.write_key = None
    return status, json.loads(raw) if raw else None


def upload_file(api, attachment_key, path, details):
    file_route = f"{LIBRARY}/items/{attachment_key}/file"
    condition = {"If-None-Match": "*"}
    _, authorization = form_write(api, file_route, {
        "md5": details["md5"],
        "filename": path.name,
        "filesize": details["bytes"],
        "mtime": int(path.stat().st_mtime * 1000),
    }, condition)
    if authorization.get("exists") != 1:
        target_url = urllib.parse.urljoin(LOCAL_BASE, authorization["url"])
        payload = authorization.get("prefix", "").encode() + path.read_bytes() + authorization.get("suffix", "").encode()
        status, _, _ = raw_local_request("POST", target_url, payload, {"Content-Type": authorization["contentType"]})
        if status != 201:
            raise RuntimeError(f"Local file upload returned unexpected HTTP {status}")
        status, _ = form_write(api, file_route, {"upload": authorization["uploadKey"]}, condition)
        if status != 204:
            raise RuntimeError(f"Local file registration returned unexpected HTTP {status}")
    return verify_stored_pdf(api, attachment_key, details)


def verify_stored_pdf(api, attachment_key, details):
    item = api.get(f"{LIBRARY}/items/{attachment_key}")["data"]
    if item.get("md5") != details["md5"]:
        raise RuntimeError("Zotero stored file hash does not match the downloaded PDF")
    # The local API resolves a stored attachment to its local file URL.
    _, body, _ = raw_local_request("GET", LOCAL_BASE + f"/api{LIBRARY}/items/{attachment_key}/file/view/url")
    parsed = urllib.parse.urlparse(body.decode().strip())
    if parsed.scheme != "file":
        raise RuntimeError("Zotero did not return a local stored-file URL")
    local_path = Path(urllib.request.url2pathname(parsed.path))
    if not local_path.is_file() or sha256(local_path) != details["sha256"]:
        raise RuntimeError("Zotero stored PDF cannot be independently hash-verified")
    return item


def write_records(records):
    PDF_RECORDS.write_text(json.dumps({"attribution": "🤖 Codex (OpenAI), AI assistant", "records": records}, ensure_ascii=False, indent=2) + "\n")


def stored_attachment(children, record):
    matches = [
        child for child in children
        if child["data"].get("itemType") == "attachment"
        and child["data"].get("linkMode") in {"imported_file", "imported_url"}
        and child["data"].get("filename") == record["filename"]
        and child["data"].get("url") == record["source_url"]
    ]
    if len(matches) > 1:
        raise RuntimeError(f"Multiple matching stored PDFs for {record['citation_key']}")
    return matches[0] if matches else None


def attach_sources(folder, records):
    manifest = json.loads(MANIFEST.read_text())
    entries = {entry["citation_key"]: entry for entry in manifest["records"]}
    api = sync.LocalAPI()
    filed = api.get(f"{LIBRARY}/collections/{manifest['literature_collection_key']}/items/top")
    filed_keys = {item["key"] for item in filed}
    additions = []
    for record in records:
        key = record["citation_key"]
        if record["status"] == "failed":
            continue
        parent = entries[key]["zotero_item_key"]
        if parent not in filed_keys:
            raise RuntimeError(f"Item {key} is outside the verified project literature collection")
        children = api.get(f"{LIBRARY}/items/{parent}/children")
        existing = stored_attachment(children, record)
        if not existing:
            additions.append({
                "itemType": "attachment", "parentItem": parent,
                "linkMode": "imported_url", "title": "Stored PDF (source edition)",
                "url": record["source_url"], "contentType": "application/pdf",
                "filename": record["filename"], "note": "", "tags": [], "relations": {},
            })
    if additions:
        api.write(LIBRARY + "/items", additions)
    for record in records:
        if record["status"] == "failed":
            continue
        key = record["citation_key"]
        parent = entries[key]["zotero_item_key"]
        children = api.get(f"{LIBRARY}/items/{parent}/children")
        existing = stored_attachment(children, record)
        if not existing:
            record["storage_status"] = "attachment creation unverified"
            write_records(records)
            continue
        attachment_key = existing["key"]
        record["attachment_key"] = attachment_key
        if existing["data"].get("md5") not in {None, "", record["md5"]}:
            record["storage_status"] = "different stored file exists; preserved"
            write_records(records)
            continue
        try:
            if existing["data"].get("md5") == record["md5"]:
                verify_stored_pdf(api, attachment_key, record)
            else:
                upload_file(api, attachment_key, folder / record["filename"], record)
        except RuntimeError as error:
            record["storage_status"] = str(error)
            write_records(records)
            print(key, record["storage_status"], flush=True)
            continue
        record["storage_status"] = "verified local stored PDF"
        entries[key]["stored_pdf_item_key"] = attachment_key
        entries[key]["stored_pdf_status"] = "verified local stored PDF"
        entries[key]["stored_pdf_sha256"] = record["sha256"]
        write_records(records)
        sync.save_manifest(manifest)
        print(key, attachment_key, record["storage_status"], flush=True)
    return records


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf-dir", type=Path, default=Path("/private/tmp/narration-zotero-pdfs"))
    parser.add_argument("--attach", action="store_true", help="Store the PDFs on the verified project items")
    args = parser.parse_args()
    specs = json.loads(SOURCES.read_text())["records"]
    records = download_sources(args.pdf_dir, specs)
    if PDF_RECORDS.exists():
        previous = {r["citation_key"]: r for r in json.loads(PDF_RECORDS.read_text())["records"]}
        for record in records:
            old = previous.get(record["citation_key"], {})
            if record.get("sha256") and old.get("sha256") == record["sha256"]:
                for field in ("attachment_key", "storage_status"):
                    if field in old:
                        record[field] = old[field]
    write_records(records)
    if args.attach:
        records = attach_sources(args.pdf_dir, records)
    print(f"Downloaded {sum(r['status'] == 'downloaded' for r in records)}/{len(records)} PDFs; {sum(r.get('storage_status') == 'verified local stored PDF' for r in records)} stored and verified.", flush=True)


if __name__ == "__main__":
    main()
