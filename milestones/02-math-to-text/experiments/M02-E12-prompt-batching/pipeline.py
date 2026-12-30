#!/usr/bin/env python3
"""Run the full E12 source-to-text pipeline in one entry point. AI author: Codex (OpenAI)."""
import argparse
import json
import time
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True, help="Fresh output directory for a replicate")
    parser.add_argument("--model", default="gpt-6.2-sol")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    directory = args.output_dir.resolve()
    if (directory/"results.json").exists():
        parser.error("Choose a fresh output directory to preserve prior evidence.")
    results = directory/"results.json"
    started=time.perf_counter()
    subprocess.run([sys.executable,str(HERE/"run.py"),"--output",str(results),
                    "--model",args.model,"--workers",str(args.workers)],check=True)
    subprocess.run([sys.executable,str(HERE/"review.py"),"--results",str(results),
                    "--model",args.model,"--workers",str(min(args.workers,3))],check=True)
    report=json.loads(results.read_text())
    report["pipeline_wall_seconds"]=round(time.perf_counter()-started,3)
    results.write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print("Full pipeline output:", directory/"clean.txt")


if __name__ == "__main__":
    main()
