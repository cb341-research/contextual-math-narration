#!/usr/bin/env python3
"""Synchronize this project's bibliography with the authorized Zotero 10 local API.

AI author: Codex (OpenAI). Uses the documented localhost API and its native
write-authorization dialog. Keys stay in process memory; no cloud API calls.
"""
import argparse
import html
import json
import re
import sys
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
LIBRARY = "/users/0"
PARENT_NAME = "RESEARCH_PROJECTS"
PROJECT_NAME = "Contextual mathematical narration"
LITERATURE_NAME = "Literature"
MANIFEST = ROOT / "literature/zotero-manifest.json"


def parse_bibtex():
    """Read the project's formatted BibTeX records (one braced field per line)."""
    text = (ROOT / "references.bib").read_text()
    blocks = re.findall(r"^@(\w+)\{([^,]+),\s*\n(.*?)^\}", text, re.M | re.S)
    records = {}
    for kind, key, body in blocks:
        fields = {}
        for line in body.splitlines():
            match = re.fullmatch(r"\s*(\w+)\s*=\s*\{(.*)\}\s*,?\s*", line)
            if not match:
                raise ValueError(f"Unrecognized BibTeX field in {key}: {line}")
            fields[match[1].lower()] = match[2]
        records[key] = {"type": kind, "citation_key": key, **fields}
    expected = re.findall(r"^@\w+\{([^,]+),", text, re.M)
    assert list(records) == expected, "BibTeX record parse incomplete"
    return records


def plain(text):
    return text.replace("\\_", "_").replace("{", "").replace("}", "").strip()


def title_key(text):
    text = unicodedata.normalize("NFKC", plain(text)).casefold()
    return " ".join(re.findall(r"\w+", text))


def doi_key(text):
    return re.sub(r"^https?://(?:dx\.)?doi\.org/", "", text.strip(), flags=re.I).casefold()


def arxiv_key(text):
    match = re.search(r"(?:arxiv\.org/(?:abs|pdf)/|arxiv\s*:\s*)(\d{4}\.\d{4,5})", text, re.I)
    return match[1] if match else ""


def url_key(text):
    return text.strip().removesuffix("/").casefold()


def creators(record, creator_type):
    output = []
    for author in re.split(r"\s+and\s+", record.get("author", "")):
        if not author.strip():
            continue
        if author.startswith("{") and author.endswith("}"):
            output.append({"creatorType": creator_type, "name": plain(author)})
        elif "," in author:
            last, first = author.split(",", 1)
            output.append({"creatorType": creator_type, "lastName": plain(last), "firstName": plain(first)})
        else:
            output.append({"creatorType": creator_type, "name": plain(author)})
    return output


class LocalAPI:
    def __init__(self):
        self.server_id = None
        self.write_key = None
        self.remember = False
        _, headers = self.request("GET", "/")
        self.server_id = headers.get("Zotero-Server-ID")
        if not self.server_id:
            raise RuntimeError("Zotero did not provide its local server ID")

    def request(self, method, path, data=None, headers=None):
        request_headers = {"Accept": "application/json", "Zotero-API-Version": "3"}
        if self.server_id:
            request_headers["Zotero-Server-ID"] = self.server_id
        if headers:
            request_headers.update(headers)
        payload = None
        if data is not None:
            payload = json.dumps(data, ensure_ascii=False).encode()
            request_headers["Content-Type"] = "application/json"
        request = urllib.request.Request(
            "http://127.0.0.1:23119/api" + path,
            data=payload, headers=request_headers, method=method,
        )
        try:
            with urllib.request.urlopen(request, timeout=180 if path == "/local/authorize" else 60) as response:
                raw = response.read()
                if path == "/":
                    return None, response.headers
                return json.loads(raw) if raw else None, response.headers
        except urllib.error.HTTPError as error:
            # Avoid printing request headers or the authorization response.
            detail = ""
            if path != "/local/authorize":
                detail = error.read().decode("utf-8", errors="replace")[:400]
            raise RuntimeError(f"Zotero {method} {path}: HTTP {error.code} {detail}") from None

    def get(self, path):
        return self.request("GET", path)[0]

    def authorize(self):
        print("Zotero will ask for local write authorization. Please approve the scoped project operation.", flush=True)
        response, _ = self.request("POST", "/local/authorize", {"appName": "Codex (OpenAI) — Contextual mathematical narration"})
        self.write_key = response["key"]
        self.remember = response.get("remember", False)

    def write(self, path, data, version=None):
        if self.write_key is None:
            self.authorize()
        headers = {"Zotero-API-Key": self.write_key}
        if version is None:
            headers["Zotero-Write-Token"] = uuid.uuid4().hex
        else:
            headers["If-Unmodified-Since-Version"] = version
        try:
            result, _ = self.request("POST", path, data, headers)
        finally:
            if not self.remember:
                self.write_key = None
        failed = result.get("failed", {}) if isinstance(result, dict) else {}
        if failed:
            # Project items only. Keep failure details, then verify actual records.
            print("Individual writes failed:", json.dumps(failed, ensure_ascii=False), flush=True)
        return result


