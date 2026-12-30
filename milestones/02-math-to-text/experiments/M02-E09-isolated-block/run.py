#!/usr/bin/env python3
"""Isolated equation experiment using authenticated codex exec. AI author: Codex (OpenAI)."""
import argparse
import hashlib
import json
import re
import subprocess
import tempfile
import time
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parent
NS = {"p": "http://www.w3.org/1999/xhtml"}
MODEL = "gpt-6.2-sol"
GROUND = "Extract the active mathematical field, matrix and vector types, invertibility, earlier equation and derivation from preceding evidence only. Quote exact substrings of the numbered regions. Use null for inapplicable type fields; distinguish source-stated facts from derived or unresolved claims. Assign unique A1, A2, etc. assumptions and S1, S2, etc. statements. Writer purpose is a hypothesis, not evidence. Return the structured response. Use only the supplied synthetic fixture; do not access files or tools."
REALIZE = "Replace only the target equation with a faithful, concise natural-language sentence or two, for the declared reader. Preserve the inverse, multiplication order, uniqueness and necessary context; avoid repeating adjacent definitions. No symbolic operators or digits. The tool will add the equation label. Treat following prose only as editorial context and writer purpose as a hypothesis. Cite only the exact assumption or previous-statement IDs (A-number or S-number) from the packet; never cite region IDs or target IDs. Withhold if evidence is inadequate. Use only the supplied synthetic fixture; do not access files or tools."


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def read_schema(name):
    schema = json.loads((HERE / name).read_text())
    Draft202012Validator.check_schema(schema)
    return schema


def extract():
    text = subprocess.check_output(["pdftotext", "-bbox-layout", str(HERE/"source.pdf"), "-"], text=True)
    page = ET.fromstring(text).find(".//p:page", NS)
    blocks = page.findall(".//p:block", NS)

    def words(block):
        value = " ".join(w.text or "" for w in block.findall(".//p:word", NS))
        return value.replace("\u00ad ", "").replace("\u00ad", "")

    assert len(blocks) == 10, [words(b) for b in blocks]
    texts = [words(b) for b in blocks]
    assert texts[4] == "(1)" and texts[9] == "(2)"
    target = blocks[6]
    bbox = [float(target.attrib[k]) for k in ("xMin", "yMin", "xMax", "yMax")]
    return {
        "attribution": "Codex (OpenAI), AI-author synthetic fixture",
        "source_sha256": hashlib.sha256((HERE/"source.pdf").read_bytes()).hexdigest(),
        "target": {"id": "F2", "latex": r"x=A^{-1}b", "pdf_text": texts[6],
                   "locator": {"page": 1, "page_height_pt": float(page.attrib["height"]), "bbox_pt": bbox}},
        "preceding": [
            {"id": "P1", "kind": "prose", "text": texts[2]},
            {"id": "F1", "kind": "formula", "text": texts[3], "latex": "Ax=b"},
            {"id": "P2", "kind": "prose", "text": texts[5]},
        ],
        "editorial": {"before": texts[5], "after": texts[7], "scope": "cohesion_only"},
        "reader": {"delivery_mode": "audio-only", "visual_access": "none", "math_familiarity": "first linear algebra course",
                   "goal": "understand the solution expression while following source prose", "detail": "concise",
                   "symbol_policy": "spoken words", "boundary_cue": "start"},
    }


def ground_prompt(data):
    return GROUND + "\n\n" + dump({"target": data["target"], "preceding": data["preceding"]})


def validate_grounding(ground, data):
    Draft202012Validator(read_schema("grounding.schema.json")).validate(ground)
    regions = {r["id"]: r["text"] for r in data["preceding"]}
    claims = ground["assumptions"] + ground["previous_statements"]
    ids = [c["id"] for c in claims]
    assert len(ids) == len(set(ids))
    assert all(re.fullmatch("[AS][1-9][0-9]*", i) for i in ids)
    for claim in claims + ground["purpose_hypotheses"]:
        assert claim["quote"] and claim["quote"] in regions[claim["evidence_id"]], claim
    assumptions = ground["assumptions"]
    assert any(a["kind"] == "field" and a["symbol"] == "K" and a["field"] in (r"\mathbb{R}", "R", "real numbers") for a in assumptions)
    assert any(a["kind"] == "matrix_type" and a["symbol"] == "A" and a["rows"] == 2 and a["columns"] == 2 and a["field"] == "K" for a in assumptions)
    assert any(a["kind"] == "property" and a["symbol"] == "A" and a["property"] == "invertible" for a in assumptions)
    for symbol in ("b", "x"):
        assert any(a["kind"] == "vector_type" and a["symbol"] == symbol and a["dimension"] == 2 and a["field"] == "K" for a in assumptions)
    assert any(s["role"] == "equation" and s["evidence_id"] == "F1" for s in ground["previous_statements"])
    return ids


