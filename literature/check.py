#!/usr/bin/env python3
"""Check bibliography, notes, tags and PDF highlight provenance offline. AI author: Codex (OpenAI)."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
# Keep stable citation keys synchronized with the actual Zotero import manifest.
bib = (root / "references.bib").read_text()
citation_keys = re.findall(r"^@\w+\s*\{\s*([^,\s]+)\s*,", bib, re.MULTILINE)
manifest = json.loads((root / "literature/zotero-manifest.json").read_text())
manifest_keys = [record["citation_key"] for record in manifest["records"]]
assert citation_keys, "Bibliography contains no entries"
assert len(citation_keys) == len(set(citation_keys)), "Duplicate BibTeX citation keys"
assert len(manifest_keys) == len(set(manifest_keys)), "Duplicate manifest citation keys"
assert set(citation_keys) == set(manifest_keys), "BibTeX and Zotero manifest keys differ"
print(f"Validated {len(citation_keys)} bibliography and Zotero manifest keys.")

# Reading notes are required for research, software, model and dataset records.
reading_notes = json.loads((root / "literature/zotero-high-level-notes.json").read_text())["records"]
assert set(reading_notes) == set(citation_keys), "Reading-note coverage differs from bibliography"
required_sections = {"question", "approach", "findings", "relevance", "limitations_and_local_status"}
for key, note in reading_notes.items():
    assert set(note) == required_sections and all(value.strip() for value in note.values()), key
verified_reading_notes = []
for record in manifest["records"]:
    if record.get("high_level_note_status") == "verified high-level reading section":
        assert record["annotation_item_key"] and record["zotero_item_key"], record["citation_key"]
        verified_reading_notes.append(record["citation_key"])
    elif record["zotero_item_key"] is None:
        assert "pending" in record["import_status"] and "pending" in record.get("high_level_note_status", "pending"), record["citation_key"]
assert manifest["high_level_note_count"] == len(verified_reading_notes)
print(f"Validated {len(reading_notes)} local reading notes, including {len(verified_reading_notes)} verified in Zotero.")

# Zotero tags link every reference to a project experiment and research topic.
project_tags = json.loads((root / "literature/zotero-tags.json").read_text())["records"]
assert set(project_tags) == set(citation_keys), "Tag coverage differs from bibliography"
verified_tags = []
for record in manifest["records"]:
    key = record["citation_key"]
    tags = project_tags[key]
    assert len(tags) == len(set(tags)), key
    assert all(any(tag.startswith(prefix) for tag in tags) for prefix in ("experiment: ", "topic: ", "kind: ")), key
    if record.get("project_tag_status") == "verified project tags":
        assert record["zotero_item_key"] and record["project_tag_count"] == len(tags), key
        verified_tags.extend(tags)
    elif record["zotero_item_key"] is None:
        assert "pending" in record.get("project_tag_status", "pending"), key
assert manifest["tag_assignment_count"] == len(verified_tags)
assert manifest["unique_project_tag_count"] == len(set(verified_tags))
print(f"Validated tags for {len(project_tags)} bibliography records, including {len(verified_tags)} verified Zotero assignments.")

# Verify the committed Zotero PDF and annotation provenance offline.
pdf_records = json.loads((root / "literature/zotero-pdfs.json").read_text())["records"]
pdf_by_citation = {r["citation_key"]: r for r in pdf_records}
zotero_manifest = json.loads((root / "literature/zotero-manifest.json").read_text())
manifest_by_citation = {r["citation_key"]: r for r in zotero_manifest["records"]}
for citation, pdf in pdf_by_citation.items():
    if pdf.get("storage_status") != "verified local stored PDF":
        continue
    item = manifest_by_citation[citation]
    assert pdf["attachment_key"] == item["stored_pdf_item_key"]
    assert pdf["sha256"] == item["stored_pdf_sha256"]
pdf_annotations = json.loads((root / "literature/zotero-pdf-annotations.json").read_text())["annotations"]
verified = [a for a in pdf_annotations if a["status"] == "verified PDF highlight"]
annotation_keys = [a["zotero_annotation_key"] for a in verified]
assert len(annotation_keys) == len(set(annotation_keys))
annotation_plan = json.loads((root / "literature/zotero-pdf-annotation-plan.json").read_text())["annotations"]
plan_by_id = {a["id"]: a for a in annotation_plan}
assert len(plan_by_id) == len(annotation_plan) == len(verified)
assert set(plan_by_id) == {a["id"] for a in verified}
assert zotero_manifest["pdf_descriptive_annotation_count"] == len(verified)
for annotation in verified:
    assert annotation["comment_status"] == "verified descriptive PDF comment", annotation["id"]
    for field in ("research_question", "why_highlighted", "project_relevance"):
        assert annotation[field].strip() and annotation[field] == plan_by_id[annotation["id"]][field]
    pdf = pdf_by_citation[annotation["citation_key"]]
    item = manifest_by_citation[annotation["citation_key"]]
    assert annotation["attachment_key"] == pdf["attachment_key"]
    assert annotation["zotero_annotation_key"] in item["pdf_annotation_item_keys"]
    assert 0 <= annotation["position"]["pageIndex"] < pdf["pages"]
    assert annotation["position"]["rects"] and all(
        x0 < x1 and y0 < y1 for x0, y0, x1, y1 in annotation["position"]["rects"]
    )
print(f"Validated provenance for {len(pdf_records)} Zotero PDFs and {len(verified)} PDF highlights.")
