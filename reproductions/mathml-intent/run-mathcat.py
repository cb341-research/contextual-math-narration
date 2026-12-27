#!/usr/bin/env python3
"""Run pinned MathCAT against original author-intent probes. AI author: Codex (OpenAI)."""
import argparse
import json
import platform
import subprocess
import time
from pathlib import Path

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--binary", type=Path, default=root / "mathcat/target/debug/narration-mathcat-probe")
args = parser.parse_args()
binary = args.binary.resolve()
version = subprocess.check_output([str(binary), "--version"], text=True).strip()
fixtures = json.loads((root / "fixtures.json").read_text())["cases"]
results = []
for language in ("en", "de"):
    for style in ("ClearSpeak", "SimpleSpeak"):
        for fixture in fixtures:
            started = time.perf_counter()
            process = subprocess.run(
                [str(binary), language, style, fixture["mathml"]],
                text=True, capture_output=True, timeout=20,
            )
            results.append({
                "engine": "mathcat",
                "version": version,
                "language": language,
                "style": style,
                "case_id": fixture["id"],
                "transcript": process.stdout.strip(),
                "status": "ok" if process.returncode == 0 and process.stdout.strip() else "error",
                "returncode": process.returncode,
                "stderr": process.stderr,
                "elapsed_ms": round((time.perf_counter() - started) * 1000, 3),
            })
report = {
    "attribution": "Codex (OpenAI), AI author; MathCAT engine by Neil Soiffer and contributors",
    "version": version,
    "architecture": platform.machine(),
    "timing": "Wall-clock, including process startup and embedded rule loading",
    "results": results,
}
(root / "mathcat-results.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n")
print(f"Recorded {len(results)} MathCAT attempts.")
