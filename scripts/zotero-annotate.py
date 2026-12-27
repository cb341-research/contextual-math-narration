#!/usr/bin/env python3
"""Create page-anchored AI highlights on verified stored Zotero PDFs.

AI author: Codex (OpenAI). Actual rectangles come from Poppler word bounding
boxes. Only the verified project attachments can receive these annotations.
"""
import argparse
import json
import importlib.util
import re
import subprocess
import unicodedata
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("zotero_sync", ROOT / "scripts/zotero-sync.py")
sync = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(sync)
LIBRARY = "/users/0"
PLAN = ROOT / "literature/zotero-pdf-annotation-plan.json"
OUTPUT = ROOT / "literature/zotero-pdf-annotations.json"
PDF_RECORDS = ROOT / "literature/zotero-pdfs.json"
ZOTERO_MANIFEST = ROOT / "literature/zotero-manifest.json"


def tokens(text):
    normalized = unicodedata.normalize("NFKC", text).casefold()
    return re.findall(r"[^\W_]+", normalized)


def page_words(path, pdf_page):
    result = subprocess.run(
        ["pdftotext", "-bbox-layout", "-f", str(pdf_page), "-l", str(pdf_page), str(path), "-"],
        check=True, capture_output=True,
    )
    xml = result.stdout.decode("utf-8", errors="replace")
    xml = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", xml)
    root = ET.fromstring(xml)
    page = next(root.iter("{http://www.w3.org/1999/xhtml}page"))
    width, height = float(page.attrib["width"]), float(page.attrib["height"])
    words = []
    offset = 0
    for line_id, line in enumerate(page.iter("{http://www.w3.org/1999/xhtml}line")):
        for word in line.iter("{http://www.w3.org/1999/xhtml}word"):
            value = "".join(word.itertext())
            words.append({
                "text": value, "line": line_id, "offset": offset,
                "box": [float(word.attrib[k]) for k in ("xMin", "yMin", "xMax", "yMax")],
            })
            offset += len(value) + 1
    return width, height, words


def locate(annotation, page):
    width, height, words = page
    expected = tokens(annotation["anchor"])
    sequence, positions = [], []
    for index, word in enumerate(words):
        for token in tokens(word["text"]):
            sequence.append(token)
            positions.append(index)
    starts = [i for i in range(len(sequence) - len(expected) + 1) if sequence[i:i + len(expected)] == expected]
    if not starts:
        raise ValueError(f"Anchor not found: {annotation['anchor']}")
    occurrence = annotation.get("occurrence")
    if len(starts) > 1 and occurrence is None:
        raise ValueError(f"Anchor matched {len(starts)} passages; specify occurrence")
    start = starts[(occurrence or 1) - 1]
    selected = words[positions[start]:positions[start + len(expected) - 1] + 1]
    grouped = {}
    for word in selected:
        grouped.setdefault(word["line"], []).append(word["box"])
    rects = []
    for boxes in grouped.values():
        left, top = min(b[0] for b in boxes), min(b[1] for b in boxes)
        right, bottom = max(b[2] for b in boxes), max(b[3] for b in boxes)
        if not (0 <= left < right <= width and 0 <= top < bottom <= height):
            raise ValueError("Extracted box outside PDF page")
        rects.append([round(left, 3), round(height - bottom, 3), round(right, 3), round(height - top, 3)])
    page_index = annotation["pdf_page"] - 1
    top = min(word["box"][1] for word in selected)
    return {
        "text": " ".join(word["text"] for word in selected),
        "position": {"pageIndex": page_index, "rects": rects},
        "sort_index": f"{page_index:05d}|{selected[0]['offset']:06d}|{round(top):05d}",
        "match_count": len(starts),
    }


