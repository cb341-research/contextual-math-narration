#!/usr/bin/env python3
"""Variable Typing candidate-link baseline. AI author: Codex (OpenAI)."""

import argparse
import collections
import csv
import difflib
import hashlib
import io
import math
import re
import tarfile
import time
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import scipy
import sklearn
from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

HERE = Path(__file__).resolve().parent
ARCHIVE = HERE.parents[3] / ".ignored/M02-E15/N18-1028.Datasets.tgz"
EXPECTED_HASH = "f0b8e0f5061dee7ddf7c3531edb6e929c681959516e9d47bb8e039b77916e701"
RESULTS = HERE / "results.tsv"
SPLITS = {"training": "train", "development": "dev", "evaluation": "eval"}
THRESHOLDS = np.arange(0.05, 1.0, 0.05)


@dataclass
class Edge:
    document: str
    sentence: str
    target: int
    candidate: int
    gold: int
    distance: int
    features: dict

    @property
    def group(self):
        return self.document, self.sentence, self.target


def normalize(token):
    if token.startswith("<m:"):
        return token.split("/")[0]
    return token.lower().strip("_")


def math_ids(tokens):
    return tuple(token for token in tokens if token.startswith("<m:"))


def tokens_for_features(rows):
    return [
        "FORMULA" if row[1] in {"2", "3"} else normalize(row[0])
        for row in rows
    ]


def candidate_features(rows, target, candidate):
    tokens = tokens_for_features(rows)
    left, right = sorted((target, candidate))
    between = tokens[left + 1:right]
    features = {
        "log_distance": math.log1p(right - left),
        "gap_bin": str(min(right - left, 8)),
        "direction": "before" if candidate < target else "after",
        "interposed_formulae": between.count("FORMULA"),
        "interposed_types": sum(row[1] == "1" for row in rows[left + 1:right]),
        "type_token": tokens[candidate],
        "type_head": tokens[candidate].split("_")[-1],
        "sentence_length": math.log1p(len(tokens)),
    }
    for cue in ("is", "are", "be", "of", "denote", "denotes", "define",
                "defined", "let", "as", "a", "an", "the", ",", ";", "and", "="):
        features["between=" + cue] = cue in between
    for anchor, position in (("variable", target), ("type", candidate)):
        for offset in (-2, -1, 1, 2):
            index = position + offset
            features[f"{anchor}{offset:+}"] = tokens[index] if 0 <= index < len(tokens) else "BOUNDARY"
    return features