def collection(api, name, parent, create):
    collections = api.get(LIBRARY + "/collections")
    matches = [r["data"] for r in collections if r["data"]["name"] == name and (r["data"].get("parentCollection") or False) == parent]
    if len(matches) > 1:
        raise RuntimeError(f"Ambiguous collection name {name!r} under {parent!r}")
    if matches:
        return matches[0]
    if not create:
        return None
    api.write(LIBRARY + "/collections", [{"name": name, "parentCollection": parent}])
    found = collection(api, name, parent, False)
    if not found:
        raise RuntimeError(f"Collection creation did not verify: {name}")
    print(f"Created collection {name}: {found['key']}", flush=True)
    return found


def find_existing(record, items, target):
    title = title_key(record.get("title", ""))
    doi = doi_key(record.get("doi", ""))
    arxiv = record.get("eprint", "").split("v")[0]
    url = url_key(record.get("url", ""))
    candidates = []
    for item in items:
        d = item["data"]
        if d.get("itemType") in {"note", "attachment", "annotation"}:
            continue
        priority = 0
        if doi and doi == doi_key(d.get("DOI", "")):
            priority = 4
        elif arxiv and arxiv_key(" ".join([d.get("url", ""), d.get("archiveID", ""), d.get("extra", "")])) == arxiv:
            priority = 3
        elif url and url == url_key(d.get("url", "")):
            priority = 2
        elif title and title == title_key(d.get("title", "")):
            priority = 1
        if priority:
            candidates.append((priority, item))
    if not candidates:
        return None
    max_priority = max(p for p, _ in candidates)
    matches = [item for p, item in candidates if p == max_priority]
    # Prefer an item already filed in the project, then an existing record with
    # child attachments/notes. This adds membership only; duplicates are never deleted.
    return max(matches, key=lambda item: (
        target in item["data"].get("collections", []) if target else False,
        item.get("meta", {}).get("numChildren", 0),
        bool(item["data"].get("DOI")),
        item["key"],
    ))


def item_type(record):
    return {
        "article": "journalArticle",
        "book": "book",
        "inproceedings": "conferencePaper",
        "techreport": "report",
    }.get(record["type"], (
        "preprint" if record.get("eprint") else
        "dataset" if record["citation_key"] in {"volbach2026corpus"} else
        "computerProgram" if "howpublished" in record else
        "document"
    ))


