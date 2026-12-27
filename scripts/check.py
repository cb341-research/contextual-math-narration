#!/usr/bin/env python3
"""Check deliverable consistency. AI author: Codex (OpenAI)."""
import json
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
print(f"Validated {len(cases)} bilingual cases and {len(results)} benchmark rows.")
