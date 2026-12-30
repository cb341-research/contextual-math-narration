#!/usr/bin/env python3
"""Compare object classification alone and context-aware classification. AI author: Codex (OpenAI)."""
import argparse
import json
import re
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from xml.etree import ElementTree as ET

from jsonschema import Draft202012Validator

HERE = Path(__file__).resolve().parent
SHAPES = ["equation", "inequality", "matrix-display", "system", "expression", "unknown"]
SUBJECTS = ["matrix", "vector", "scalar", "function", "system", "unknown"]
MEANINGS = ["matrix-literal", "inverse-product", "idempotence", "cardinality", "determinant",
            "commutation", "linear-system", "piecewise-function", "unknown"]
ROLES = ["definition", "example", "solution", "property", "assumption", "proof-goal", "result", "unknown"]
NUMBERS = ["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
           "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen", "twenty"]


def dump(data):
    return json.dumps(data, ensure_ascii=False, indent=2) + "\n"


def m(body):
    return '<math xmlns="http://www.w3.org/1998/Math/MathML">' + body + "</math>"


def fixtures():
    matrix = '<mrow><mo>[</mo><mtable><mtr><mtd><mn>1</mn></mtd><mtd><mn>2</mn></mtd></mtr><mtr><mtd><mn>0</mn></mtd><mtd><mn>1</mn></mtd></mtr></mtable><mo>]</mo></mrow>'
    inverse = '<mi>x</mi><mo>=</mo><msup><mi>A</mi><mrow><mo>−</mo><mn>1</mn></mrow></msup><mi>b</mi>'
    idem = '<msup><mi>A</mi><mn>2</mn></msup><mo>=</mo><mi>A</mi>'
    bars = '<mrow><mo>|</mo><mi>A</mi><mo>|</mo></mrow><mo>=</mo><mn>3</mn>'
    commute = '<mi>A</mi><mi>B</mi><mo>=</mo><mi>B</mi><mi>A</mi>'
    system = '<mrow><mo>{</mo><mtable><mtr><mtd><mi>x</mi><mo>+</mo><mi>y</mi><mo>=</mo><mn>2</mn></mtd></mtr><mtr><mtd><mi>x</mi><mo>−</mo><mi>y</mi><mo>=</mo><mn>0</mn></mtd></mtr></mtable></mrow>'
    pieces = '<mi>f</mi><mo>(</mo><mi>x</mi><mo>)</mo><mo>=</mo><mrow><mo>{</mo><mtable><mtr><mtd><mi>x</mi></mtd><mtd><mtext>if </mtext><mi>x</mi><mo>≥</mo><mn>0</mn></mtd></mtr><mtr><mtd><mo>−</mo><mi>x</mi></mtd><mtd><mtext>otherwise</mtext></mtd></mtr></mtable></mrow>'
    rows = [
        ("matrix-example", "Matrix 3", matrix, "Here is a concrete example of a real two-by-two matrix.", "matrix-display", "matrix", "matrix-literal", "example"),
        ("matrix-definition", "Equation 4", '<mi>A</mi><mo>=</mo>'+matrix, "Define the two-by-two real matrix A as follows.", "equation", "matrix", "matrix-literal", "definition"),
        ("inverse-solution", "Equation 2", inverse, "A is an invertible matrix; b and x are column vectors. We seek the unique solution of Ax=b. Left multiplication by the inverse yields the solution.", "equation", "vector", "inverse-product", "solution"),
        ("inverse-definition", "Equation 5", inverse, "A is an invertible matrix and b is a column vector. For the remainder of the proof, define the vector x as follows.", "equation", "vector", "inverse-product", "definition"),
        ("projection-property", "Equation 6", idem, "A is the matrix of a projection. Applying the projection twice has the same effect as applying it once. This is its idempotence property.", "equation", "matrix", "idempotence", "property"),
        ("projection-goal", "Equation 7", idem, "A is a projection matrix. Prove the following idempotence property.", "equation", "matrix", "idempotence", "proof-goal"),
        ("bars-set", "Equation 8", bars, "A is a finite set. Vertical bars denote its cardinality. Counting its elements gives the following result.", "equation", "scalar", "cardinality", "result"),
        ("bars-matrix", "Equation 9", bars, "A is a square matrix. Vertical bars denote its determinant. Computing the determinant gives the following result.", "equation", "scalar", "determinant", "result"),
        ("bars-unresolved", "Equation 10", bars, "We record the following equality.", "equation", "unknown", "unknown", "unknown"),
        ("commute-assumption", "Equation 11", commute, "Let A and B be square matrices. Assume that they commute.", "equation", "matrix", "commutation", "assumption"),
        ("commute-result", "Equation 12", commute, "A and B are square matrices. Computing both products shows that they commute, as we conclude below.", "equation", "matrix", "commutation", "result"),
        ("system", "System 13", system, "The unknowns x and y are constrained by the following system of linear equations.", "system", "system", "linear-system", "assumption"),
        ("piecewise", None, pieces, "Define the real function f piecewise as follows.", "equation", "function", "piecewise-function", "definition"),
        # Challenge cases added after the direct keyword rules were written; do not tune the rules to them.
        ("inverse-paraphrase", "Equation 14", inverse, "The real two-by-two coefficient array A has nonzero determinant. The right-hand side b and unknown x are real two-component columns. Solving Ax=b gives the following.", "equation", "vector", "inverse-product", "solution"),
        ("bars-rebound", "Equation 15", bars, "Earlier, for finite sets, vertical bars denote its cardinality. In the following discussion A is a square matrix; vertical bars denote its determinant here. Calculating yields the following value.", "equation", "scalar", "determinant", "result"),
        ("matrix-illustration", None, matrix, "By way of illustration, the next object has two rows and two columns.", "matrix-display", "matrix", "matrix-literal", "example"),
        ("projection-exercise", "Equation 16", idem, "For our projection matrix A the identity below is an exercise left to the reader.", "equation", "matrix", "idempotence", "proof-goal"),
        ("commute-negation", "Equation 17", commute, "We do not assume A and B commute. Direct calculation of their products gives the equality shown next.", "equation", "matrix", "commutation", "result"),
        ("bars-no-convention", "Equation 18", bars, "A is a square matrix. No convention for vertical bars has been supplied. We record the equality below.", "equation", "unknown", "unknown", "unknown"),
    ]
    return [dict(id=i, group="direct" if index < 13 else "challenge", source_label=label, mathml=m(body), preceding_context=context,
                 expected=dict(shape=shape, subject=subject, meaning=meaning, role=role))
            for index,(i,label,body,context,shape,subject,meaning,role) in enumerate(rows)]


