#!/usr/bin/env python3
"""Reaggregate and independently rescore pinned Read-Aloud Math exports.

AI author: Codex (OpenAI). Upstream data: Volbach and Schlippe.
"""
import argparse
from collections import Counter
import csv
import hashlib
import json
import math
from pathlib import Path
from statistics import mean
import string
import sys
from urllib.request import urlopen

COMMIT = "6a95064b9e178066cd7e7414d5cec5ea0dcb0f13"
BLOB = "b218017e459d28a801ba12544c8be4993b99db41"
URL = f"https://raw.githubusercontent.com/peter1706/verbalize-math-corpus/{COMMIT}/verbalization_results/transcriptions_with_bleu_export_complete.csv"
MODELS = ("gemini", "deepseek", "openai", "claude", "grok")
CONDITIONS = {
    "simple_without_context": ("no_context_no_info", "transcription_no_context_no_info", "transcription_no_context_no_info"),
    "simple_with_context": ("with_context_no_info", "transcription_with_context_no_additional_info", "transcription_no_context_no_info"),
    "extended_without_context": ("no_context_with_info", "transcription_no_context_add_info", "transcription_with_context_and_additional_info"),
    "extended_with_context": ("with_context_with_info", "transcription_with_context_and_additional_info", "transcription_with_context_and_additional_info"),
}
# Inferred normalization explored against stored scores. This is not a documented
# upstream preprocessing step. ASCII hyphen is retained.
PUNCTUATION = str.maketrans("", "", string.punctuation.replace("-", ""))


def tokens(text):
    return text.lower().translate(PUNCTUATION).split()


def ngrams(sequence, order):
    return Counter(tuple(sequence[i:i + order]) for i in range(len(sequence) - order + 1))


def sentence_bleu(hypothesis, references):
    """Independent 4-gram BLEU with effective order and exponential smoothing."""
    length = len(hypothesis)
    if length == 0 or not any(set(hypothesis).intersection(ref) for ref in references):
        return 0.0
    closest_length = min((len(r) for r in references), key=lambda n: (abs(n - length), n))
    precision = []
    smooth = 1
    for order in range(1, min(4, length) + 1):
        hypothesis_counts = ngrams(hypothesis, order)
        reference_max = Counter()
        for ref in references:
            reference_max |= ngrams(ref, order)
        matched = sum((hypothesis_counts & reference_max).values())
        if not matched:
            smooth *= 2
            matched = 1.0 / smooth
        precision.append(matched / (length - order + 1))
    brevity_log = min(0.0, 1.0 - closest_length / length)
    return 100 * math.exp(brevity_log + mean(math.log(p) for p in precision))


def summarize(records):
    by_model = {
        model: {
            "exported_mean": mean(r["exported"] for r in records if r["model"] == model),
            "independent_mean": mean(r["independent"] for r in records if r["model"] == model),
        }
        for model in MODELS
    }
    differences = [abs(r["exported"] - r["independent"]) for r in records]
    return {
        "comparisons": len(records),
        "exported_mean": mean(r["exported"] for r in records),
        "independent_mean": mean(r["independent"] for r in records),
        "exact_within_1e-5": sum(d < 1e-5 for d in differences),
        "mean_absolute_difference": mean(differences),
        "by_model": by_model
    }


def read_rows(data):
    git_blob = hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest()
    if git_blob != BLOB:
        raise ValueError(f"Unexpected source blob {git_blob}, expected {BLOB}")
    csv.field_size_limit(sys.maxsize)
    rows = list(csv.DictReader(data.decode("utf-8-sig").splitlines(keepends=True)))
    if len(rows) != 120:
        raise ValueError(f"Expected 120 formulas, found {len(rows)}")
    return rows


def reproduce(rows):
    summaries = {}
    all_records = []
    for condition, (score_prefix, hypothesis_prefix, reference_prefix) in CONDITIONS.items():
        records = []
        for row in rows:
            refs = [tokens(row[f"{reference_prefix}_{model}_validated"]) for model in MODELS]
            for model in MODELS:
                hypothesis = tokens(row[f"{hypothesis_prefix}_{model}"])
                records.append({
                    "model": model,
                    "domain": row["category"],
                    "token_range": row["token_range"],
                    "exported": float(row[f"bleu_{score_prefix}_{model}"]),
                    "independent": sentence_bleu(hypothesis, refs)
                })
        summary = summarize(records)
        summary["by_domain"] = {
            domain: summarize([r for r in records if r["domain"] == domain])
            for domain in sorted({r["domain"] for r in records})
        }
        summary["by_token_range"] = {
            size: summarize([r for r in records if r["token_range"] == size])
            for size in sorted({r["token_range"] for r in records})
        }
        summaries[condition] = summary
        all_records.extend(records)
    return {
        "attribution": "Codex (OpenAI), analysis code; Volbach and Schlippe, upstream data",
        "source_url": URL,
        "source_commit": COMMIT,
        "source_git_blob": BLOB,
        "formulas": len(rows),
        "python": sys.version.split()[0],
        "metric": {
            "unit": "BLEU points (0–100)",
            "independent": "sentence BLEU, clipped multi-reference counts, 4 grams, effective order, exponential smoothing, inferred lowercase and ASCII punctuation removal excluding hyphen",
            "match_tolerance": 1e-5,
            "semantic_accuracy": "unmeasured",
        },
        "conditions": summaries,
        "overall": summarize(all_records),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, help="Local CSV; otherwise fetch the pinned public upstream file")
    parser.add_argument("--output", type=Path, default=Path(__file__).with_name("output.json"))
    args = parser.parse_args()
    if args.input:
        data = args.input.read_bytes()
    else:
        with urlopen(URL, timeout=30) as response:
            data = response.read()
    result = reproduce(read_rows(data))
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"{result['overall']['comparisons']} stored scores reaggregated; "
          f"{result['overall']['exact_within_1e-5']} independently matched.")


if __name__ == "__main__":
    main()