def new_item(api, record, target, schemas):
    kind = item_type(record)
    if kind not in schemas:
        query = urllib.parse.urlencode({"itemType": kind})
        fields = {x["field"] for x in api.get("/itemTypeFields?" + query)}
        types = {x["creatorType"] for x in api.get("/itemTypeCreatorTypes?" + query)}
        schemas[kind] = fields, "author" if "author" in types else "programmer"
    fields, creator_type = schemas[kind]
    source_note = plain(record.get("note", ""))
    howpublished = plain(record.get("howpublished", ""))
    values = {
        "title": plain(record["title"]),
        "date": plain(record.get("year", "")),
        "url": plain(record.get("url", "")),
        "DOI": plain(record.get("doi", "")),
        "citationKey": record["citation_key"],
        "publicationTitle": plain(record.get("journal", "")),
        "publisher": plain(record.get("publisher", "")),
        "ISBN": plain(record.get("isbn", "")),
        "proceedingsTitle": plain(record.get("booktitle", "")),
        "pages": plain(record.get("pages", "")),
        "volume": plain(record.get("volume", "")),
        "issue": plain(record.get("number", "")),
        "institution": plain(record.get("institution", "")),
        "reportNumber": plain(record.get("number", "")),
        "repository": "arXiv" if record.get("eprint") else "",
        "archiveID": record.get("eprint", ""),
        "extra": "\n".join(v for v in (howpublished, source_note) if v),
    }
    version = re.search(r"(?:version|release|\bv)\s*(\d+(?:\.\d+)+)", howpublished, re.I)
    if version:
        values["versionNumber"] = version[1]
    return {
        "itemType": kind,
        **{key: value for key, value in values.items() if key in fields and value},
        "creators": creators(record, creator_type),
        "collections": [target],
        "tags": [],
        "relations": {},
    }


def annotation(record, annotation_spec):
    key = record["citation_key"]
    paragraphs = [
        "<h2>🤖 Codex (OpenAI) — contextual mathematical narration</h2>",
        f"<p>Project citation key: <code>{html.escape(key)}</code></p>",
    ]
    for field in ("locator", "note"):
        if annotation_spec.get(field):
            paragraphs.append(f"<p>{html.escape(annotation_spec[field])}</p>")
    for field in ("howpublished", "note"):
        if record.get(field):
            paragraphs.append(f"<p>{html.escape(plain(record[field]))}</p>")
    if record.get("url"):
        url = html.escape(plain(record["url"]), quote=True)
        paragraphs.append(f'<p>Source: <a href="{url}">{url}</a></p>')
    paragraphs.append("<p>AI-authored research annotation. Consult the project literature and reproduction notes for actual measurements and limitations.</p>")
    return "".join(paragraphs)


