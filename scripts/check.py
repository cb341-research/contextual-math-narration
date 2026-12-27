#!/usr/bin/env python3
"""Check deliverable consistency. AI author: Codex (OpenAI)."""
import json
import re
from pathlib import Path
root = Path(__file__).resolve().parents[1]
cases = json.loads((root / "corpus/cases.json").read_text())["cases"]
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


# The author-intent experiment has its own input fixtures and recorded outputs.
intent_dir = root / "reproductions/mathml-intent"
intent_cases = json.loads((intent_dir / "fixtures.json").read_text())["cases"]
intent_ids = {c["id"] for c in intent_cases}
for engine, count in (("mathcat", 20), ("sre", 14)):
    report = json.loads((intent_dir / f"{engine}-results.json").read_text())
    assert len(report["results"]) == count, engine
    assert all(r["case_id"] in intent_ids and r["status"] == "ok" and r["transcript"] for r in report["results"]), engine
print("Validated 34 author-intent and ClearSpeak preference attempts.")
