#!/usr/bin/env python3
"""Check recorded reproduction results and listening clips. AI author: Codex (OpenAI)."""
import hashlib
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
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