def tag(node):
    return node.tag.rsplit("}", 1)[-1]


def ungroup(node):
    children = list(node)
    while len(children) == 1 and tag(children[0]) == "mrow":
        children = list(children[0])
    return children


def classify_structure(mathml):
    """Extract visible grammar only. No claim about semantic role is made."""
    root = ET.fromstring(mathml)
    outer = ungroup(root)
    outer_ops = [node.text for node in outer if tag(node) == "mo"]
    tables = [node for node in root.iter() if tag(node) == "mtable"]
    shape = "expression"
    dimensions = []
    for table in tables:
        rows = [r for r in table if tag(r) == "mtr"]
        counts = [len([cell for cell in row if tag(cell) == "mtd"]) for row in rows]
        dimensions.append({"rows": len(rows), "columns": counts[0] if counts and len(set(counts)) == 1 else None})
    if "=" in outer_ops:
        shape = "equation"
    elif any(op in {"<", ">", "≤", "≥"} for op in outer_ops):
        shape = "inequality"
    elif tables and "{" in outer_ops and all(
        any(tag(n) == "mo" and n.text == "=" for n in row.iter())
        for row in tables[0] if tag(row) == "mtr"
    ):
        shape = "system"
    elif tables and outer_ops[:1] == ["["] and outer_ops[-1:] == ["]"]:
        shape = "matrix-display"
    return {"shape": shape, "table_dimensions": dimensions}


def source_cue(label):
    if label is None:
        return None
    match = re.fullmatch(r"(Matrix|Equation|System) ([0-9]+)", label)
    if match and int(match[2]) < len(NUMBERS):
        return f"{match[1]} {NUMBERS[int(match[2])]}."
    return label + "."


