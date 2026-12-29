#!/usr/bin/env python3
"""Check deliverable consistency. AI author: Codex (OpenAI)."""
import ast
import hashlib
import json
import re
import subprocess
from pathlib import Path
try:
    from jsonschema import Draft202012Validator, FormatChecker
    from referencing import Registry, Resource
except ImportError as error:
    raise SystemExit("JSON Schema validation requires: python3 -m pip install -r requirements-check.txt") from error


def validate_json(instance, schema, registry=Registry()):
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema, registry=registry, format_checker=FormatChecker()).validate(instance)


root = Path(__file__).resolve().parents[1]
corpus = json.loads((root / "corpus/cases.json").read_text())
validate_json(corpus, json.loads((root / "corpus/cases.schema.json").read_text()))
cases = corpus["cases"]
case_ids = set()
for c in cases:
    assert c["id"] not in case_ids
    case_ids.add(c["id"])
    for l in ("en","de"):
        for key in ("literal","structural","semantic","contextual"):
            assert c["references"][l][key].strip(), (c["id"],l,key)
        assert l in c["context"]["prior"] and l in c["context"]["neighboring"]
results = json.loads((root / "benchmarks/results.json").read_text())["results"]
assert results
for r in results:
    assert r["case_id"] in case_ids and r["language"] in {"en","de"} and r.get("status"),r
# The literal baseline must speak the identical glyphs in all four bar cases.
literal_bar_readings = {
    "en": "vertical bar capital A vertical bar equal sign 3",
    "de": "senkrechter Strich grosses A senkrechter Strich Gleichheitszeichen 3",
}
bar_rows = [
    r for r in results
    if r["method"] == "literal" and r["case_id"] in {"c04", "c05", "c06", "c07"}
]
assert len(bar_rows) == 8, "Expected four literal bar cases in both languages"
assert all(
    r["scope"] == "none" and r["transcript"] == literal_bar_readings[r["language"]]
    for r in bar_rows
), "Literal narration must preserve glyph names and letter case"
print(f"Validated {len(cases)} bilingual cases and {len(results)} benchmark rows.")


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


# The author-intent experiment has its own input fixtures and recorded outputs.
intent_dir = root / "reproductions/mathml-intent"
intent_cases = json.loads((intent_dir / "fixtures.json").read_text())["cases"]
intent_ids = {c["id"] for c in intent_cases}
for engine, count in (("mathcat", 20), ("sre", 14)):
    report = json.loads((intent_dir / f"{engine}-results.json").read_text())
    assert len(report["results"]) == count, engine
    assert all(r["case_id"] in intent_ids and r["status"] == "ok" and r["transcript"] for r in report["results"]), engine
print("Validated 34 author-intent and ClearSpeak preference attempts.")


# Check the recorded follow-up results and listening artifacts without downloading models.
reproductions = root / "reproductions"
read_aloud = json.loads((reproductions / "read-aloud-math/output.json").read_text())
assert read_aloud["overall"]["comparisons"] == 2400
assert len(read_aloud["conditions"]) == 4
mathalign = json.loads((reproductions / "mathalign/output.json").read_text())
assert mathalign["fixture_count"] == 7 and len(mathalign["scope_results"]) == 3
carmen = json.loads((reproductions / "carmen/output.json").read_text())
assert len(carmen["cases"]) == 60
mathreader = json.loads((reproductions / "mathreader/results.json").read_text())
assert len(mathreader["results"]) == 13
formula_speech = json.loads((reproductions / "formula-speech/results.json").read_text())
assert len(formula_speech["demux_results"]) == 20
assert len(formula_speech["transcript_metric_results"]) == 100
proof = json.loads((reproductions / "proof-informalization/output.json").read_text())
assert proof["exit_code"] == 0 and proof["success"] and len(proof["steps"]) == 19
assert proof["scope_probes_passed"] == proof["scope_probes_total"] == 12
for study in ("clearspeak-evaluation", "roychowdhury-listening"):
    folder = reproductions / study
    manifest = json.loads((folder / "stimuli.json").read_text())
    assert len(manifest["clips"]) == manifest["expected_clips"] and not manifest["failures"], study
    for clip in manifest["clips"]:
        audio = (folder / clip["path"]).read_bytes()
        assert clip["duration_seconds"] > 0 and hashlib.sha256(audio).hexdigest() == clip["sha256"], clip["clip_id"]
print("Validated follow-up data for eight studies, including proof scope and 20 recorded listening clips.")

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

# Milestone 1 is a frozen evidence snapshot rather than a mutable benchmark summary.
milestone = root / "reports/milestone-1"
review = json.loads((milestone / "review.json").read_text())
review_metrics = review["metrics"]
benchmark = review_metrics["benchmark"]
assert benchmark["attempts"] == benchmark["emitted"] + benchmark["unsupported"] + benchmark["errors"]
context = benchmark["contextual"]
assert context["fallbacks"] == sum(v for k, v in context["decisions"].items() if k.endswith("-fallback"))
assert sum(context["decisions"].values()) == context["attempts"]
assert len(review["experiments"]) == 15 and len(review["adversarial_probes"]) == 5
for evidence in review["evidence_files"]:
    raw = subprocess.check_output(["git", "show", f"{review['source_revision']}:{evidence['path']}"], cwd=root)
    assert hashlib.sha256(raw).hexdigest() == evidence["sha256"], evidence["path"]
