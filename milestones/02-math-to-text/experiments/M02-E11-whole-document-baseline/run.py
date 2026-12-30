#!/usr/bin/env python3
"""Whole-document visual-input baseline using Codex. AI author: Codex (OpenAI)."""
import argparse
import hashlib
import json
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parent
SOURCES = {
    "average": "../M02-E06-reader-aware-pipeline/source.pdf",
    "linear-system": "../M02-E09-isolated-block/source.pdf",
}
MODEL = "gpt-6.2-sol"
DPI = 180
PROMPT = """The attached images are all pages of a mathematical document, in order. Read the entire document and produce a continuous plain-text version suitable for reading aloud to an audio-only learner following the original exposition.

Preserve the title, subtitle, authorship, substantive prose, mathematical statements, hypotheses and order. Keep ordinary prose as close to the source wording as possible. Replace every mathematical expression, including inline symbols and displayed formulas, with clear words in its original position. Speak grouping, operations, mathematical types, conditions and Greek letters; write numbers as words. Use the preceding context to choose the mathematical meaning and avoid unnecessarily repeating definitions or surrounding prose.

For a numbered display, use a concise reference cue such as “Equation one.” or “Matrix three.” if that is its actual source label. Where the context establishes a more specific description, such as a matrix definition, solution equation or system, use it naturally in the spoken sentence. For an unnumbered object, use a descriptive introduction only if helpful. Do not invent source labels, hypotheses, explanations or solutions; communicate uncertainty if a meaning cannot be established from the preceding document.

Preserve paragraph boundaries. Omit physical page numbers and mechanical reading instructions. Return only the complete readable text, without Markdown or commentary. Use only the attached page images; do not access other files or call tools."""


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def render(pdf, directory):
    prefix = directory/"page"
    subprocess.run(["pdftoppm", "-r", str(DPI), "-png", str(pdf), str(prefix)], check=True)
    images = sorted(directory.glob("page-*.png"))
    info = subprocess.check_output(["pdfinfo", str(pdf)], text=True)
    count = int(next(line.split(":", 1)[1] for line in info.splitlines() if line.startswith("Pages:")))
    assert len(images) == count
    return images


def convert(case, relative, model):
    pdf = (HERE/relative).resolve()
    record = {"id": case, "source": relative, "source_sha256": digest(pdf),
              "input_mode": "all-page-images", "render_dpi": DPI, "pages": [],
              "model": model, "effort": "low", "prompt": PROMPT, "latency_seconds": None,
              "render_seconds": None, "usage": None, "status": "failed", "raw_text": None, "error": None}
    with tempfile.TemporaryDirectory(prefix="m02-e11-") as path:
        directory = Path(path)
        started = time.perf_counter()
        images = render(pdf, directory)
        record["render_seconds"] = round(time.perf_counter()-started, 3)
        record["pages"] = [{"number": i, "sha256": digest(image)} for i, image in enumerate(images, 1)]
        output = directory/"transcript.txt"
        command = ["codex", "-a", "never", "exec", "--ignore-user-config", "--ephemeral",
                   "--skip-git-repo-check", "--no-read-memories", "--no-subagents",
                   "--web-search", "disabled", "--sandbox", "read-only", "--cd", path,
                   "--model", model, "--effort", "low",
                   "--output-last-message", str(output), "--json"]
        for image in images:
            command.extend(["--image", str(image)])
        command.append("-")
        started = time.perf_counter()
        try:
            process = subprocess.run(command, input=PROMPT, capture_output=True, text=True, timeout=180)
            record["latency_seconds"] = round(time.perf_counter()-started, 3)
            for line in process.stdout.splitlines():
                try:
                    event = json.loads(line)
                    if event.get("type") == "turn.completed":
                        record["usage"] = event.get("usage")
                except ValueError:
                    continue
            if process.returncode or not output.exists():
                raise RuntimeError(f"Codex exit {process.returncode}: {process.stderr[-800:]}")
            record.update(status="completed", raw_text=output.read_text())
            if not record["raw_text"].strip():
                raise RuntimeError("Empty final response")
        except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as error:
            record.update(latency_seconds=round(time.perf_counter()-started, 3),
                          status="failed", raw_text=None, error=str(error))
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--output", type=Path, default=HERE/"results.json")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--export", action="store_true", help="Export recorded raw text without a new model call")
    args = parser.parse_args()
    schema = json.loads((HERE/"results.schema.json").read_text()) if args.check or args.export else None
    if args.check or args.export:
        report = json.loads(args.output.read_text())
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(report)
        assert [r["id"] for r in report["results"]] == list(SOURCES)
        for r in report["results"]:
            assert r["source"] == SOURCES[r["id"]]
            assert r["source_sha256"] == digest((HERE/r["source"]).resolve())
            assert r["prompt"] == PROMPT and r["render_dpi"] == DPI
            with tempfile.TemporaryDirectory(prefix="m02-e11-check-") as temp:
                images = render((HERE/r["source"]).resolve(), Path(temp))
                assert r["pages"] == [{"number":i,"sha256":digest(image)} for i,image in enumerate(images,1)]
            if r["status"] == "completed":
                path = args.output.parent/(r["id"]+".txt")
                if args.export:
                    path.write_text(r["raw_text"])
                else:
                    assert path.read_text() == r["raw_text"]
        print("Validated full-page inputs, source hashes and recorded model outputs.")
        return
    if args.output.exists():
        parser.error("Choose a fresh results path; previous evidence is retained.")
    report = {"attribution":"Codex (OpenAI), AI experiment author",
              "input_policy":"Complete page images, in source order; no PDF-text extraction or selected context",
              "results":[]}
    # Run one full-document prompt for each original fixture.
    with ThreadPoolExecutor(max_workers=2) as pool:
        futures = [pool.submit(convert, case, relative, args.model) for case, relative in SOURCES.items()]
        for future in futures:
            report["results"].append(future.result())
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(dump(report))
    print(f"Recorded {len(report['results'])} complete-document calls.")


if __name__ == "__main__":
    main()
