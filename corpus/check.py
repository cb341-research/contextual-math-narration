#!/usr/bin/env python3
"""Check corpus cases and benchmark rows. AI author: Codex (OpenAI)."""
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker


def validate_json(instance, schema):
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema, format_checker=FormatChecker()).validate(instance)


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
