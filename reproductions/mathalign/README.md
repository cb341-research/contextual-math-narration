# MathAlign

MathAlign links identifiers in mathematical formulas to natural-language definitions in their surrounding document text. This supports symbol resolution before verbalization. The experiment runs the **actual upstream annotation scorer** on a narrow, local definition-extraction probe.

**Status:** partial reproduction executed, 27 December 2026. Full image recognition, Odin extraction and official-dataset replication are pending.

## Source and scope

- Alexeeva et al., *MathAlign: Linking Formula Identifiers to their Contextual Natural Language Descriptions*, [LREC 2020, pp. 2204–2212](https://aclanthology.org/2020.lrec-1.269.pdf), especially §4.2, §5.1 and Table 3 (§6, p. 2210).
- [AutoMATES historical source](https://github.com/ml4ai/automates/tree/8de5be301e86b6297a4d4e58bec8ffe275c14771), commit 8de5be301e86b6297a4d4e58bec8ffe275c14771, 19 May 2020 (latest accessible revision before June 2020). Exact relation to the paper's run is unverified. [Evaluator](https://github.com/ml4ai/automates/blob/8de5be301e86b6297a4d4e58bec8ffe275c14771/src/apps/pdfalign/align_latex/evaluate_alignments.py) contains the original Annotation matcher and run_evaluation method. Git blob SHA 87ead87d39970162eef1ae21e6cf56b7249fa7fd, verified. The historical tree had no license file; the upstream source is fetched locally on demand and is not redistributed.
- [MathAlign-Eval dataset](https://osf.io/bdxmr/) was unavailable to the web tool and OSF API curl failed DNS resolution. Git clone/ls-remote also failed DNS. The full extraction pipeline needs Scala 2.12.4, CLU processors/Odin 7.5.1 and legacy dependencies in [build.sbt](https://github.com/ml4ai/automates/blob/8de5be301e86b6297a4d4e58bec8ffe275c14771/src/text_reading/build.sbt). Scala and sbt were absent locally. Installing an entire historical environment was timeboxed. Source was recovered via the public GitHub connector.

## Run

Python 3.9.6, standard library.

```sh
python3 reproductions/mathalign/reproduce.py
# Offline using the exact evaluator previously retrieved:
python3 reproductions/mathalign/reproduce.py --source /private/tmp/mathalign-evaluate-8de5be.py
```

The harness verifies the source's Git blob, isolates the actual Annotation class and run_evaluation function with their required constants/imports, and passes fixture annotations into the original scorers. It does not execute rendering/OCR or the Odin extraction pipeline.

[fixture.json](fixture.json) selects seven English corpus cases with 11 manually annotated identifier-description links based on their source prose. A limited regex baseline strips LaTeX commands, recognizes only single ASCII-letter identifiers, and extracts descriptions from the first matching assertion of the form `x is …` or `let x be …`. It tests no preceding context, neighboring prose, and prior plus neighboring prose. It does not use the reference descriptions to construct predictions.

```mermaid
flowchart LR
    A["LaTeX formula"] --> C["Local single-letter identifier rule"]
    B["Permitted preceding prose"] --> D["Local definition-clause rule"]
    C --> D
    D --> E["Candidate links"]
    F["Manual fixture links"] --> G["Original upstream MathAlign scorer"]
    E --> G
    G --> H["Strict / lenient / soft F1"]
```

## Results

Measured from the original upstream scoring functions. The selected cases were authored by this project; these F1 scores are specific to the small fixture and not comparable to MathAlign's Table 3 corpus results.

| Context | Strict segmentation F1 | Lenient segmentation F1 | Strict joint F1 | Lenient joint F1 | Soft joint F1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| None | 0.909 | 1.000 | 0.182 | 0.182 | 0.182 |
| Neighboring | 0.909 | 1.000 | 0.182 | 0.273 | 0.273 |
| Prior + neighboring | 0.909 | 1.000 | 0.545 | 0.727 | 0.727 |

[output.json](output.json) includes actual precision, recall, counts, gold and predicted pairs. With prior context, the simple extractor recovers six of eleven strict joint matches. Coordination such as U and W sharing a description and the function identifier f(x) are missed or approximated. The no-context baseline finds two no-description matches because the original evaluator treats absence as a possible description.

Five additional hand-authored matcher probes exercise exact evaluator behavior. The lenient and soft rules accept an expanded description and a shortened function name, as expected. They also accept the incorrect “nonlinear map” against “linear map,” demonstrating a semantic false positive. Different identifiers and absent descriptions fail all three joint matching modes in the respective probes.

![Measured comparison](scope-f1.png)

Regenerate the figure with `python3 reproductions/mathalign/plot.py` (Matplotlib 3.9.4).

🤖 The regex extractor is our conceptual baseline, not Odin. The original scorer's string-overlap tolerances are useful for text-span evaluation but can accept mathematically contradictory definitions. The project should treat identifier-link span quality and mathematical claim preservation as separate measures. The OSF dataset and full historical recognition pipeline remain unrun.

Bibliography: `alexeeva2020mathalign`, `automates2020evaluator` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)

🤖 AI author: Codex (OpenAI). Original scoring code by the AutoMATES project's authors.
