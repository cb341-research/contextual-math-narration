# M02 experiment register

This register records proposed and exploratory experiments for the mathematical document-to-text research question. Record the detailed design using the [project experiment template](../../../docs/experiments/template.md) before executing each experiment. Preserve any subsequent changes to the design in the record.

The [M02 interpretation catalogue](../examples/catalogue.md) supplies 43 development example families and 152 contrasting bilingual transcript candidates, including eight programming analogies. The [earlier task-oriented research article](../examples/breadth.pdf) develops 56 purposeful reading examples and prompts across nine cases. These designed comparisons are preliminary artifacts. Provider runs and human assessments are still proposed.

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

## M02-E05 — Context in linear algebra

**Status: authored exploratory comparison complete; independent evaluation pending.**

Compare four targets in a sustained least-squares and change-of-basis exposition under three preceding-context conditions, plus a matched oblique projection with the identical idempotence target. Two complete source-aligned narration scripts examine formula-led and conceptual-guided reading. The exact numerical claims are verified. The qualitative author review records 7, 11 and 16 of 16 selected claim units preserved under target-only, local and full context, respectively. This is development evidence from designed candidates; independent provider sampling and learner assessment remain unrun.

[Experiment record, sources and outputs](M02-E05-linear-algebra/README.md) · [Research article (PDF)](../examples/examples.pdf)

## M02-E06 — Reader-aware contextual transcription pipeline

**Status: local fixture prototype executed; general automatic grounding and learner evaluation pending.**

A beginner-level PDF with two formulas supports a three-profile comparison. Poppler locates the displayed formulas and extracts their ordered earlier evidence, PDFKit adds boxed annotations, and the authored context packets distinguish assumptions, relevant discourse, writer intention and reader preferences. Both an inline review document and a clean nonvisual text export are generated. The visual PDF flowchart embeds real source and result screenshots.

[Experiment record](M02-E06-reader-aware-pipeline/README.md) · [Pipeline flowchart (PDF)](M02-E06-reader-aware-pipeline/pipeline.pdf) · [Formula-to-transcript diff (PDF)](M02-E06-reader-aware-pipeline/diff.pdf) · [Inline sample (PDF)](M02-E06-reader-aware-pipeline/inline.pdf) · [Clean transcript (PDF)](M02-E06-reader-aware-pipeline/clean.pdf)

## M02-E07 — Contextual annotation of figures, graphs and tables

**Status: proposed.**

Extend the contextual formula packet to visual objects and table regions. Match structured data versus rendered images, source-local versus earlier contextual evidence, different reader tasks, and inline versus object-attached descriptions. Preserve units, axes, labels, cells, dependencies and provenance. Evaluate claim fidelity before task usefulness. Formula automation remains the prior research priority.

[Proposed design](M02-E07-visual-object-transcription/README.md) · [Literature review](../../../literature/visual-annotation.md) · [Exact subagent prompt](../meta/visual-literature-prompt.md)

## M02-E08 — MathCAT structural speech and algebraic structure sense

**Status: 16 local engine calls completed.** Eight prepared MathML fixtures compare SimpleSpeak and ClearSpeak, including the quadratic formula from the MathCAT demo and the four equations in [Maffia et al. (2025), Figure 1](https://doi.org/10.1007/s10649-025-10394-0). Matched intent probes contrast default speech with explicit source-grounded meanings. Authored text readings and optional algebra hints illustrate task-conditioned alternatives. The [local adapter](../../../core/mathcat.py) provides a reusable deterministic MathML-to-speech-text stage.

[Experiment record](M02-E08-mathcat-structure/README.md) · [Academic PDF](M02-E08-mathcat-structure/comparison.pdf) · [Formula comparison](M02-E08-mathcat-structure/index.html) · [Exact MathML and engine outputs](M02-E08-mathcat-structure/results.json)

## M02-E09 — Isolated structured equation request

**Status: executed a synthetic one-target pilot with authenticated OpenAI Codex.** An original invertible linear system declares its field, matrix shape, vector types and hypotheses. The tool selects equation (2), extracts earlier regions and surrounding prose, and persists a PDF annotation. A schema-constrained model extracts seven assumptions, four statements and two possible writer intentions. Three realization conditions test XML/low, JSON/low and XML/high using the same grounding. Call latency, token usage, exact prompts and outputs are retained.

[Five-stage pipeline (PDF)](M02-E09-isolated-block/pipeline.pdf) · [Exact XML request](M02-E09-isolated-block/request.xml) · [Experiment record](M02-E09-isolated-block/README.md)

## M02-E10 — Classification and hybrid routing

**Status: executed a 19-case synthetic development pilot.** Compare a structural parser, transparent context rules, a mono-model classification call and a hybrid tool-assisted classification call. Classify source reference, presentation structure, mathematical subject and meaning, and the discourse role. On six added challenge fixtures the context rules match three meanings and one role, while both model conditions match all six meanings and roles. A retrospective routing policy escalates seven cases and retains the hybrid's reference scores. No routed execution or independent evaluation was measured.

[Academic report](M02-E10-object-classification/classification.pdf) · [Experiment record](M02-E10-object-classification/README.md) · [Exact model evidence and scores](M02-E10-object-classification/results.json)

## M02-E11 — Whole-document monolithic baseline

**Status: executed.** The complete original one-page E06 and E09 PDFs were rendered as full-page images and sent separately to authenticated Codex, with one general prompt for a plain-text continuous mathematical reading per document. Both outputs preserve surrounding prose and source-equation cues. Observed CLI wall times were 9.942 and 7.943 seconds, respectively. Native PDF-file input, independent claim evaluation and controlled comparisons on longer documents remain untested.

[Academic report with full model outputs](M02-E11-whole-document-baseline/baseline.pdf) · [Beginner text](M02-E11-whole-document-baseline/average.txt) · [Linear-algebra text](M02-E11-whole-document-baseline/linear-system.txt) · [Exact prompt, outputs and timings](M02-E11-whole-document-baseline/results.json)

## Record the results

Each executed experiment gets its own reader-facing record, linked exact inputs and outputs, claim rubric, actual commands or prompts, analysis, limitations and reviewer decision. Store reusable implementations and corpora in the top-level project directories and explicitly link to their versions.

[M02 protocol](../protocol.md) · [M02 overview](../README.md) · [Milestone index](../../README.md)

🤖 AI author: Codex (OpenAI). Research direction: Dani Bengl.