def local_baseline(fixture):
    structure = classify_structure(fixture["mathml"])
    shape = structure["shape"]
    text = fixture["preceding_context"].lower()
    subject, meaning, role = "unknown", "unknown", "unknown"
    if shape == "matrix-display":
        subject, meaning = "matrix", "matrix-literal"
    elif shape == "system":
        subject, meaning = "system", "linear-system"
    elif "bars denote its cardinality" in text:
        subject, meaning = "scalar", "cardinality"
    elif "bars denote its determinant" in text:
        subject, meaning = "scalar", "determinant"
    elif "commute" in text:
        subject, meaning = "matrix", "commutation"
    elif "idempotence" in text:
        subject, meaning = "matrix", "idempotence"
    elif "invertible matrix" in text and "vector" in text:
        subject, meaning = "vector", "inverse-product"
    elif "piecewise" in text and structure["table_dimensions"]:
        subject, meaning = "function", "piecewise-function"
    elif "matrix" in text and structure["table_dimensions"]:
        subject, meaning = "matrix", "matrix-literal"
    # Small, deliberately transparent keyword rules, evaluated on development fixtures.
    for pattern, candidate in [
        (r"\bprove\b", "proof-goal"), (r"\bdefine\b", "definition"),
        (r"\bexample\b", "example"), (r"\bassume\b|\bconstrained\b", "assumption"),
        (r"\byields the solution\b", "solution"), (r"\bresult\b|\bconclude\b", "result"),
        (r"\bproperty\b", "property"),
    ]:
        if re.search(pattern, text):
            role = candidate
            break
    return dict(**structure, subject=subject, meaning=meaning, role=role, source_cue=source_cue(fixture["source_label"]))


def candidate_schema(hybrid):
    props = {"id": {"type": "string"}, "subject": {"enum": SUBJECTS},
             "meaning": {"enum": MEANINGS}, "role": {"enum": ROLES},
             "evidence_quote": {"type": ["string", "null"], "description": "Exact quote from preceding context or null if unresolved."}}
    if not hybrid:
        props.update(shape={"enum": SHAPES}, source_cue={"type": ["string", "null"]})
    return {"type":"object", "additionalProperties": False, "required":["classifications"],
            "properties":{"classifications":{"type":"array","items":{"type":"object",
                          "additionalProperties":False,"required":list(props),"properties":props}}}}


def prompt_for(cases, hybrid):
    names = "Subject is the kind of mathematical value asserted or described. Meaning is a supported operation or mathematical concept. Role is the communicative function in the preceding context. Use unknown when unresolved. Do not infer the role from the operator alone."
    instruction = "Classify each synthetic expression using only its MathML and preceding context. " + names
    if hybrid:
        instruction += " The deterministic parser's visible structure and source cue are supplied. Return subject, meaning, role, and one exact preceding evidence quote for each case."
    else:
        instruction += " Also classify the outer presentation structure and preserve the verified source label as a compact spoken cue, spelling numbers. If there is no source label, the cue must be null. Return an exact preceding evidence quote when meaning or role is resolved."
    instruction += " Return structured results for all cases in input order. No tools or files. Do not invent a source label. This is a synthetic development test."
    inputs = []
    for case in cases:
        item = {key: case[key] for key in ("id", "source_label", "mathml", "preceding_context")}
        if hybrid:
            item["tool_result"] = {**classify_structure(case["mathml"]), "source_cue": source_cue(case["source_label"])}
        inputs.append(item)
    return instruction + "\n\n" + dump(inputs)


def call(cases, hybrid, model):
    name = "hybrid" if hybrid else "mono"
    prompt = prompt_for(cases, hybrid)
    schema = candidate_schema(hybrid)
    record = dict(method=name, model=model, effort="low", prompt=prompt, schema=schema,
                  latency_seconds=None, usage=None, status="failed", response=None, error=None)
    with tempfile.TemporaryDirectory(prefix="m02-e10-") as directory:
        temp = Path(directory)
        schema_path = temp/"schema.json"
        schema_path.write_text(dump(schema))
        output = temp/"output.json"
        cmd = ["codex", "-a", "never", "exec", "--ignore-user-config", "--ephemeral", "--skip-git-repo-check",
               "--no-read-memories", "--no-subagents", "--web-search", "disabled", "--sandbox", "read-only",
               "--cd", directory, "--model", model, "--effort", "low", "--output-schema",
               str(schema_path), "--output-last-message", str(output), "--json", "-"]
        started = time.perf_counter()
        try:
            process = subprocess.run(cmd, input=prompt, text=True, capture_output=True, timeout=180)
            record["latency_seconds"] = round(time.perf_counter()-started, 3)
            for line in process.stdout.splitlines():
                try:
                    event = json.loads(line)
                    if event.get("type") == "turn.completed":
                        record["usage"] = event.get("usage")
                except ValueError:
                    continue
            if process.returncode or not output.exists():
                raise RuntimeError(f"Codex exit {process.returncode}: {process.stderr[-500:]}")
            response = json.loads(output.read_text())
            Draft202012Validator(schema).validate(response)
            record.update(status="completed", response=response)
        except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as error:
            record["latency_seconds"] = round(time.perf_counter()-started, 3)
            record["error"] = str(error)
    return record