def save_manifest(data):
    MANIFEST.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Create collections, records and AI-marked notes after native Zotero authorization")
    args = parser.parse_args()
    records = parse_bibtex()
    specs = json.loads((ROOT / "literature/zotero-annotations.json").read_text())["records"]
    manifest = json.loads(MANIFEST.read_text())
    api = LocalAPI()
    parent = collection(api, PARENT_NAME, False, False)
    if not parent:
        raise RuntimeError("Exact top-level RESEARCH_PROJECTS collection not found")
    project = collection(api, PROJECT_NAME, parent["key"], args.apply)
    literature = collection(api, LITERATURE_NAME, project["key"], args.apply) if project else None
    target = literature["key"] if literature else None
    items, headers = api.request("GET", LIBRARY + "/items/top")
    version = headers.get("Last-Modified-Version")
    matches = {key: find_existing(record, items, target) for key, record in records.items()}
    print(f"{len(records)} bibliography records; {sum(x is not None for x in matches.values())} matched existing items; target {target or 'not created'}", flush=True)
    if not args.apply:
        return
    assert target
    schemas = {}
    changes = []
    for key, record in records.items():
        existing = matches[key]
        if existing:
            memberships = existing["data"].get("collections", [])
            if target not in memberships:
                changes.append({"key": existing["key"], "version": existing["version"], "collections": [*memberships, target]})
        else:
            changes.append(new_item(api, record, target, schemas))
    if changes:
        api.write(LIBRARY + "/items", changes, version)
    filed = api.get(LIBRARY + f"/collections/{target}/items/top")
    manifest["parent"]["zotero_collection_key"] = parent["key"]
    manifest["project_collection_key"] = project["key"]
    manifest["literature_collection_key"] = target
    manifest["status"] = "collection created; reconciling records"
    manifest["notes"] = "Zotero 10 local write API. Exact destination and record membership verified through local API. AI notes and linked legitimate full texts checked separately."
    old_entries = {r["citation_key"]: r for r in manifest["records"]}
    reconciled = []
    children_to_create = []
    for key, record in records.items():
        item = find_existing(record, filed, target)
        previous = old_entries.get(key, {})
        preserved = previous if item and previous.get("zotero_item_key") == item["key"] else {}
        entry = {
            **preserved,
            "citation_key": key,
            "zotero_item_key": item["key"] if item else None,
            "import_status": "verified in Literature" if item else "write unverified; pending",
            "annotation_status": "pending",
        }
        reconciled.append(entry)
        if not item:
            continue
        children = api.get(LIBRARY + f"/items/{item['key']}/children")
        spec = specs.get(key, {})
        present_note = any(c["data"].get("itemType") == "note" and key in c["data"].get("note", "") and "Codex (OpenAI)" in c["data"].get("note", "") for c in children)
        if not present_note:
            children_to_create.append({"itemType": "note", "parentItem": item["key"], "note": annotation(record, spec), "tags": [], "relations": {}})
        else:
            entry["annotation_status"] = "verified AI research note"
        pdf = spec.get("pdf")
        if pdf:
            # Keep any existing legitimate PDF or linked copy. Add the exact
            # public version link only if a matching link is absent.
            has_link = any(c["data"].get("itemType") == "attachment" and url_key(c["data"].get("url", "")) == url_key(pdf) for c in children)
            if not has_link:
                children_to_create.append({"itemType": "attachment", "parentItem": item["key"], "linkMode": "linked_url", "title": "Public full text (source edition)", "url": pdf, "contentType": "application/pdf", "tags": [], "relations": {}})
            entry["fulltext_link_status"] = "verified" if has_link else "pending"
    manifest["records"] = reconciled
    save_manifest(manifest)
    if children_to_create:
        for offset in range(0, len(children_to_create), 50):
            api.write(LIBRARY + "/items", children_to_create[offset:offset + 50])
    for entry in reconciled:
        key = entry["citation_key"]
        if not entry["zotero_item_key"]:
            continue
        children = api.get(LIBRARY + f"/items/{entry['zotero_item_key']}/children")
        for c in children:
            data = c["data"]
            if data.get("itemType") == "note" and key in data.get("note", "") and "Codex (OpenAI)" in data.get("note", ""):
                entry["annotation_status"] = "verified AI research note"
                entry["annotation_item_key"] = c["key"]
            pdf = specs.get(key, {}).get("pdf")
            if pdf and data.get("itemType") == "attachment" and url_key(data.get("url", "")) == url_key(pdf):
                entry["fulltext_link_status"] = "verified"
                entry["fulltext_link_item_key"] = c["key"]
    verified = sum(r["zotero_item_key"] is not None for r in reconciled)
    annotated = sum(r["annotation_status"] == "verified AI research note" for r in reconciled)
    links = sum(r.get("fulltext_link_status") == "verified" for r in reconciled)
    stored = sum(r.get("stored_pdf_status") == "verified local stored PDF" for r in reconciled)
    highlights = sum(len(r.get("pdf_annotation_item_keys", [])) for r in reconciled)
    manifest["status"] = f"{verified}/{len(records)} bibliographic records, {annotated} AI notes, {links} public full-text links, {stored} stored PDFs, {highlights} PDF highlights verified"
    save_manifest(manifest)
    print(manifest["status"], flush=True)
    if verified != len(records) or annotated != len(records) or links != len([x for x in specs.values() if x.get("pdf")]):
        raise RuntimeError("Some records or children remain unverified; see project manifest.")


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, ValueError, urllib.error.URLError) as error:
        print(error, file=sys.stderr)
        sys.exit(1)
