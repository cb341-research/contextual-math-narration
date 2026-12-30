# M02 experiment register

One row per experiment. Results, limits and reproduction steps live only in the linked record. Use the [experiment template](../../../docs/experiments/template.md) for new designs, and record later changes to the design.

| ID | Question | Status | Main observation |
| --- | --- | --- | --- |
| [E01](#m02-e01--structural-linearization) | Which structure needs verbal markers? | Proposed | |
| [E02](#m02-e02--contextual-grounding) | Can a method pick the meaning licensed by earlier text? | Proposed | |
| [E03](#m02-e03--equivalent-presentations) | Do equivalent presentations give equivalent transcripts? | Proposed | |
| [E04](#m02-e04--task-conditioned-usefulness) | Does a reading objective yield a useful, faithful transcript? | Proposed | |
| [E05](M02-E05-linear-algebra/README.md) | How does the context window change a reading? | Authored comparison | 7, 11 and 16 of 16 claim units kept with target, local and full context, by author audit. |
| [E06](M02-E06-reader-aware-pipeline/README.md) | Can a located formula, evidence and reader profile drive distinct outputs? | Local prototype, authored texts | Extraction and assembly work on one fixture. The semantic model stages have not run. |
| [E07](M02-E07-visual-object-transcription/README.md) | Does the interface extend to figures, graphs and tables? | Proposed | |
| [E08](M02-E08-mathcat-structure/README.md) | What does MathCAT provide? | Executed, 16 engine calls | Structure is spoken; bar notation defaults to determinant without intent. |
| [E09](M02-E09-isolated-block/README.md) | Can one equation be sent as a structured request? | Executed, one target | Schema-valid candidates; single timings only. |
| [E10](M02-E10-object-classification/README.md) | Which object categories need a model? | Executed, 19 synthetic cases | Mono and hybrid tie on meaning and role; routing was only replayed. |
| [E11](M02-E11-whole-document-baseline/README.md) | How good is one prompt for the whole document? | Executed, two pages | Coherent transcripts that keep every numbered equation. |
| [E12](M02-E12-prompt-batching/README.md) | Does structured input, retrieval or batched processing improve a complete substituted reading? | Executed, one six-formula source with masked model review | All LLM conditions tied on this fixture; a scope index retained required evidence and shared XML reduced repeated input. |
| [E13](M02-E13-assumption-classifier/README.md) | Can a small locally trained classifier identify statement roles? | Executed synthetic train/test split | The transparent rules outperform the initial learned classifier; both miss assumptions. |
| [E14](#m02-e14--longer-scope-comparison) | Does isolation help on multi-page scopes and future-only conventions? | Proposed | |
| [E15](M02-E15-real-context-data/README.md) | Can a local learned model link annotated variable and type candidates in real mathematical text? | Executed, published test data | Pair classifier improves on the nearest-type baseline; scope and PDF extraction remain open. |
| [E16](M02-E16-reader-profiles/README.md) | Can matched reader profiles change guidance and detail while preserving claims? | Executed, five model calls | Requested visual guidance stays separate; the lexical verifier rejects two valid readings. |
| [E17](../../../QUESTIONS.md#m02-e17--standalone-note-versus-inline-reading-proposed) | Does the presentation objective change which contextual information must be stated explicitly? | Proposed | |

# Proposed designs

## M02-E01 — Structural linearization

**Status: proposed.**

**Question.** Which spatial or symbolic structures need explicit verbal markers when transformed into linear natural language?

Compare original structured inputs and flattened versions of nested fractions, matrices, a small graph or diagram, and a proof tree. Use a known structural representation and the M01 literal/structural methods as baselines. Write references for the relevant grouping, graph connectivity and proof dependency claims. Evaluate whether a transcript preserves or explicitly defers on each required claim.

Motivation: [PDF extraction](../../../reproductions/pdf-extraction/README.md), [SRE](../../../reproductions/speech-rule-engine/README.md) and [proof states](../../../reproductions/proof-informalization/README.md).

## M02-E02 — Contextual grounding

**Status: proposed.**

**Question.** Can a method choose an interpretation grounded in the correct preceding definition and current mathematical scope?

Match cases with identical visible notation and different definitions. Include unrelated variables, local rebinding, conflicting definitions, negated assumptions and missing meaning. Compare the M01 rules, a scoped definition index, and an oracle meaning annotation passed to a structural renderer. Record the specific provenance span, grounding decision, transcript and incorrect additions. Treat correct uncertainty as a separate outcome.

Motivation: [M01 adversarial audit](../../../reports/milestone-1/review.json), [MathAlign](../../../reproductions/mathalign/README.md) and [MathML intent](../../../reproductions/mathml-intent/README.md).

## M02-E03 — Equivalent presentations

**Status: proposed.**

**Question.** Can multiple presentations of the same mathematical content be linearized into transcripts with equivalent required claims and dependencies?

Use two equivalent formula presentations and the author's proof examples, plus an independently authored small second argument. Compare candidate transcripts at equal intended reading level. Review the conclusion, necessary hypotheses, intermediate steps and scope. Identify differences in linear organization that preserve meaning and differences that lose information. Keep related presentations grouped during evaluation.

An additional matched condition fixes one diagram or proof tree and varies the requested reading goal. Compare structural reconstruction, explanation of the relationship, and description of the visual pattern. This addresses the motivation that more than one transcript can be faithful to a single representation, while author intention can remain uncertain.

Motivation: [proof source and corpus](../../../corpus/README.md), [Lean trace](../../../reproductions/proof-informalization/README.md) and [M01 claim review](../../../benchmarks/claim-review.md).

## M02-E04 — Task-conditioned usefulness

**Status: proposed.**

**Question.** Can an explicit reading objective induce a faithful transcript that supports the associated mathematical task?

Fix the mathematical passage and permitted preceding context. Vary the reading objective (reconstruction, semantic interpretation, guided visual navigation, computation, proof justification, or transfer) while holding the underlying source fixed. Record whether the reading assumes visual access and whether it introduces a labelled example or learner prompt. Predefine the corresponding task, necessary claims, expected answer and forbidden additions; compare a source-equivalent reading with goal-conditioned candidate outputs. Assess mathematical fidelity and task fit separately. A later learner study can investigate whether those readings improve comprehension under controlled presentation conditions.

Development examples and literature: [earlier task-oriented article](../examples/breadth.pdf), [pedagogical sources](../../../literature/pedagogy.md). The 56 article examples and prompts are authored illustrations. No M02-E04 comparison or learner study has been executed.

[M02 protocol](../protocol.md) · [M02 overview](../README.md) · [Milestone index](../../README.md)

🤖 AI author: Codex (OpenAI), condensed by Claude (Anthropic). Research direction: Dani Bengl.

## M02-E14 — Longer scope comparison

**Status: proposed.** Use a held-out multi-page synthetic source with local proof hypotheses, rebinding, and conventions introduced only after ambiguous formula occurrences. Compare a whole-document prompt with preceding-only isolated and batched inputs, keeping predeclared claim checks and deferral requirements fixed. Test end-to-end substitution and record latency.
