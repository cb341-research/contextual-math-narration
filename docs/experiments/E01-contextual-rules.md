# E01 — Preceding context and mathematical notation

| Field | Value |
| --- | --- |
| Status | Executed, exploratory development experiment |
| Stage | Verbalization |
| Date | Retrospective record of the 2026-12-27 experiments |
| Implementation | [Contextual rule provider](../../core/verbalizer.py) |
| Evidence | [Common benchmark](../../benchmarks/results.json), [claim review](../../benchmarks/claim-review.md) |
| Review | AI review recorded; independent human review pending |

## 1. Research question and hypothesis

Can preceding prose and earlier definitions help a deterministic verbalizer resolve mathematical notation, especially when the expression is unchanged?

The exploratory expectation was that access to relevant definitions would improve interpretation of otherwise ambiguous expression strings. Incorrect or irrelevant context could instead cause a wrong interpretation. The retained protocol did not predefine a numerical semantic-accuracy threshold.

## 2. Experimental design

| Element | Specification |
| --- | --- |
| Unit | A corpus case in one language and context scope |
| Inputs | 22 cases in English and German; four use the same barred expression |
| Independent variable | Available preceding context: none, neighboring prose, prior plus neighboring prose |
| Dependent measures | Emitted transcript, matched lexical probes, recorded rule decision, word count and invocation time |
| Comparator | Same deterministic provider at the other context scopes; literal and SRE comparators in [E02](E02-structural-reading.md) |
| Controls | Same case, language and source syntax; same deterministic implementation and matching rules |
| Excluded | Later document content, evaluator-only claims, definitions and reference candidates |

The rules were developed against these same cases. This is a demonstration of behavior on development inputs.

## 3. Execution and provenance

The [runner](../../benchmarks/run.py) evaluates the three scopes, both languages and all cases, producing 132 contextual attempts. The [benchmark](../../benchmarks/results.json) records the corpus hash, environment, timestamp, decision text and raw outputs. See the [benchmark task log](../../metadata/benchmark-task.md) for commands and configuration.

## 4. Observations

All 132 contextual attempts emitted a transcript. The recorded lexical probes were:

| Preceding context | English | German |
| --- | ---: | ---: |
| None | 10/13 | 10/13 |
| Neighboring | 12/13 | 12/13 |
| Prior + neighboring | 13/13 | 13/13 |

![Targeted lexical probe counts from the common benchmark](../../benchmarks/context-probes.svg)

Cases c04–c07 deliberately share the same barred expression. Prior context resolves cardinality in c04, neighboring context supports determinant and absolute value in c05/c06, and c07 remains explicitly ambiguous.

## 5. Interpretation and threats to validity

**Supported conclusion:** changing the supplied context changes the output of the authored rule provider in the intended direction on these development examples.

**Unresolved:** performance on new notation, misleading or conflicting definitions, scope changes and actual human comprehension.

Lexical probes are narrow checks. They can match a word while missing a mathematical condition or an entire proposition. The rules were written with access to the corpus, and several cases were designed to exercise those rules. Consequently the reported counts provide evidence of feasibility under controlled conditions. A separate evaluation is required for semantic generalization.

## 6. Research decision

**Suggested next experiment:** freeze this rule implementation, then have a separate investigator construct unseen ambiguity cases, including conflicting and irrelevant surrounding prose. Specify a claim-level rubric before running and evaluate without exposing reference answers to the verbalizer.

**Research lead decision:** pending.

🤖 Retrospective record by Codex (OpenAI).
