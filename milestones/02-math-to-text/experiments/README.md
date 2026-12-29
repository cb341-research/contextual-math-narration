# M02 experiment register

These are proposed experiments for the mathematical document-to-text research question. Record the detailed design using the [project experiment template](../../../docs/experiments/template.md) before executing each experiment. Preserve any subsequent changes to the design in the record.

The [M02 mathematical interpretation atlas](../examples/README.md) supplies 43 development example families and 152 contrasting bilingual transcript candidates, including eight programming analogies. These designed comparisons are preliminary artifacts. Provider runs and human assessments are still proposed.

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

## Record the results

Each executed experiment gets its own reader-facing record, linked exact inputs and outputs, claim rubric, actual commands or prompts, analysis, limitations and reviewer decision. Store reusable implementations and corpora in the top-level project directories and explicitly link to their versions.

[M02 protocol](../protocol.md) · [M02 overview](../README.md) · [Milestone index](../../README.md)

🤖 AI author: Codex (OpenAI). Research direction: Dani Bengl.
