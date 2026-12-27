#!/usr/bin/env python3
"""Generate the ClearSpeak-style listening materials locally (Codex, OpenAI)."""
import runpy
from pathlib import Path
import sys

helper = Path(__file__).resolve().parents[1] / "listening-study.py"
sys.argv.insert(1, "clearspeak-evaluation")
runpy.run_path(helper, run_name="__main__")