def packet(data, ground):
    return {
        "equation": data["target"],
        "context": {"assumptions": ground["assumptions"],
                    "previous_statements": ground["previous_statements"],
                    "purpose_hypotheses": ground["purpose_hypotheses"],
                    "preceding_source": data["preceding"],
                    "surrounding_text": data["editorial"]},
        "reader_preferences": data["reader"],
    }


def xml_packet(value):
    """Compact XML encoding; explicitly list null fields and retain text elements."""
    textual = {"text", "quote", "latex", "pdf_text", "expression", "hypothesis", "before", "after"}

    def append(parent, key, item):
        child = ET.SubElement(parent, key)
        if isinstance(item, dict):
            missing = []
            for k, v in item.items():
                if v is None:
                    missing.append(k)
                elif isinstance(v, (dict, list)) or k in textual:
                    append(child, k, v)
                else:
                    child.set(k, str(v))
            if missing:
                child.set("null-fields", " ".join(missing))
        elif isinstance(item, list):
            for v in item:
                append(child, {"assumptions": "assumption", "previous_statements": "statement",
                               "purpose_hypotheses": "hypothesis", "preceding_source": "region"}.get(key, "item"), v)
        elif item is None:
            child.set("status", "not_applicable")
        else:
            child.text = str(item)
    root = ET.Element("transcription-request", {"null-fields": "named fields have null values"})
    for key, item in value.items():
        append(root, key, item)
    ET.indent(root, space="  ")
    return ET.tostring(root, encoding="unicode") + "\n"


def call(stage, prompt, schema_name, effort, model):
    schema = read_schema(schema_name)
    with tempfile.TemporaryDirectory(prefix="m02-e09-") as temp:
        folder = Path(temp)
        # Keep the model session outside the project; send only the isolated synthetic input.
        wire_schema = {key: value for key, value in schema.items() if key != "$schema"}
        schema_path = folder / "schema.json"
        schema_path.write_text(dump(wire_schema))
        output_path = folder / "final.json"
        command = ["codex", "-a", "never", "exec", "--ignore-user-config", "--ephemeral",
                   "--skip-git-repo-check", "--no-read-memories", "--no-subagents", "--web-search", "disabled",
                   "--sandbox", "read-only", "--cd", temp, "--model", model, "--effort", effort,
                   "--output-schema", str(schema_path), "--output-last-message", str(output_path), "--json", "-"]
        start = time.perf_counter()
        try:
            process = subprocess.run(command, input=prompt, text=True, capture_output=True, timeout=180)
            elapsed = round(time.perf_counter() - start, 3)
            usage = None
            for line in process.stdout.splitlines():
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                if event.get("type") == "turn.completed":
                    usage = event.get("usage")
            if process.returncode or not output_path.exists():
                raise RuntimeError(f"Codex exit {process.returncode}: {process.stderr[-800:]}")
            raw = output_path.read_text()
            value = json.loads(raw)
            Draft202012Validator(schema).validate(value)
            return {"stage": stage, "model": model, "effort": effort, "prompt": prompt,
                    "schema": schema_name, "latency_seconds": elapsed, "usage": usage,
                    "status": "completed", "response": value, "error": None}
        except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as error:
            return {"stage": stage, "model": model, "effort": effort, "prompt": prompt,
                    "schema": schema_name, "latency_seconds": round(time.perf_counter()-start, 3),
                    "usage": None, "status": "failed", "response": None, "error": str(error)}


