# E02 — Literal and structural mathematical reading

| Field | Value |
| --- | --- |
| Status | Executed, exploratory baseline comparison |
| Stage | Verbalization |
| Date | Retrospective record of the 2026-12-27 experiments |
| Implementation | [Literal core](../../core/README.md), [SRE reproduction](../../reproductions/speech-rule-engine/README.md) |
| Evidence | [Common benchmark](../../benchmarks/results.json), [SRE raw results](../../benchmarks/sre-results.json), [claim review](../../benchmarks/claim-review.md) |
| Review | Selected AI-reviewed claims; independent review pending |

## 1. Research question

Which mathematical distinctions survive in formula-level reading, and where do literal glyph reading and structural speech offer different benefits or create ambiguity?

The exploratory expectation was that reading rules can express grouping, while overloaded notation may require earlier definitions to recover intended meaning. No preregistered claim-accuracy threshold exists.

## 2. Experimental design

| Element | Specification |
| --- | --- |
| Unit | A source case, language and method |
| Input | 22 bilingual cases, 12 with standalone LaTeX |
| Independent variable | Literal token reading, SRE MathSpeak or SRE ClearSpeak |
| Measured outcomes | Completed/unsupported/error counts, transcript, selected lexical probes and manually examined claim elements |
| Controls | Identical source for matched cases and no preceding context for these provider conditions |
| Setup | MathJax 3.2.2 → MathML → SRE 4.1.6, default settings in English and German |

The structural harness is limited to standalone LaTeX. Other formats are reported as unsupported, not inaccurate predictions.

## 3. Execution

The [common runner](../../benchmarks/run.py) produced the literal and structural conditions. The [SRE runner and lockfile](../../reproductions/speech-rule-engine/) preserve exact versions. Raw SRE records include MathML and separate setup, extraction and generation timings.

## 4. Observations

| Method | Attempts | Completed | Unsupported |
| --- | ---: | ---: | ---: |
| Literal | 44 | 44 | 0 |
| MathSpeak | 44 | 24 | 20 |
| ClearSpeak | 44 | 24 | 20 |

The same vertical-bar expression receives an absolute-value interpretation from default SRE, while literal reading preserves glyph names. Selected outputs for c01 confuse the image operator with imaginary part. German ClearSpeak drops B and C membership terms in the inner expression of c17. MathSpeak's nested-frac boundary markers preserve more visible structure in c10.

## 5. Interpretation and threats to validity

**Supported conclusion:** on the inspected cases, formula-level structural output includes useful grouping cues but can alter the intended mathematical meaning.

**Unresolved:** overall comparative correctness, listener comprehension, and performance on supported language/style customizations.

Coverage differs between literal reading and SRE. Comparing raw output counts or word-count means as accuracy would be inappropriate. SRE was used with default rules; context-aware selection of alternative rules was not tested here. The claim review is qualitative, AI-authored and selective.

## 6. Research decision

**Suggested next experiment:** use matched LaTeX cases, a preregistered claim rubric and blinded human assessment; test SRE preference selection with and without context.

**Research lead decision:** pending.

🤖 Retrospective record by Codex (OpenAI).
