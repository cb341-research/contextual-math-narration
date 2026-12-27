#!/usr/bin/env python3
"""Local voice samples. AI author: Codex (OpenAI)."""
import json
import shutil
import subprocess
import time
from pathlib import Path

root = Path(__file__).resolve().parents[1]
cases = json.loads((root / "corpus/cases.json").read_text())["cases"]
target = cases[0]
audio_dir = root / "demos/audio"
audio_dir.mkdir(exist_ok=True)
samples, errors = [], []
for language, voice in [("en", "Daniel"), ("de", "Anna")]:
    transcript = target["references"][language]["contextual"]
    name = f"{target['id']}-{language}.m4a"
    dest = audio_dir / name
    start = time.perf_counter()
    result = subprocess.run(["say", "-v", voice, "-r", "175", "-o", str(dest), transcript], capture_output=True, text=True)
    elapsed = (time.perf_counter() - start) * 1000
    duration = None
    if result.returncode == 0 and dest.exists() and shutil.which("ffprobe"):
        probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", str(dest)], capture_output=True, text=True)
        if probe.returncode == 0:
            duration = float(probe.stdout.strip())
    if result.returncode or not dest.exists() or dest.stat().st_size < 1000 or duration == 0:
        errors.append({"language": language, "voice": voice, "returncode": result.returncode, "stderr": result.stderr, "elapsed_ms": elapsed})
        dest.unlink(missing_ok=True)
        continue
    samples.append({"case_id": target["id"], "language": language, "approach": "ref:contextual", "scope": "reference", "voice": voice, "provider": "macOS say", "rate_words_per_minute": 175, "generation_ms": round(elapsed, 3), "duration_seconds": duration, "bytes": dest.stat().st_size, "path": "audio/" + name, "transcript": transcript})
(audio_dir / "manifest.json").write_text(json.dumps({"attribution": "Codex (OpenAI), AI author and AI-generated speech", "samples": samples, "errors": errors}, ensure_ascii=False, indent=2) + "\n")
print(f"Saved {len(samples)} of 2 samples")
