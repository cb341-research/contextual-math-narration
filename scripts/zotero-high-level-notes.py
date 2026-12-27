#!/usr/bin/env python3
"""Add and verify high-level reading notes using the authorized Zotero local API.

AI author: Codex (OpenAI). Existing research note HTML is preserved verbatim
when the structured reading section is added.
"""
import argparse
import html
import json
import runpy
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SYNC = runpy.run_path(str(ROOT / "scripts/zotero-sync.py"))
MARKER = "🤖 High-level reading note — Codex (OpenAI)"
LABELS = {
    "question": "Central question",
    "approach": "Approach",
    "findings": "Main findings",
    "relevance": "Relevance to contextual narration",
    "limitations_and_local_status": "Limitations and local reproduction status",
}


class NoteText(HTMLParser):
    def __init__(self, markup):
        super().__init__()
        self.parts = []
        self.feed(markup)

    def handle_data(self, data):
        self.parts.append(data)

    @property
    def text(self):
        return " ".join(" ".join(self.parts).split())


def reading_section(spec):
    paragraphs = [f"<h2>{MARKER}</h2>"]
    for field, label in LABELS.items():
        paragraphs.append(f"<p><strong>{label}</strong><br>{html.escape(spec[field])}</p>")
    return "".join(paragraphs)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Add missing sections and verify their contents")
    args = parser.parse_args()
    manifest = json.loads(SYNC["MANIFEST"].read_text())
    specs = json.loads((ROOT / "literature/zotero-high-level-notes.json").read_text())["records"]
    records = manifest["records"]
    assert set(specs) == {r["citation_key"] for r in records} == set(SYNC["parse_bibtex"]())
    api = SYNC["LocalAPI"]()
    library = SYNC["LIBRARY"]
    target = manifest["literature_collection_key"]
    filed, headers = api.request("GET", f"{library}/collections/{target}/items/top")
    library_version = headers.get("Last-Modified-Version")
    filed_keys = {item["key"] for item in filed}
    pending = []
    expected_texts = {}
    for entry in records:
        key = entry["citation_key"]
        note_key = entry["annotation_item_key"]
        assert entry["zotero_item_key"] in filed_keys, key
        item = api.get(f"{library}/items/{note_key}")
        data = item["data"]
        original = data["note"]
        assert data["itemType"] == "note" and data["parentItem"] == entry["zotero_item_key"], key
        assert key in original and "Codex (OpenAI)" in original, key
        section = reading_section(specs[key])
        text = NoteText(original).text
        section_text = NoteText(section).text
        if MARKER in text:
            assert text.count(MARKER) == 1 and section_text in text, f"Existing section differs: {key}"
            expected_texts[key] = text
        else:
            updated = section + original
            pending.append({"key": note_key, "version": item["version"], "note": updated})
            expected_texts[key] = NoteText(updated).text
    print(f"{len(records)} verified project notes; {len(pending)} reading sections to add.", flush=True)
    if not args.apply:
        return
    if pending:
        api.write(library + "/items", pending, library_version)
    for entry in records:
        key = entry["citation_key"]
        item = api.get(f"{library}/items/{entry['annotation_item_key']}")
        data = item["data"]
        assert data["parentItem"] == entry["zotero_item_key"], key
        assert NoteText(data["note"]).text == expected_texts[key], f"Note verification failed: {key}"
        entry["high_level_note_status"] = "verified high-level reading section"
    manifest["high_level_note_count"] = len(records)
    SYNC["save_manifest"](manifest)
    print(f"Verified high-level reading notes and original content for all {len(records)} Zotero records.", flush=True)


if __name__ == "__main__":
    main()