def verified_plan(pdf_dir):
    plan = json.loads(PLAN.read_text())["annotations"]
    records = {r["citation_key"]: r for r in json.loads(PDF_RECORDS.read_text())["records"]}
    manifest = json.loads(ZOTERO_MANIFEST.read_text())
    entries = {r["citation_key"]: r for r in manifest["records"]}
    pages = {}
    results = []
    for annotation in plan:
        record = records[annotation["citation_key"]]
        result = dict(annotation)
        if record.get("storage_status") != "verified local stored PDF":
            result.update(status="failed", error="PDF not stored")
            results.append(result)
            continue
        if entries[annotation["citation_key"]].get("stored_pdf_item_key") != record.get("attachment_key"):
            raise RuntimeError("Stored PDF attachment keys do not match the project manifest")
        pair = (annotation["citation_key"], annotation["pdf_page"])
        if pair not in pages:
            pages[pair] = page_words(pdf_dir / record["filename"], annotation["pdf_page"])
        try:
            resolved = locate(annotation, pages[pair])
            result.update(resolved, attachment_key=record["attachment_key"], status="located")
        except ValueError as error:
            result.update(status="failed", error=str(error))
        results.append(result)
    return results


def comment_header(result):
    return f"🤖 Codex (OpenAI) — {result['id']}"


def comment_details(result):
    return "\n".join((
        f"Research question: {result['research_question']}",
        f"Why highlighted: {result['why_highlighted']}",
        f"Project relevance and check: {result['project_relevance']}",
    ))


def source_locator(result):
    return f"Source PDF page {result['pdf_page']} (page label {result['printed_label']})."


def comment(result):
    return "\n\n".join((
        comment_header(result), comment_details(result),
        f"Evidence and limitations: {result['comment']}", source_locator(result),
    ))


def enrich_comment(result, current):
    details = comment_details(result)
    if details in current:
        return current
    original = "\n".join((comment_header(result), result["comment"], source_locator(result)))
    if current == original:
        return comment(result)
    # Preserve any reader edits to the previous AI-authored comment.
    return current + "\n\n" + details


def annotation_payload(result):
    return {
        "itemType": "annotation",
        "parentItem": result["attachment_key"],
        "annotationType": "highlight",
        "annotationText": result["text"],
        "annotationComment": comment(result),
        "annotationColor": "#2ea8e5",
        "annotationPageLabel": str(result["printed_label"]),
        "annotationSortIndex": result["sort_index"],
        "annotationPosition": json.dumps(result["position"], separators=(",", ":")),
        "tags": [{"tag": "AI annotation: Codex (OpenAI)"}],
        "relations": {},
    }


def save(results):
    OUTPUT.write_text(json.dumps({
        "attribution": "🤖 Codex (OpenAI), AI author. Highlights anchored in downloaded source PDFs.",
        "notes": "Word rectangles derived from Poppler page coordinates. Sort offsets approximate PDF reader character order.",
        "annotations": results,
    }, ensure_ascii=False, indent=2) + "\n")


