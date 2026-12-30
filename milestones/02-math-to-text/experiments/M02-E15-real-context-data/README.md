# M02-E15 — Variable type context on real annotated data

**Research question.** Given an identifier occurrence and candidate mathematical type spans in the same sentence, can a lightweight local model identify the defining span or withhold an association better than proximity alone?

🤖 AI author: Codex (OpenAI), 30 December 2026. Executed local adaptation of a published research task, with no provider calls or independent human scoring. Source annotations remain credited to their original authors.

## 1. Source and permitted use

Stathopoulos, Baker, Rei and Teufel (2018), [Variable Typing: Assigning Meaning to Variables in Mathematical Text](https://doi.org/10.18653/v1/N18-1028), define a sentence-level task linking variable occurrences to candidate type terms. Their [ACL Anthology record](https://aclanthology.org/N18-1028/) provides a downloadable research dataset. The paper describes data distribution under an Open Data Commons licence (§§1, 8); the actual archive's README identifies this particular attachment as a pre-release and prohibits redistribution. Its local research use follows the authors' published purpose, with the more restrictive archive notice respected.

- Source attachment: [N18-1028.Datasets.tgz](https://aclanthology.org/attachments/N18-1028.Datasets.tgz), retrieved on 30 December 2026.
- SHA-256: `f0b8e0f5061dee7ddf7c3531edb6e929c681959516e9d47bb8e039b77916e701`.
- Contents used: sentence-level `typing_data/delimited/{training,development,evaluation}.dat` and edge-level `typing_data/deep_neural_network/datapoints_{train,dev,eval}.txt`.
- The archive is retained only in gitignored local working storage. The repository records the reconstruction method, aggregate outcomes and a few diagnostic source identifiers. No source text, per-example labels, learned weights or raw annotation data are redistributed.

## 2. Reproducible split and baseline

The supplied corpus has 7,803 sentences and 33,524 labelled candidate edges, matching Table 1 of the paper. It contains some source document IDs common to the released splits (42 train–development, 38 train–test, 3 development–test). To ensure document isolation, retain the evaluation set, remove evaluation documents from development and remove both development and evaluation documents from training.

The released neural-network datapoints expose supplied candidate type positions and the target occurrence, but omit the source document ID. The runner joins the two formats using the complete ordered mathematical identifier sequence (the original corpus IDs, not rendered formula strings) and normalized word-token sequence similarity. It selects only a uniquely best match scoring at least 0.75, with more than 0.10 lead if multiple possible matches exist. The sentence-level row order is independently checked to be nondecreasing. For every mapped edge, the target identifier and candidate type index agree with its sentence-level gold annotation. Eight training edges fail the conservative join and are excluded. Every evaluation edge is retained.

| Data | Released edges | Usable edges | Usable positive edges | Usable document IDs |
| --- | ---: | ---: | ---: | ---: |
| Training | 17,159 | 16,968 | 1,979 | 2,459 |
| Development | 4,843 | 4,833 | 456 | 658 |
| Evaluation | 11,522 | 11,522 | 1,049 | 1,584 |

The reduction in documents relative to the sentence files includes sentences without eligible candidate edges. A source document may supply several sentence regions. No shared source document IDs remain across processed splits; potential near-duplicate content across different arXiv IDs was not tested.

### Predictors

- Nearest type. For each target variable, select the supplied candidate with minimum token distance; break ties toward the earlier candidate. This baseline always assigns a type.
- Pair scorer. Train a logistic regression binary classifier (C = 1, maximum iterations 1000, random state 0) on candidate edge features: token distance and direction, intervening formulae and candidate types, connective words, a two-token window on each side of the variable and type, normalized candidate type string and final lexical component, and sentence length. Corpus formula IDs and gold annotation fields are used only for grouping, alignment and supervision; model features replace formulae with a common placeholder. Use the highest scoring candidate for each variable with a confidence threshold; otherwise abstain. Select the threshold from 0.05–0.95 in steps of 0.05 using positive-edge F1 on development, resolving ties toward the stricter threshold. The chosen threshold is 0.30.

The benchmark supplies full sentence context and pre-detected variables and candidate types from a type dictionary. This makes the task a controlled link-selection stage. It neither identifies these spans from raw PDF input nor establishes preceding-only context, active scope or semantic validity.

## 3. Recorded measurements

[Aggregate evidence](results.tsv) contains integer counts for the following results. Precision, recall and F1 concern the positive candidate edges.

| Method | Precision | Recall | F1 |
| --- | ---: | ---: | ---: |
| Nearest type | 0.3030 | 0.8294 | 0.4439 |
| Learned local pair scorer | 0.7798 | 0.7359 | 0.7572 |

The nearest-type F1 matches the authors' Table 5 result. The paper's BiLSTM edge classifier reaches F1 0.7898 with its original training split and different input features and model. The adapted split here avoids overlap between distinct source documents; published model performance is useful context for the task, with a direct model comparison requiring equal training conditions.

| Candidate selection diagnostic | Nearest type | Pair scorer |
| --- | ---: | ---: |
| Correct type ranked first, among 1,049 typed variables | 870 | 912 |
| Correct type among first two, same denominator | 980 | 987 |
| Correct abstention, among 1,822 untyped variables | 0 | 1,662 |

There are 2,871 variables with candidate edges in the evaluation subset. Typed-only ranking measures exclude variables with no positive candidate; compare them together with the abstention and edge metrics. The ranking diagnostic considers the scores before the selection threshold is applied.

First-run local measurements (Apple Silicon arm64, Python 3.9.6) were 1.20 s for fitting and 0.19 s for computing all 11,522 evaluation edge scores after features were prepared. Extraction, archive alignment, Python startup, development threshold selection and grouping are excluded. These timings are illustrative rather than a hardware-independent throughput claim.

### Error analysis

The learned model makes fewer false associations, while withholding some valid typed cases. In this run 218 incorrect edges were selected and 277 true edges missed. The source rows below can be inspected directly in the locally downloaded archive. Table descriptions report error mechanisms without reproducing source text, and selection is illustrative (the first encountered example of each error condition in dataset order).

| Source ID / sentence | Observation |
| --- | --- |
| 0903.2495 / 162 | A coordinated definition involves several named mathematical objects. The nearest candidate selects the wrong type for one variable, whereas the learned context chooses the correct candidate despite a three-token separation. |
| 0708.3814 / 158 | A noun following a variable identifies its type in a longer nested expression. The learned scorer assigns this adjacent valid candidate only 0.083, below the abstention threshold. |
| 0801.1665 / 84 | A long figure caption lists physical parameter values. The learned scorer assigns a nearby generic value-related term to a variable with no annotated type in the sentence; its 0.330 score passes the threshold. |

The source annotation can designate a parameter, index, type outside the sentence or other untyped situation. Such negative labels are treated as no positive edge in this binary task, following the published setup. The classifier abstains on their combined set and does not distinguish those reasons. Its uncalibrated score is insufficient to establish a mathematical fact.

## 4. Implications and limitations

This complements [M02-E13](../M02-E13-assumption-classifier/README.md), which measures prospective statement roles on synthetic short statements. The real-data result supports training a small **candidate relation model given supplied mathematical entities and candidate spans**, with clear improvements over nearest-only links. A larger, naturally occurring annotated corpus enables learning this particular lexical/structural linking task; the two experiments have different inputs, labels and success criteria.

Our pipeline still requires automatically finding definition/type/assumption candidates, resolving source-order and proof-scope lifetimes, attributing typed claims to exact evidence, and preserving the author’s statements in the transcript. A real PDF lacks the dictionary-detected spans supplied here. Formula IDs in this data are occurrence identifiers, limiting access to visual mathematical form and structure. The sentence may include prose after the variable, and absence of a type within the sentence may indicate that necessary information appears elsewhere in the document. Future tests should use complete prefixes and explicitly labelled active evidence, unresolved bindings and scope changes. The independent role/type extraction, scope selector and transcription stages remain research tasks.

## 5. Reproduction

From the repository root, download the research attachment from its official public record into ignored local storage:

```sh
mkdir -p .ignored/M02-E15
curl --fail --location \
  https://aclanthology.org/attachments/N18-1028.Datasets.tgz \
  --output .ignored/M02-E15/N18-1028.Datasets.tgz
python3 -m venv .ignored/e15-venv
.ignored/e15-venv/bin/pip install -r milestones/02-math-to-text/experiments/M02-E15-real-context-data/requirements.txt
.ignored/e15-venv/bin/python milestones/02-math-to-text/experiments/M02-E15-real-context-data/run.py --check
```

[Runner](run.py) verifies the archive's SHA-256 before reading its members in memory, validates matched gold annotations and group uniqueness, checks document isolation, trains locally and checks the frozen aggregate counts. An alternative archive path can be supplied with `--archive`. Run without `--check` to regenerate the aggregate record. The normal project check without the ignored archive explicitly validates only frozen aggregate consistency and reports that training reproduction was skipped. Full reproduction requires the archive and pinned dependencies. No raw research data is committed.
