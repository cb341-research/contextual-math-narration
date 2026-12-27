# Read-Aloud Math

Read-Aloud Math evaluates simpler and extended mathematical verbalizations from five LLMs with and without surrounding text. This experiment reproduces its **score aggregation** and independently recomputes approximate sentence BLEU from the released text.

**Status:** partial reproduction executed locally, 27 December 2026.

## Source and commands

Volbach & Schlippe, *How Well Can LLMs Verbalize Mathematical Formulas? A Multi-Domain Evaluation*, [arXiv v1](https://arxiv.org/pdf/2610.24917), §III D and §IV Tables II–III. [Dataset repository commit 6a95064b](https://github.com/peter1706/verbalize-math-corpus/tree/6a95064b9e178066cd7e7414d5cec5ea0dcb0f13), 27 September 2026. The retrieved [CSV export](https://github.com/peter1706/verbalize-math-corpus/blob/6a95064b9e178066cd7e7414d5cec5ea0dcb0f13/verbalization_results/transcriptions_with_bleu_export_complete.csv) contains 120 formulas (six domains), 20 scores each, raw hypotheses and validated reference variants. Git blob SHA b218017e459d28a801ba12544c8be4993b99db41, 4,058,997 bytes, verified with `git hash-object`. No new model generation. The repository tree at that revision has no license file; original Wikipedia context and model text are therefore fetched on demand and not redistributed in this project.

From the project root:

```sh
python3 reproductions/read-aloud-math/reproduce.py
# Or supply a previously downloaded, identical pinned CSV:
python3 reproductions/read-aloud-math/reproduce.py --input /private/tmp/math-read-aloud.csv
```

Python 3.9.6, standard library only. The script fetches the pinned CSV, verifies its content hash, reaggregates all exported scores and independently computes multi-reference BLEU with the 5 validated standard or extended references per formula. It writes [output.json](output.json) containing overall, per-model, domain and token-range aggregates. The data stays local during processing.

## Measured results

All four exported means agree with the author's reported Table II totals and Table VI aggregate after rounding to one decimal. The independently calculated means differ slightly.

| Condition | Exported mean (BLEU points) | Independent mean (BLEU points) | Independent scores matched within 1e-5 |
| --- | ---: | ---: | ---: |
| Simple, without context | 69.308 | 69.516 | 570/600 |
| Simple, with context | 57.853 | 57.914 | 572/600 |
| Extended, without context | 29.013 | 29.137 | 479/600 |
| Extended, with context | 40.351 | 40.538 | 486/600 |
| All | 49.131 | 49.276 | 2107/2400 |

The top-scoring model in every condition is reproduced from the exported scores: OpenAI (75.895, 64.928), Claude (36.499), Grok (48.828), respectively. The independent rescoring agrees for 87.8% of 2,400 rows and has mean absolute deviation of 0.1666 BLEU points.

```mermaid
flowchart LR
    A["Pinned 120-formula export"] --> B["Stored 2,400 scores"]
    A --> C["Raw outputs and validated references"]
    B --> D["Mean by model / domain / size"]
    C --> E["Independent BLEU implementation"]
    E --> F["Compare per formula"]
    D --> G["Table II–III totals"]
    F --> H["87.8% exact-score agreement"]
```

![Measured comparison](comparison.png)

Regenerate the figure with `python3 reproductions/read-aloud-math/plot.py` (Matplotlib 3.9.4).

🤖 Independent normalization was inferred by testing case/punctuation alternatives against stored scores; lowercase plus ASCII punctuation removal excluding hyphen performed best among tested variants. This is a calibration/check rather than a verified reconstruction of the original preprocessing. Installing `sacrebleu==2.5.1` in an isolated venv failed because PyPI DNS was unavailable. The standard-library implementation uses clipped multi-reference 1–4-gram counts, exponential smoothing, effective order for short sentences and closest-length brevity penalty; 293 scores remain different. Exact source scoring is unverified.

The upstream task uses both preceding and following Wikipedia context, so its context effect differs from incremental reading in this project. BLEU measures wording overlap. It does not measure semantic fidelity or listener comprehension. The independent [common corpus experiment](../../benchmarks/README.md) checks those distinctions.

Bibliography: `volbach2026readaloud`, `volbach2026corpus` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)

🤖 AI author: Codex (OpenAI). Data and paper by Peter Volbach and Tim Schlippe.