def apply(results, only=None):
    api = sync.LocalAPI()
    manifest = json.loads(ZOTERO_MANIFEST.read_text())
    route = f"{LIBRARY}/collections/{manifest['literature_collection_key']}/items/top"
    filed, headers = api.request("GET", route)
    version = headers.get("Last-Modified-Version")
    filed_keys = {item["key"] for item in filed}
    entries = {r["citation_key"]: r for r in manifest["records"]}
    changes = []
    expected_comments = {}
    tag_query = urllib.parse.urlencode({"itemType": "annotation", "tag": "AI annotation: Codex (OpenAI)"})
    tagged_path = LIBRARY + "/items?" + tag_query
    existing_by_attachment = {}
    for item in api.get(tagged_path):
        existing_by_attachment.setdefault(item["data"].get("parentItem"), []).append(item)
    checked_attachments = set()
    for result in results:
        if result["status"] != "located":
            continue
        key = result["attachment_key"]
        if key not in checked_attachments:
            attachment = api.get(f"{LIBRARY}/items/{key}")["data"]
            if attachment.get("parentItem") != entries[result["citation_key"]]["zotero_item_key"] or attachment.get("parentItem") not in filed_keys:
                raise RuntimeError("Annotation target outside verified project collection")
            checked_attachments.add(key)
        if only and result["id"] != only:
            continue
        matches = [c for c in existing_by_attachment.get(key, [])
                   if comment_header(result) in c["data"].get("annotationComment", "")]
        if len(matches) > 1:
            raise RuntimeError(f"Duplicate annotations for {result['id']}")
        if not matches:
            changes.append(annotation_payload(result))
            expected_comments[result["id"]] = comment(result)
            continue
        existing = matches[0]
        data = existing["data"]
        if data["annotationType"] != "highlight" or json.loads(data["annotationPosition"]) != result["position"]:
            raise RuntimeError(f"Annotation position or type mismatch for {result['id']}")
        current = data["annotationComment"]
        updated = enrich_comment(result, current)
        expected_comments[result["id"]] = updated
        if updated != current:
            changes.append({"key": existing["key"], "version": existing["version"], "annotationComment": updated})
    print(f"{len(changes)} highlights or comments require updates.", flush=True)
    if changes:
        for offset in range(0, len(changes), 50):
            api.write(LIBRARY + "/items", changes[offset:offset + 50], version)
            if offset + 50 < len(changes):
                _, headers = api.request("GET", route)
                version = headers.get("Last-Modified-Version")
    verified_by_attachment = {}
    for item in api.get(tagged_path):
        if item["data"].get("parentItem") in checked_attachments:
            verified_by_attachment.setdefault(item["data"]["parentItem"], []).append(item)
    for result in results:
        if result["status"] != "located":
            continue
        for child in verified_by_attachment.get(result["attachment_key"], []):
            data = child["data"]
            if comment_header(result) in data.get("annotationComment", ""):
                if json.loads(data["annotationPosition"]) != result["position"]:
                    raise RuntimeError(f"Annotation position mismatch for {result['id']}")
                actual_comment = data["annotationComment"]
                if result["id"] in expected_comments and actual_comment != expected_comments[result["id"]]:
                    raise RuntimeError(f"Annotation comment verification failed for {result['id']}")
                result["zotero_annotation_key"] = child["key"]
                result["status"] = "verified PDF highlight"
                if comment_details(result) in actual_comment:
                    result["comment_status"] = "verified descriptive PDF comment"
                break
    save(results)
    by_citation = {}
    for result in results:
        if result["status"] == "verified PDF highlight":
            by_citation.setdefault(result["citation_key"], []).append(result["zotero_annotation_key"])
    for entry in manifest["records"]:
        if entry["citation_key"] in by_citation:
            entry["pdf_annotation_item_keys"] = by_citation[entry["citation_key"]]
            entry["pdf_annotation_status"] = "verified AI-marked PDF highlights"
    manifest["pdf_descriptive_annotation_count"] = sum(
        r.get("comment_status") == "verified descriptive PDF comment" for r in results
    )
    sync.save_manifest(manifest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf-dir", type=Path, default=Path("/private/tmp/narration-zotero-pdfs"))
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--only", help="Optional single annotation ID for first-pass verification")
    args = parser.parse_args()
    results = verified_plan(args.pdf_dir)
    failed = [r for r in results if r["status"] != "located"]
    for result in failed:
        print(result["id"], result["error"])
    print(f"Located {len(results)-len(failed)}/{len(results)} planned anchors.", flush=True)
    if args.apply:
        if failed:
            raise RuntimeError("Resolve every ambiguous or missing anchor before writing")
        apply(results, args.only)
        found = sum(r["status"] == "verified PDF highlight" for r in results)
        described = sum(r.get("comment_status") == "verified descriptive PDF comment" for r in results)
        print(f"Verified {found} PDF highlights and {described} descriptive comments.", flush=True)
        if args.only:
            if not any(r["id"] == args.only and r.get("comment_status") == "verified descriptive PDF comment" for r in results):
                raise RuntimeError("Requested PDF annotation remains unverified")
        elif found != len(results) or described != len(results):
            raise RuntimeError("Some PDF annotations or comments remain unverified")


if __name__ == "__main__":
    main()