def load(archive_path):
    digest = hashlib.sha256(archive_path.read_bytes()).hexdigest()
    if digest != EXPECTED_HASH:
        raise ValueError(f"Unexpected archive SHA256: {digest}")
    sets = {}
    original_docs = {}
    stats = collections.Counter()
    with tarfile.open(archive_path) as archive:
        for split, short in SPLITS.items():
            with archive.extractfile(f"typing_data/delimited/{split}.dat") as file:
                raw = list(csv.DictReader(io.TextIOWrapper(file, encoding="utf8"), delimiter="\t"))
            original_docs[split] = {row["docid"] for row in raw}
            stats[f"{short}_source_sentences"] = len(raw)
            stats[f"{short}_source_documents"] = len(original_docs[split])
            by_math = collections.defaultdict(list)
            for ordinal, row in enumerate(raw):
                row["ordinal"] = ordinal
                key = tuple(normalize(token) for token in row["annotation"].split())
                by_math[math_ids(key)].append((row, key))
            with archive.extractfile(f"typing_data/deep_neural_network/datapoints_{short}.txt") as file:
                blocks = re.split(r"\n\s*\n", file.read().decode("utf8").strip())
            matched = {}
            edges = []
            previous_source = -1
            for block in blocks:
                rows = [line.split("\t") for line in block.splitlines()]
                assert all(len(row) == 6 for row in rows)
                target, = (i for i, row in enumerate(rows) if row[1] == "3")
                candidate, = (i for i, row in enumerate(rows) if row[4] == "TYPE")
                gold = int(rows[candidate][5])
                assert gold in (0, 1)
                stats[f"{short}_source_edges"] += 1
                stats[f"{short}_source_positive"] += gold
                key = tuple(row[2] if row[2].startswith("<m:") else normalize(row[0]) for row in rows)
                if key not in matched:
                    possible = by_math[math_ids(key)]
                    scores = sorted(
                        (difflib.SequenceMatcher(None, key, tokens, autojunk=False).ratio(), i)
                        for i, (_, tokens) in enumerate(possible)
                    )
                    if scores and scores[-1][0] >= 0.75 and (
                        len(scores) == 1 or scores[-1][0] > scores[-2][0] + 0.1
                    ):
                        matched[key] = possible[scores[-1][1]][0]
                    else:
                        matched[key] = None
                source = matched[key]
                if source is None:
                    stats[f"{short}_unmatched_edges"] += 1
                    continue
                # The two formats also preserve source row order.
                assert source["ordinal"] >= previous_source
                previous_source = source["ordinal"]
                # Check the annotation in the sentence-level file for every mapped edge. It indexes
                # candidate dictionary types, not only explicitly underscored tokens.
                target_id = rows[target][2]
                annotation = re.search(re.escape(target_id) + r"/(-?\d+)", source["annotation"])
                candidate_index = sum(row[1] == "1" for row in rows[:candidate])
                assert annotation and int(int(annotation.group(1)) == candidate_index) == gold
                edges.append(Edge(source["docid"], source["seqid"], target, candidate,
                                  gold, abs(target - candidate), candidate_features(rows, target, candidate)))
            sets[split] = edges
    train_docs, dev_docs, eval_docs = (original_docs[split] for split in SPLITS)
    stats["source_train_dev_overlap"] = len(train_docs & dev_docs)
    stats["source_train_eval_overlap"] = len(train_docs & eval_docs)
    stats["source_dev_eval_overlap"] = len(dev_docs & eval_docs)
    for split, excluded in (("training", dev_docs | eval_docs), ("development", eval_docs)):
        previous = sets[split]
        sets[split] = [edge for edge in previous if edge.document not in excluded]
        stats[f"{SPLITS[split]}_overlap_edges_removed"] = len(previous) - len(sets[split])
    usable_docs = [{edge.document for edge in sets[split]} for split in SPLITS]
    assert not any(usable_docs[i] & usable_docs[j] for i in range(3) for j in range(i))
    for split, short in SPLITS.items():
        edges = sets[split]
        stats[f"{short}_usable_edges"] = len(edges)
        stats[f"{short}_usable_positive"] = sum(edge.gold for edge in edges)
        stats[f"{short}_usable_documents"] = len({edge.document for edge in edges})
    return sets, stats


def groups(edges):
    grouped = collections.defaultdict(list)
    for i, edge in enumerate(edges):
        grouped[edge.group].append(i)
    for indices in grouped.values():
        assert sum(edges[i].gold for i in indices) <= 1
        assert len({edges[i].candidate for i in indices}) == len(indices)
    return grouped


def select(edges, scores, threshold):
    output = np.zeros(len(edges), dtype=int)
    for indices in groups(edges).values():
        top = max(indices, key=lambda i: (scores[i], -edges[i].candidate))
        if scores[top] >= threshold:
            output[top] = 1
    return output


def counts(edges, predictions):
    gold = np.array([edge.gold for edge in edges])
    tp = int(np.sum((gold == 1) & (predictions == 1)))
    fp = int(np.sum((gold == 0) & (predictions == 1)))
    fn = int(np.sum((gold == 1) & (predictions == 0)))
    tn = len(gold) - tp - fp - fn
    return tp, fp, fn, tn


def f1(edges, predictions):
    tp, fp, fn, _ = counts(edges, predictions)
    return 2 * tp / (2 * tp + fn + fp)


def add_metrics(stats, name, edges, predictions, scores):
    tp, fp, fn, tn = counts(edges, predictions)
    for label, value in zip(("tp", "fp", "fn", "tn"), (tp, fp, fn, tn)):
        stats[f"{name}_{label}"] = value
    grouped = groups(edges)
    typed = [indices for indices in grouped.values() if any(edges[i].gold for i in indices)]
    untyped = [indices for indices in grouped.values() if not any(edges[i].gold for i in indices)]
    stats[f"{name}_variables"] = len(grouped)
    stats[f"{name}_typed_variables"] = len(typed)
    stats[f"{name}_untyped_variables"] = len(untyped)
    stats[f"{name}_untyped_abstained"] = sum(not any(predictions[i] for i in indices) for indices in untyped)
    for k in (1, 2):
        stats[f"{name}_typed_top{k}"] = sum(
            any(edges[i].gold for i in sorted(indices, key=lambda i: (-scores[i], edges[i].candidate))[:k])
            for indices in typed
        )
    print(f"{name}: edge P={tp/(tp+fp):.4f}; R={tp/(tp+fn):.4f}; F1={2*tp/(2*tp+fp+fn):.4f}; "
          f"TP={tp} FP={fp} FN={fn} TN={tn}")
    print(f"  Typed variables {len(typed)}, untyped {len(untyped)}; "
          f"top1 {stats[f'{name}_typed_top1']}; top2 {stats[f'{name}_typed_top2']}; "
          f"untyped abstained {stats[f'{name}_untyped_abstained']}")