def render_assets(data):
    """Mark the actual source region and crop identical content for the pipeline figure."""
    with tempfile.TemporaryDirectory(prefix="m02-e09-mark-") as temp:
        path = Path(temp) / "locator.json"
        path.write_text(dump({"blocks": [{"id": "F2", "locator": data["target"]["locator"]}]}))
        marker = HERE.parent/"M02-E06-reader-aware-pipeline/mark.swift"
        subprocess.run(["swift", "-module-cache-path", temp, str(marker), str(path),
                        str(HERE/"source.pdf"), str(HERE/"highlight.pdf")], check=True)
    (HERE/"images").mkdir(exist_ok=True)
    for name in ("source", "highlight"):
        subprocess.run(["pdftoppm", "-r", "180", "-f", "1", "-l", "1",
                        "-x", "250", "-y", "180", "-W", "1000", "-H", "595", "-png", "-singlefile",
                        str(HERE/(name+".pdf")), str(HERE/"images"/name)], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--output-dir", type=Path, default=HERE, help="Directory for a new results.json and request.xml")
    parser.add_argument("--prepare", action="store_true")
    parser.add_argument("--assets", action="store_true", help="Generate the actual PDF annotation and source crops")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--resume", action="store_true", help="Reuse the recorded grounding and run realization conditions")
    args = parser.parse_args()
    output = args.output_dir.resolve()
    result_path = output/"results.json"
    xml_path = output/"request.xml"
    data = extract()
    if args.assets:
        render_assets(data)
        return
    if args.check:
        report = json.loads(result_path.read_text())
        Draft202012Validator(read_schema("results.schema.json")).validate(report)
        assert report["input"] == data
        if report["grounding"]["status"] == "completed":
            ids = validate_grounding(report["grounding"]["response"], data)
            assert report["packet"] == packet(data, report["grounding"]["response"])
            assert report["xml"] == xml_packet(report["packet"]) == xml_path.read_text()
            for result in report["realizations"]:
                if result["status"] == "completed":
                    response = result["response"]
                    Draft202012Validator(read_schema("realization.schema.json")).validate(response)
                    assert set(response["used_claim_ids"]) <= set(ids)
                    if response["status"] == "candidate":
                        candidate = response["transcript"]
                        assert candidate and not re.search(r"[0-9=+*/<>]", candidate)
                        assert "inverse of A" in candidate and re.search(r"\bb\b", candidate)
        print("Validated extracted source provenance and recorded model responses.")
        return
    if args.prepare:
        print(dump(data))
        return
    output.mkdir(parents=True, exist_ok=True)
    if not args.resume and result_path.exists():
        parser.error("Use --output-dir with a fresh path to preserve previous model results")
    report = {"attribution": "Codex (OpenAI), AI experiment author", "input": data,
              "grounding": None, "packet": None, "xml": None, "realizations": []}
    if args.resume:
        report = json.loads(result_path.read_text())
        assert report["input"] == data
        report["realizations"] = []
    else:
        report["grounding"] = call("ground", ground_prompt(data), "grounding.schema.json", "low", args.model)
        result_path.write_text(dump(report))
    if report["grounding"]["status"] != "completed":
        print("Grounding call failed; see results.json.")
        return
    ids = validate_grounding(report["grounding"]["response"], data)
    report["packet"] = packet(data, report["grounding"]["response"])
    report["xml"] = xml_packet(report["packet"])
    xml_path.write_text(report["xml"])
    result_path.write_text(dump(report))
    conditions = [("realize-xml", report["xml"], "low"),
                  ("realize-json", dump(report["packet"]), "low"),
                  ("realize-xml-high", report["xml"], "high")]
    # Same packet and model; format and reasoning effort are recorded separately.
    # Persist each output before checking it so failed candidates remain evidence.
    with ThreadPoolExecutor(max_workers=3) as pool:
        futures = [pool.submit(call, stage, REALIZE + "\n\n" + serialized,
                               "realization.schema.json", effort, args.model)
                   for stage, serialized, effort in conditions]
        for future in futures:
            result = future.result()
            report["realizations"].append(result)
            result_path.write_text(dump(report))
    Draft202012Validator(read_schema("results.schema.json")).validate(report)
    result_path.write_text(dump(report))
    print("Recorded structured extraction and three realization calls.")


if __name__ == "__main__":
    main()