def normalize_cue(value):
    return None if value is None else value.strip().rstrip(".").casefold()


def summarize(cases, rows):
    fields = ["shape", "subject", "meaning", "role", "source_cue"]
    scores = {field: sum(row.get(field) == (source_cue(case["source_label"]) if field == "source_cue" else case["expected"][field])
                         for row, case in zip(rows, cases)) for field in fields}
    scores["source_cue_normalized"] = sum(
        normalize_cue(row["source_cue"]) == normalize_cue(source_cue(case["source_label"]))
        for row, case in zip(rows, cases))
    return scores


def route(case, local):
    """Proposed escalation heuristic: missing category or scope/negation cues."""
    if any(local[field] == "unknown" for field in ("subject", "meaning", "role")):
        return "unresolved category"
    if re.search(r"\b(earlier|redefined|instead|do not|not assume|now denote)\b",
                 case["preceding_context"].lower()):
        return "scope or negation cue"
    return None


def report_for(cases, calls):
    local = [local_baseline(case) for case in cases]
    structure_only = [dict(classify_structure(case["mathml"]), subject="unknown", meaning="unknown", role="unknown",
                           source_cue=source_cue(case["source_label"])) for case in cases]
    methods = [{"name":"structure-only", "rows":structure_only}, {"name":"context-rules", "rows":local}]
    for c in calls:
        if c["status"] != "completed":
            continue
        predictions = c["response"]["classifications"]
        if [p["id"] for p in predictions] != [case["id"] for case in cases]:
            continue
        result = []
        for case, p in zip(cases, predictions):
            row = dict(p)
            row["quote_valid"] = p["evidence_quote"] is None or p["evidence_quote"] in case["preceding_context"]
            if c["method"] == "hybrid":
                row.update(classify_structure(case["mathml"]), source_cue=source_cue(case["source_label"]))
            result.append(row)
        methods.append({"name":c["method"], "rows":result})
    hybrid = next((method for method in methods if method["name"] == "hybrid"), None)
    if hybrid:
        reasons = [route(case, row) for case, row in zip(cases, local)]
        replay = [dict(hybrid["rows"][i] if reason else local[i], route_reason=reason)
                  for i, reason in enumerate(reasons)]
        methods.append({"name":"routed-replay", "rows":replay})
    for method in methods:
        method["scores"] = summarize(cases, method["rows"])
        method["challenge_scores"] = summarize(
            [case for case in cases if case["group"] == "challenge"],
            [row for row, case in zip(method["rows"], cases) if case["group"] == "challenge"])
    return {"attribution":"Codex (OpenAI), AI author; synthetic authored reference labels",
            "cases":cases, "calls":calls, "methods":methods}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="gpt-6.2-sol")
    parser.add_argument("--live", action="store_true")
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--rebuild", action="store_true", help="Recompute derived score summaries from recorded calls")
    parser.add_argument("--output", type=Path, default=HERE/"results.json")
    args = parser.parse_args()
    cases = fixtures()
    if args.check or args.rebuild:
        report = json.loads(args.output.read_text())
        assert report["cases"] == cases
        for c in report["calls"]:
            hybrid = c["method"] == "hybrid"
            assert c["prompt"] == prompt_for(cases, hybrid)
            assert c["schema"] == candidate_schema(hybrid)
            if c["status"] == "completed":
                Draft202012Validator(c["schema"]).validate(c["response"])
        if args.rebuild:
            report = report_for(cases, report["calls"])
            args.output.write_text(dump(report))
        schema = json.loads((HERE/"results.schema.json").read_text())
        Draft202012Validator.check_schema(schema)
        Draft202012Validator(schema).validate(report)
        assert report == report_for(cases, report["calls"])
        print("Validated object-classification fixtures, model evidence and scores.")
        return
    if args.output.exists():
        parser.error("Choose a fresh output path to preserve recorded evidence.")
    calls = []
    if args.live:
        with ThreadPoolExecutor(max_workers=2) as pool:
            futures = [pool.submit(call, cases, hybrid, args.model) for hybrid in (False, True)]
            for future in futures:
                calls.append(future.result())
    result = report_for(cases, calls)
    args.output.write_text(dump(result))
    print(dump({m["name"]:m["scores"] for m in result["methods"]}))


if __name__ == "__main__":
    main()