def output_text(stats):
    output = io.StringIO(newline="")
    output.write("# AI author: Codex (OpenAI). Aggregate measurements only; no dataset text or labels redistributed.\n")
    writer = csv.writer(output, delimiter="\t", lineterminator="\n")
    writer.writerow(("metric", "value"))
    writer.writerows(sorted(stats.items()))
    return output.getvalue()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, default=ARCHIVE)
    parser.add_argument("--check", action="store_true", help="Reproduce frozen aggregates if the archive is present.")
    args = parser.parse_args()
    if not args.archive.is_file():
        if args.check:
            with RESULTS.open(encoding="utf8") as file:
                assert "Codex (OpenAI)" in next(file)
                rows = list(csv.DictReader(file, delimiter="\t"))
            values = {row["metric"]: int(row["value"]) for row in rows}
            assert len(values) == len(rows)
            assert values["eval_usable_edges"] == 11522
            for method in ("nearest", "learned"):
                assert sum(values[f"{method}_{part}"] for part in ("tp", "fp", "fn", "tn")) == values["eval_usable_edges"]
            print("Frozen aggregate consistency checked; archive absent, training reproduction skipped.")
            return
        parser.error(f"Dataset unavailable at {args.archive}; see README for authorised source and hash.")

    sets, stats = load(args.archive)
    train, dev, test = (sets[split] for split in SPLITS)
    learner = make_pipeline(DictVectorizer(), LogisticRegression(C=1.0, max_iter=1000, random_state=0))
    start = time.perf_counter()
    learner.fit([edge.features for edge in train], [edge.gold for edge in train])
    fit_time = time.perf_counter() - start
    dev_scores = learner.predict_proba([edge.features for edge in dev])[:, 1]
    threshold = max(THRESHOLDS, key=lambda candidate: (f1(dev, select(dev, dev_scores, candidate)), candidate))
    stats["learned_threshold_percent"] = round(100 * threshold)
    start = time.perf_counter()
    test_scores = learner.predict_proba([edge.features for edge in test])[:, 1]
    test_time = time.perf_counter() - start
    nearest_scores = -np.array([edge.distance for edge in test], dtype=float)
    nearest = select(test, nearest_scores, -np.inf)
    learned = select(test, test_scores, threshold)
    print(f"sklearn={sklearn.__version__}; numpy={np.__version__}; scipy={scipy.__version__}")
    print(f"Fit {fit_time:.4f}s; batch score {test_time:.4f}s; threshold {threshold:.2f}.")
    add_metrics(stats, "nearest", test, nearest, nearest_scores)
    add_metrics(stats, "learned", test, learned, test_scores)
    print("\nDiagnostic IDs, no source text:")
    # A few deterministic cases for inspecting our false-positive/negative mechanisms.
    for name, condition in (
        ("nearest repaired", lambda i: test[i].gold and nearest[i] == 0 and learned[i] == 1),
        ("learned missed", lambda i: test[i].gold and learned[i] == 0),
        ("untyped guessed", lambda i: learned[i] == 1 and not test[i].gold),
    ):
        index = next(i for i in range(len(test)) if condition(i))
        e = test[index]
        print(name, e.document, e.sentence, "target offset", e.target, "candidate offset", e.candidate,
              f"distance {e.distance}; score {test_scores[index]:.3f}")
    text = output_text(stats)
    if args.check:
        assert text == RESULTS.read_text(encoding="utf8")
        print("Recorded aggregates reproduced.")
    else:
        RESULTS.write_text(text, encoding="utf8")


if __name__ == "__main__":
    main()
