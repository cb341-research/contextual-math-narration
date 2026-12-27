#!/usr/bin/env python3
"""Conceptual CARMEN pipeline with real pylatexenc normalization (v2.10).

AI author: Codex (OpenAI). Literature: Joice and Sathya (2025).
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys

import pylatexenc
from pylatexenc.latex2text import LatexNodes2Text

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
PATTERN = re.compile(
    r"\$(?P<inline>[^$]+?)\$|\\\[(?P<display>.*?)\\\]|"
    r"\\begin\{equation\}(?P<equation>.*?)\\end\{equation\}", re.DOTALL
)
TEMPLATES = {
    "en": {
        "fraction": "{0} divided by {1}",
        "power": "{0} raised to the power {1}",
        "root": "square root of {0}",
        "integral": "integral from {0} to {1} of {2} of {3}, with respect to {4}",
        "summation": "sum of {3} sub {4}, from {0} equals {1} to {2}",
        "limit": "limit of {2} of {3} as {0} approaches {1}",
        "derivative": "derivative of {0} with respect to {1}",
        "cardinality": "the cardinality of {0} equals {1}",
        "determinant": "the determinant of {0} equals {1}",
        "absolute-value": "the absolute value of {0} equals {1}",
        "bars-unknown": "{0} between vertical bars equals {1}. The meaning of the bars is unclear",
        "function": "{0} applied to {1}",
        "product": "{0} multiplied by {1}",
        "function-unknown": "{0} followed by open parenthesis {1} close parenthesis. The intended operation is unclear",
        "fallback": "The written expression requires structured interpretation.",
    },
    "de": {
        "fraction": "{0} geteilt durch {1}",
        "power": "{0} hoch {1}",
        "root": "Quadratwurzel von {0}",
        "integral": "Integral von {0} bis {1} über {2} von {3}, bezüglich {4}",
        "summation": "Summe von {3} Index {4}, für {0} gleich {1} bis {2}",
        "limit": "Grenzwert von {2} von {3}, für {0} gegen {1}",
        "derivative": "Ableitung von {0} nach {1}",
        "cardinality": "die Kardinalität von {0} ist gleich {1}",
        "determinant": "die Determinante von {0} ist gleich {1}",
        "absolute-value": "der Absolutbetrag von {0} ist gleich {1}",
        "bars-unknown": "{0} zwischen senkrechten Strichen ist gleich {1}, die Bedeutung der Striche ist unklar",
        "function": "{0} angewandt auf {1}",
        "product": "{0} multipliziert mit {1}",
        "function-unknown": "{0} gefolgt von Klammer auf {1} Klammer zu, die gemeinte Operation ist unklar",
        "fallback": "Der schriftliche Ausdruck braucht eine strukturierte Interpretation.",
    },
}
MATH_PATTERNS = (
    (r"d([A-Za-z])/d([A-Za-z])", "derivative"),
    (r"([A-Za-z0-9]+)/([A-Za-z0-9]+)", "fraction"),
    (r"([A-Za-z0-9]+)\^([A-Za-z0-9]+)", "power"),
    (r"√\(([A-Za-z0-9]+)\)", "root"),
    (r"∫_([A-Za-z0-9]+)\^([A-Za-z0-9]+)\s*([A-Za-z])\(([A-Za-z])\)\s*d([A-Za-z])", "integral"),
    (r"∑_([A-Za-z])=([A-Za-z0-9]+)\^([A-Za-z0-9]+)\s*([A-Za-z])_([A-Za-z])", "summation"),
    (r"lim_([A-Za-z])\s*→\s*([A-Za-z0-9]+)\s*([A-Za-z])\(([A-Za-z])\)", "limit"),
)
BAR_CUES = {
    "en": {"cardinality": r"\bcardinality\b", "determinant": r"\bdeterminant\b", "absolute-value": r"\babsolute value\b"},
    "de": {"cardinality": r"\bkardinalität\b", "determinant": r"\bdeterminante\b", "absolute-value": r"\b(?:absolutbetrag|betrag)\b"},
}
FUNCTION_CUES = {
    "en": {"function": r"\bfunction\b", "product": r"\b(?:product|multiplication)\b"},
    "de": {"function": r"\bfunktion\b", "product": r"\b(?:produkt|multiplikation)\b"},
}


def unique_cue(cues, context, fallback):
    matches = [label for label, pattern in cues.items() if re.search(pattern, context.lower())]
    return matches[0] if len(matches) == 1 else fallback


def verbalize(source, normalized, context, language):
    """Limited independent rules guided by the paper's pattern families."""
    templates = TEMPLATES[language]
    if source.count(r"\frac") > 1:
        # LatexNodes2Text may flatten nested fractions; retain written source and
        # flag it for a structured reader instead of reading the lossy result.
        return templates["fallback"], "lossy-normalization", "deferred"
    if r"\ker" in source and "ker" not in normalized:
        return templates["fallback"], "lossy-normalization", "deferred"
    bar_match = re.fullmatch(r"\|\s*([A-Za-z])\s*\|\s*=\s*([0-9]+)", normalized)
    if bar_match:
        rule = unique_cue(BAR_CUES[language], context, "bars-unknown")
        return templates[rule].format(*bar_match.groups()), rule, (
            "ambiguous" if rule == "bars-unknown" else "transcribed"
        )
    call_match = re.fullmatch(r"([A-Za-z])\(([A-Za-z])\)", normalized)
    if call_match:
        rule = unique_cue(FUNCTION_CUES[language], context, "function-unknown")
        return templates[rule].format(*call_match.groups()), rule, (
            "ambiguous" if rule == "function-unknown" else "transcribed"
        )
    for pattern, rule in MATH_PATTERNS:
        match = re.fullmatch(pattern, normalized)
        if match:
            return templates[rule].format(*match.groups()), rule, "transcribed"
    return templates["fallback"], "unsupported-pattern", "deferred"