video = json.loads((milestone / "walkthrough-manifest.json").read_text())
assert video["evidence_revision"] == review["source_revision"]
assert len(video["slide_timings"]) == len(review["video"])
assert {stream["codec_type"] for stream in video["streams"]} == {"video", "audio", "subtitle"}
assert len(video["audio_examples"]) == 2
for example in video["audio_examples"]:
    assert hashlib.sha256((root / example["path"]).read_bytes()).hexdigest() == example["sha256"]
assert hashlib.sha256((milestone / "walkthrough.mp4").read_bytes()).hexdigest() == video["video_sha256"]
assert hashlib.sha256((milestone / "walkthrough.srt").read_bytes()).hexdigest() == video["subtitle_sha256"]
assert hashlib.sha256((milestone / "walkthrough.pdf").read_bytes()).hexdigest() == video["slides_pdf_sha256"]
assert abs(sum(slide["duration_seconds"] for slide in video["slide_timings"]) - video["duration_seconds"]) < 0.15
assert (milestone / "review.pdf").read_bytes().startswith(b"%PDF-")
assert (milestone / "review.txt").read_text().startswith(review["title"])
print(f"Validated milestone evidence, five audit probes and {len(video['slide_timings'])} video slides with caption and audio hashes.")

# The M02 atlas is authored development material, with source-specific evidence and alternatives.
atlas_dir = root / "milestones/02-math-to-text/examples"
atlas = json.loads((atlas_dir / "examples.json").read_text())
atlas_schema = json.loads((atlas_dir / "examples.schema.json").read_text())
validate_json(atlas, atlas_schema)
atlas_ids = [case["id"] for case in atlas["cases"]]
assert len(atlas_ids) == len(set(atlas_ids)) and atlas_ids
candidate_ids = set()
for case in atlas["cases"]:
    assert len({c["label"] for c in case["candidates"]}) == len(case["candidates"])
    for candidate in case["candidates"]:
        assert candidate["id"].startswith(case["id"] + "-C") and candidate["id"] not in candidate_ids
        candidate_ids.add(candidate["id"])
    source = case["source"]
    if source["kind"] == "image-diagram":
        source_image = source["image"]
        assert hashlib.sha256((atlas_dir / source_image["path"]).read_bytes()).hexdigest() == source_image["sha256"]
    elif source["kind"] == "directed-graph":
        nodes = set(source["nodes"])
        assert all(edge["from"] in nodes and edge["to"] in nodes for edge in source["edges"]), case["id"]
    elif source["kind"] == "function-plot":
        for interval in (source["domain"], source["display_y_range"]):
            assert interval["minimum"] < interval["maximum"], case["id"]
    elif source["kind"] == "schematic":
        assert (atlas_dir / "figures" / f'{case["id"].lower()}.svg').exists(), case["id"]
        for element in source["elements"]:
            if element["kind"] == "ellipse":
                x, y = element["center"]
                rx, ry = element["radii"]
                assert 0 <= x-rx <= x+rx <= 600 and 0 <= y-ry <= y+ry <= 220, case["id"]
            elif element["kind"] == "rectangle":
                x, y = element["position"]
                width, height = element["size"]
                assert x+width <= 600 and y+height <= 220, case["id"]
    elif source["kind"] == "program":
        tree = ast.parse(source["code"])
        functions = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
        assert source["entrypoint"] in functions, case["id"]
assert (atlas_dir / "examples.pdf").read_bytes().startswith(b"%PDF-")
assert all((atlas_dir / "figures" / name).exists() for name in ("diamond.svg", "square-plot.svg"))

# The presentation-only math markup is keyed to the exact plain-language fields.
atlas_texts = set()
for case in atlas["cases"]:
    atlas_texts.update(case[key] for key in ("title", "visible_or_established", "ambiguity", "author_question"))
    atlas_texts.update(case["source"].get("input_assumptions", []))
    for candidate in case["candidates"]:
        atlas_texts.update((candidate["label"], candidate["condition"]["description"],
                            candidate["transcript"]["en"], candidate["difference"]))
inline_keys = []
for line in (atlas_dir / "inline-format.typ").read_text().splitlines():
    if line.startswith('  "'):
        key, _ = json.JSONDecoder().raw_decode(line.lstrip())
        inline_keys.append(key)
assert inline_keys and len(inline_keys) == len(set(inline_keys))
assert set(inline_keys) <= atlas_texts, "Update typesetting annotations with the corresponding atlas text."
explicit_math = re.compile(r"[\^ℕΔ∩∪⊇⊂≤→∀∃×·~]|\b\w+_\w+\b")
assert {value for value in atlas_texts if explicit_math.search(value)} <= set(inline_keys), "Typeset explicit mathematical notation in the atlas."

# Resolve the shared representation schema locally. JSON Schema validation
# checks data shape; cross-record links and context order need these checks.
result_dir = atlas_dir.parent
result_schema = json.loads((result_dir / "transcript-result.schema.json").read_text())
result_example = json.loads((result_dir / "transcript-result.example.json").read_text())
registry = Registry().with_resource("examples/examples.schema.json", Resource.from_contents(atlas_schema))
validate_json(result_example, result_schema, registry)
for item in result_example["evidence"]:
    if item["kind"] in {"preceding-definition", "preceding-convention", "prior-claim"}:
        assert item["span"]["document_id"] == result_example["source_span"]["document_id"]
        assert item["span"]["order"] < result_example["source_span"]["order"]
print(f"Validated Draft 2020-12 schemas for the corpus, {len(atlas_ids)} M02 example families, {len(candidate_ids)} bilingual candidates and the transcript-result example.")
