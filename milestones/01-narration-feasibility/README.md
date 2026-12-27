# M01 — Narration feasibility

**Status: completed exploratory milestone.**

M01 investigated the original contextual math-to-speech question through deterministic, structural and local-model baselines, actual component reproductions, audio samples and a literature review.

## What was established

| Evidence | Result |
| --- | --- |
| Common bilingual benchmark | 22 cases, 176 authored candidate readings and 272 recorded attempts. |
| Contextual lexical probes | 10/13 without context, 12/13 with neighboring context and 13/13 with earlier definitions, in both languages. |
| Coverage | 88/132 contextual outputs used fallbacks. All 60 contextual attempts on the related proof examples used fallbacks. |
| Targeted adverse cases | Four of five audit examples introduced unsupported interpretations. One explicitly deferred and missed a local rebinding. |
| Upstream components | 34 intent/preference outputs, 13 actual MathReader translations, 19 actual Lean states and 12 successful scope probes. |
| PDF extraction | Explicit nested-fraction boundaries were lost under all three tested extraction modes. |
| Local speech | 20 prepared listening clips and two bilingual demonstration recordings. Human study participants: zero. |
| Local LLM | Zero accepted transcripts in 16 initial and recovery attempts. The interface failure leaves model capability open. |

The measurements provide evidence of feasibility and specific failures on controlled development examples. Generalized semantic quality and human listening comprehension remain unevaluated.

## Artifacts

| Artifact | Location |
| --- | --- |
| Initial experiment register | [E01–E07](../../docs/experiments/README.md) |
| Common-input benchmark | [Results and raw attempts](../../benchmarks/README.md) |
| Component studies | [Reproduction index](../../reproductions/README.md) |
| Corpus | [22 bilingual development cases](../../corpus/README.md) |
| Milestone review | [PDF, TXT, JSON, presentation and MP4](../../reports/milestone-1/README.md) |
| Literature and annotations | [Zotero and bibliography](../../literature/README.md) |
| Reviewer assignments and findings | [Milestone review provenance](../../metadata/milestone-review-task.md) |

The review's evidence snapshot is `fc01ba8bbeada4e7bcde42e9c90d2543fcd32310`. Subsequent commits created and refined the milestone artifacts.

## Decision following M01

The most useful evidence for the revised research question concerns the structure and meaning of the transcript. The ambiguity cases, PDF extraction losses, explicit author intent, actual proof states and adversarial failures motivate a focused mathematical document-to-text investigation. Local audio remains a useful downstream demonstration. A practical Zotero reader is a later engineering milestone.

[Continue to M02](../02-math-to-text/README.md) · [Milestone index](../README.md)

🤖 AI author: Codex (OpenAI). Original research brief and mathematical proof: Dani Bengl.
