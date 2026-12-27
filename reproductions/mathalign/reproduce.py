#!/usr/bin/env python3
"""Exercise the original AutoMATES MathAlign annotation scorer on bounded data.

AI author: Codex (OpenAI), harness and extractor. Upstream evaluator by AutoMATES.
"""
import argparse
import ast
from collections import defaultdict
from contextlib import redirect_stdout
from difflib import SequenceMatcher
import hashlib
import io
import json
from pathlib import Path
import re
import sys
from types import SimpleNamespace
from urllib.request import urlopen

COMMIT = "8de5be301e86b6297a4d4e58bec8ffe275c14771"
BLOB = "87ead87d39970162eef1ae21e6cf56b7249fa7fd"
SOURCE = f"https://raw.githubusercontent.com/ml4ai/automates/{COMMIT}/src/apps/pdfalign/align_latex/evaluate_alignments.py"
HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
SCOPES = ("none", "neighboring", "prior")
MODES = ("strict", "lenient", "soft")
NO_DESC = "<<NO_DESC>>"


def load_evaluator(data):
    """Use pinned original scorer definitions; exclude unrelated rendering imports."""
    digest = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if digest != BLOB:
        raise ValueError(f"Expected upstream blob {BLOB}; got {digest}")
    parsed = ast.parse(data.decode("utf-8"))
    names = {"NO_DESC", "NO_LATEX", "DEBUG", "syn_pattern", "stops"}
    nodes = [
        node for node in parsed.body
        if (
            isinstance(node, ast.Assign)
            and all(isinstance(t, ast.Name) and t.id in names for t in node.targets)
        ) or (
            isinstance(node, (ast.ClassDef, ast.FunctionDef))
            and node.name in {"Annotation", "run_evaluation"}
        )
    ]
    namespace = {"re": re, "SequenceMatcher": SequenceMatcher, "defaultdict": defaultdict}
    module = ast.fix_missing_locations(ast.Module(body=nodes, type_ignores=[]))
    exec(compile(module, SOURCE, "exec"), namespace)
    return namespace


def segment(formula):
    """Deliberately narrow baseline: single-letter identifiers in known LaTeX."""
    plain = re.sub(r"\\operatorname\{[^}]*\}", "", formula)
    plain = re.sub(r"\\[A-Za-z]+", "", plain)
    return list(dict.fromkeys(re.findall(r"\b[A-Za-z]\b", plain)))


def describe(symbol, prose):
    # A narrow definitional clause only. It intentionally misses coordinated
    # definitions, aliases and generalizations; those failures remain in results.
    match = re.search(rf"\b{re.escape(symbol)}\s+(?:is|be)\s+([^.;,]+)", prose)
    return match.group(1).strip() if match else NO_DESC


def context(item, scope):
    if scope == "none":
        return ""
    neighbor = item["context"]["neighboring"]["en"]
    if scope == "neighboring":
        return neighbor
    return " ".join([item["context"]["prior"]["en"], neighbor])


def annotation(namespace, case_id, record):
    ident = record["id"]
    return namespace["Annotation"](
        "project-fixtures", case_id, [ident], [record["description"]], [ident]
    )


def original_scores(namespace, gold, predictions):
    # Inject only fixture loaders; the original run_evaluation function
    # performs matching, counts, precision, recall and F1 unchanged.
    namespace.update(
        parse_args=lambda: SimpleNamespace(gold_dir=None, latex_dir=None, pred_dir=None),
        load_gold=lambda *unused: iter(gold),
        load_predictions=lambda *unused: iter(predictions),
    )
    output = {}
    for mode in MODES:
        for segmentation_only in (False, True):
            label = f"{mode}_{'segmentation' if segmentation_only else 'joint'}"
            console = io.StringIO()
            with redirect_stdout(console):
                precision, recall, f1 = namespace["run_evaluation"](
                    mode, "text", segmentation_only
                )
            output[label] = {
                "precision": precision, "recall": recall, "f1": f1,
                "original_counts": console.getvalue().strip(),
            }
    return output


def run(namespace, corpus, fixtures):
    cases = {item["id"]: item for item in corpus["cases"]}
    gold = [
        annotation(namespace, f["id"], record)
        for f in fixtures["cases"] for record in f["gold"]
    ]
    results = {}
    for scope in SCOPES:
        predictions = []
        records = []
        for f in fixtures["cases"]:
            item = cases[f["id"]]
            prose = context(item, scope)
            predicted = [
                {"id": ident, "description": describe(ident, prose)}
                for ident in segment(item["input"]["text"])
            ]
            predictions.extend(annotation(namespace, f["id"], p) for p in predicted)
            records.append({"id": f["id"], "predictions": predicted, "gold": f["gold"]})
        results[scope] = {
            "gold_count": len(gold), "prediction_count": len(predictions),
            "metrics": original_scores(namespace, gold, predictions),
            "cases": records,
        }
    probes = []
    for probe in fixtures["matcher_probes"]:
        expected = annotation(namespace, probe["id"], probe["gold"])
        observed = annotation(namespace, probe["id"], probe["prediction"])
        matches = {
            mode: getattr(observed, f"matches_pred_{mode}")(expected, "text", False)
            for mode in MODES
        }
        probes.append({**probe, "original_upstream_matches": matches})
    return results, probes


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, help="Verified upstream evaluator file; otherwise fetch pinned source")
    parser.add_argument("--output", type=Path, default=HERE / "output.json")
    args = parser.parse_args()
    if args.source:
        data = args.source.read_bytes()
    else:
        with urlopen(SOURCE, timeout=30) as response:
            data = response.read()
    namespace = load_evaluator(data)
    corpus = json.loads((ROOT / "corpus/cases.json").read_text(encoding="utf-8"))
    fixtures = json.loads((HERE / "fixture.json").read_text(encoding="utf-8"))
    results, probes = run(namespace, corpus, fixtures)
    result = {
        "attribution": "Codex (OpenAI), retrieval harness, fixture and extraction baseline; AutoMATES, original scorer",
        "status": "partial reproduction (upstream scorer on project data)",
        "source": SOURCE,
        "source_commit": COMMIT,
        "source_git_blob": BLOB,
        "python": sys.version.split()[0],
        "fixture_count": len(fixtures["cases"]),
        "scope_results": results,
        "matcher_probes": probes,
    }
    args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Original scoring methods executed for {len(results)} context conditions.")


if __name__ == "__main__":
    main()
