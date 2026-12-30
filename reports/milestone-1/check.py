#!/usr/bin/env python3
"""Check the frozen M01 evidence snapshot. AI author: Codex (OpenAI)."""
import hashlib
import json
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parents[2]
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