def document_run(document, language, scope):
    """Three inspectable stages: regex detection, real Latex2Text, contextual rules."""
    parts = []
    records = []
    position = 0
    normalizer = LatexNodes2Text(math_mode="text")
    for match in PATTERN.finditer(document):
        prefix = document[:match.start()]
        context = prefix if scope == "prefix" else ""
        kind = match.lastgroup
        source = match.group(kind)
        normalized = normalizer.latex_to_text("$" + source + "$").strip()
        spoken, rule, status = verbalize(source, normalized, context, language)
        parts.extend((document[position:match.start()], spoken if status != "deferred" else match.group(0)))
        position = match.end()
        records.append({
            "format": kind, "source": source, "normalized": normalized,
            "context": context, "rule": rule, "status": status, "transcript": spoken,
        })
    parts.append(document[position:])
    return {"expressions": records, "reconstructed_document": "".join(parts)}


def inputs():
    corpus = json.loads((ROOT / "corpus/cases.json").read_text(encoding="utf-8"))
    for item in corpus["cases"]:
        if item["id"] in {"c01", "c04", "c05", "c06", "c07", "c10"}:
            for language in TEMPLATES:
                context = item["context"]["prior"][language] + " " + item["context"]["neighboring"][language]
                yield item["id"], language, context.strip() + " $" + item["input"]["text"] + "$"
    patterns = [
        ("fraction", r"\frac{a}{b}", "inline"),
        ("power", "x^n", "inline"),
        ("root", r"\sqrt{a}", "inline"),
        ("integral", r"\int_a^b f(x)\,dx", "display"),
        ("summation", r"\sum_{i=1}^n a_i", "equation"),
        ("limit", r"\lim_{x\to0} f(x)", "display"),
        ("derivative", r"\frac{dy}{dx}", "inline"),
    ]
    wrappers = {"inline": ("$", "$"), "display": (r"\[", r"\]"), "equation": (r"\begin{equation}", r"\end{equation}")}
    for name, formula, kind in patterns:
        begin, end = wrappers[kind]
        for language in TEMPLATES:
            yield name, language, begin + formula + end
    for language, contexts in {
        "en": ("Here f is a function.", "Here f and x are factors and the notation denotes their product."),
        "de": ("Hier ist f eine Funktion.", "Hier sind f und x Faktoren und die Schreibweise bezeichnet ihr Produkt."),
    }.items():
        for name, context in zip(("call-function", "call-product"), contexts):
            yield name, language, context + " $f(x)$"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE / "output.json")
    args = parser.parse_args()
    if pylatexenc.__version__ != "2.10":
        raise RuntimeError(f"Required pylatexenc 2.10, found {pylatexenc.__version__}")
    results = []
    for case_id, language, document in inputs():
        for scope in ("none", "prefix"):
            run = document_run(document, language, scope)
            results.append({"id": case_id, "language": language, "scope": scope, "document": document, **run})
    counts = {}
    for language in TEMPLATES:
        counts[language] = {}
        for scope in ("none", "prefix"):
            counts[language][scope] = Counter(
                expr["status"] for row in results if row["language"] == language and row["scope"] == scope
                for expr in row["expressions"]
            )
    output = {
        "attribution": "Codex (OpenAI), conceptual rule pipeline; Philippe Faist, pylatexenc",
        "status": "conceptual reimplementation; not author's CARMEN code",
        "python": sys.version.split()[0],
        "pylatexenc_version": pylatexenc.__version__,
        "cases": results,
        "counts": counts,
    }
    args.output.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(counts, indent=2))


if __name__ == "__main__":
    main()
