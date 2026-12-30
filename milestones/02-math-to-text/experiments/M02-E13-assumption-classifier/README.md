# M02-E13 — Local statement-role classification

**Question.** Can a lightweight classifier propose which earlier statement regions contain mathematical grounding evidence, using only a small training corpus? What kinds of mistakes would make it unsafe to accept the proposals as active assumptions?

🤖 AI author: Codex (OpenAI), 30 December 2026. Executed local experiment on original AI-authored synthetic statements. Research annotations and single-label decisions have not been independently reviewed.

## 1. Data and methods

[Statements](statements.tsv) contains 96 English statement regions, each with a unique ID, split, template family, role and exact text. There are 60 training regions (two per family across 30 distinct families) and 36 test regions (one per family across 36 different families), balanced across the six roles. No template family occurs in both splits. Distinct wording is intentional, although some lexical cues recur. The test cases contain local and rebound notation, negation, conditional results, proof goals and hypotheses with ended or unclear lifetimes.

| Role | Annotation meaning |
| --- | --- |
| Definition | Introduces a new meaning or name for an object, operation or notation. |
| Type | Declares an object's mathematical kind, domain or membership. |
| Assumption | Introduces a provisional premise for the current argument or branch. |
| Result | Reports a theorem, derived relation or established assertion. |
| Goal | States a claim that remains to be justified or checked. |
| Other | Navigation, commentary, absence or removal of a premise, and similar regions. |

These are intended primary roles on constructed examples. Some real sentences are multi-role, for example declarations that impose an invertibility assumption. The corpus convention labels a declaration focused on a restriction of an already chosen object as an assumption. A negative assertion can be an active assumption, while denial of having assumed something is other. A conditional theorem is a result and does not itself introduce an active hypothesis into a proof.

Three predictors in [run.py](run.py) were specified with the dataset before the first score was calculated:

- Majority: choose the most frequent training role, breaking the six-way tie alphabetically (assumption).
- Rule baseline: ordered case-insensitive regular expressions for notation, type, premise, established result and goal cues, with common premise denials and discharges handled first; unmatched regions are other. The cues were authored together with this synthetic corpus, with no post-run adjustment. This baseline is thus not an independently developed or blind comparator.
- Learned ML: fit word unigram/bigram and character-within-word three-to-five-gram TF-IDF features on training regions only, concatenate the feature vectors, and fit scikit-learn logistic regression (C = 1, maximum 1000 iterations, random state 0). Predict the highest-scoring role. No hyperparameter search or test-driven model adjustment was performed.

The method tests basic region classification before scope resolution and source-linked claim extraction, as motivated by [Kang et al. (2020), HEDDEx](https://doi.org/10.18653/v1/2020.sdp-1.22) and [the context retrieval literature review](../../../../literature/context-retrieval-ml.md).

## 2. Recorded results

[Held-out predictions](predictions.tsv) preserves every prediction and the learned model's uncalibrated per-role probabilities. Results from the first execution:

| Predictor | Correct / 36 | Accuracy | Macro F1 |
| --- | ---: | ---: | ---: |
| Majority | 6 | 0.1667 | 0.0476 |
| Rule baseline | 25 | 0.6944 | 0.7178 |
| Learned ML | 19 | 0.5278 | 0.5205 |

The learned model took approximately 0.039 s to fit and 0.0063 s to predict the complete test batch. These first-run wall-clock measurements exclude Python import and process startup, and are illustrative on the local Apple Silicon machine (arm64, Python 3.9.6). The output checker independently reran training and reproduced the recorded decisions. No remote model calls were made.

| Role | ML precision | ML recall | ML F1 | Rule F1 |
| --- | ---: | ---: | ---: | ---: |
| Definition | 0.4000 | 0.3333 | 0.3636 | 0.9091 |
| Type | 0.5000 | 0.8333 | 0.6250 | 0.5000 |
| Assumption | 0.4286 | 0.5000 | 0.4615 | 0.6667 |
| Result | 0.5000 | 0.3333 | 0.4000 | 0.9091 |
| Goal | 0.6000 | 0.5000 | 0.5455 | 0.8000 |
| Other | 0.8000 | 0.6667 | 0.7273 | 0.5217 |

A descriptive post-run candidate nomination diagnostic retains the two highest scoring roles instead of selecting one. The correct role appears among those candidates for 27 out of 36 regions (75%), and still for only three of the six assumption regions. Broader nomination may preserve potential evidence for subsequent processing, but simple top-two prediction does not restore missing premise recall here.

### Selected errors and their consequences

| ID and exact text | Gold | Rule | ML | Consequence |
| --- | --- | --- | --- | --- |
| te04. In this example only, rank denotes the number of nonzero rows. | Definition | Definition | Type | Missed local notation rebinding. |
| te13. For the theorem below, require that the determinant does not vanish. | Assumption | Assumption | Result | Converts a necessary premise into an established fact. |
| te14. In the present branch only, x is negative. | Assumption | Other | Other | Both omit a current branch premise. |
| te21. For every matrix A, if A is invertible then its determinant is not zero. | Result | Other | Result | Rule misses a conditional theorem without familiar cues. |
| te25. The claim that must be justified is that the determinant is negative. | Goal | Goal | Assumption | Learned model treats an unproved goal as a premise. |
| te31. The preceding hypothesis of invertibility is now discharged. | Other | Other | Assumption | Could incorrectly retain a closed assumption. |
| te32. No assumption of continuity is made in this section. | Other | Other | Other | Both recognize an explicit premise denial in this fixture. |

## 3. Interpretation

The simple rule baseline outperforms the learned model on this small, artificial split, though both miss premise evidence and confuse statement roles. The result tests only candidate identification under authored labels, with no measurement of PDF extraction, exact claim boundaries, relevance to a formula, active scope, or downstream transcript fidelity. One region may require multiple roles and the label distribution in real documents is unknown. There is no external corpus, independently annotated test set, statistical generalization estimate, causal ablation or reader study. Template disjointness is a limited test of wording changes since the same author created both splits and the rules.

In a hybrid architecture, current evidence favours inexpensive rules as a candidate source, alongside broad lexical/semantic retrieval with high recall. The model scores can serve as additional weak candidate signals when an independently labelled corpus supports that decision. Typed source-linked claim extraction and scope resolution must distinguish an active assumption from a discharged one, a conditional antecedent, or a proof goal. Neither predictor should automatically establish a fact or exclude all regions assigned the other label. A later experiment should independently label whole document prefixes, annotate scope start/end positions and exact mathematical claim spans, and compare evidence completeness and end-to-end transcript errors for rules, ML, a combined retriever and direct prompting.

## 4. Reproduce

From the repository root:

```sh
python3 -m venv .ignored/e13-venv
.ignored/e13-venv/bin/pip install -r milestones/02-math-to-text/experiments/M02-E13-assumption-classifier/requirements.txt
.ignored/e13-venv/bin/python milestones/02-math-to-text/experiments/M02-E13-assumption-classifier/run.py --check
```

The checker validates fixture consistency and split isolation, fits the model locally and checks exact prediction decisions and probability tolerance against the recorded TSV. Running the same script without the check flag regenerates the predictions. No downloads are needed once the listed dependencies are installed. The machine-readable artifacts use TSV fields documented here and checked by the runner.
