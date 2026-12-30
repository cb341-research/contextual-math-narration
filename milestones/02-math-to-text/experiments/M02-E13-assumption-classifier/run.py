#!/usr/bin/env python3
"""Original synthetic statement-role experiment. AI author: Codex (OpenAI)."""

import argparse
import csv
import io
import re
import time
from pathlib import Path

import numpy as np
import scipy
import sklearn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.pipeline import FeatureUnion, Pipeline

HERE = Path(__file__).resolve().parent
DATA = HERE / "statements.tsv"
PREDICTIONS = HERE / "predictions.tsv"
LABELS = ["definition", "type", "assumption", "result", "goal", "other"]
BASELINE_RULES = [
    ("other", r"\b(?:do not assume|no assumption|no longer needed|discharged|cannot be justified)\b"),
    ("definition", r"\b(?:denote[s]?|defin[e]|call|stands for|introduce the notation|means?|write|abbreviate|set .+ equal to)\b"),
    ("assumption", r"\b(?:assume|suppose|hypothesis|given|require|under the condition)\b"),
    ("goal", r"\b(?:show|remains to prove|want to establish|suffices|objective|must be justified|seek to prove|verify|demonstrate)\b"),
    ("result", r"\b(?:therefore|hence|it follows|theorem asserts|conclude|ensures|forces|implies|established|proves)\b"),
    ("type", r"\b(?:let .+ be|belongs to|take .+ from|ranges over|element of|domain|allowed values)\b"),
]


def read_data():
    with DATA.open(newline="", encoding="utf-8") as stream:
        attribution = next(stream)
        assert "Codex (OpenAI)" in attribution
        rows = list(csv.DictReader(stream, delimiter="\t"))
    assert len(rows) == len({row["id"] for row in rows})
    assert len(rows) == len({row["text"] for row in rows})
    assert {row["split"] for row in rows} == {"train", "test"}
    assert all(row["label"] in LABELS and row["text"] and row["family"] for row in rows)
    train = [row for row in rows if row["split"] == "train"]
    test = [row for row in rows if row["split"] == "test"]
    assert {row["family"] for row in train}.isdisjoint(row["family"] for row in test)
    assert {label: sum(row["label"] == label for row in train) for label in LABELS} == dict.fromkeys(LABELS, 10)
    assert {label: sum(row["label"] == label for row in test) for label in LABELS} == dict.fromkeys(LABELS, 6)
    for split in (train, test):
        assert {row["label"] for row in split} == set(LABELS)
    return train, test


def rule(text):
    for label, pattern in BASELINE_RULES:
        if re.search(pattern, text, flags=re.IGNORECASE):
            return label
    return "other"


def model():
    return Pipeline([
        ("features", FeatureUnion([
            ("word", TfidfVectorizer(ngram_range=(1, 2))),
            ("character", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5))),
        ])),
        ("classifier", LogisticRegression(C=1.0, max_iter=1000, random_state=0)),
    ])


def report(name, actual, predicted):
    print(f"\n{name}: accuracy {accuracy_score(actual, predicted):.4f}; "
          f"macro F1 {f1_score(actual, predicted, labels=LABELS, average='macro'):.4f}")
    print(classification_report(actual, predicted, labels=LABELS, digits=4, zero_division=0))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate data and reproduce recorded decisions.")
    args = parser.parse_args()
    train, test = read_data()
    train_labels = [row["label"] for row in train]
    test_labels = [row["label"] for row in test]
    test_text = [row["text"] for row in test]
    # Majority class has a six-way tie. Resolve deterministically by lexical order.
    majority_class = min(LABELS, key=lambda label: (-train_labels.count(label), label))
    majority = [majority_class] * len(test)
    rules = [rule(text) for text in test_text]

    classifier = model()
    start = time.perf_counter()
    classifier.fit([row["text"] for row in train], train_labels)
    fit_seconds = time.perf_counter() - start
    start = time.perf_counter()
    probabilities = classifier.predict_proba(test_text)
    test_seconds = time.perf_counter() - start
    learned = classifier.classes_[np.argmax(probabilities, axis=1)]

    print(f"Python dependencies: sklearn={sklearn.__version__}; numpy={np.__version__}; scipy={scipy.__version__}")
    print(f"Train {len(train)} regions, test {len(test)} regions. "
          f"Fit {fit_seconds:.6f}s; batch inference {test_seconds:.6f}s.")
    report("Majority", test_labels, majority)
    report("Rules", test_labels, rules)
    report("Learned", test_labels, learned)
    print("Learned confusion matrix (rows true, columns predicted):", LABELS)
    print(confusion_matrix(test_labels, learned, labels=LABELS))
    top_two = classifier.classes_[np.argsort(probabilities, axis=1)[:, -2:]]
    covered = [gold in roles for gold, roles in zip(test_labels, top_two)]
    covered_assumptions = sum(hit for gold, hit in zip(test_labels, covered) if gold == "assumption")
    print(f"Top-two nomination: {sum(covered)}/{len(test)} correct roles; "
          f"{covered_assumptions}/{test_labels.count('assumption')} assumptions.")

    output = io.StringIO(newline="")
    output.write("# AI author: Codex (OpenAI). Held-out predictions; probability is uncalibrated.\n")
    writer = csv.writer(output, delimiter="\t", lineterminator="\n")
    writer.writerow(["id", "gold", "majority", "rule", "learned"]
                    + [f"p_{label}" for label in classifier.classes_])
    for idx, (row, baseline, heuristic, prediction) in enumerate(zip(test, majority, rules, learned)):
        writer.writerow([row["id"], row["label"], baseline, heuristic, prediction]
                        + [f"{p:.5f}" for p in probabilities[idx]])
        if row["label"] != prediction:
            print(f"Error {row['id']}: {row['label']} -> {prediction}: {row['text']}")
    if args.check:
        # Exact decisions and stable rounded probabilities were recorded with pinned dependencies.
        # Avoid requiring matching wall times or platform-dependent last decimal rounding.
        with PREDICTIONS.open(newline="", encoding="utf-8") as stream:
            assert "Codex (OpenAI)" in next(stream)
            expected = list(csv.reader(stream, delimiter="\t"))
        actual = list(csv.reader(io.StringIO(output.getvalue().split("\n", 1)[1]), delimiter="\t"))
        assert expected[0] == actual[0] and len(expected) == len(actual)
        for old, new in zip(expected[1:], actual[1:]):
            assert old[:5] == new[:5]
            assert np.allclose(np.array(old[5:], dtype=float), np.array(new[5:], dtype=float), atol=1e-4, rtol=0)
        print("Recorded predictions reproduced.")
    else:
        PREDICTIONS.write_text(output.getvalue(), encoding="utf-8")


if __name__ == "__main__":
    main()
