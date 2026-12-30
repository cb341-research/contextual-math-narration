# M02 experimental protocol

**Status: proposed protocol for independent model comparisons.** M02-E05 records an exploratory authored comparison and M02-E06 records a reader-aware pipeline prototype. Research direction: Dani Bengl. 🤖 AI author: Codex (OpenAI).

## 1. The transformation

The experimental unit is a mathematical passage with permitted earlier discourse and an authored or extracted representation of its formula, table, graph, diagram or proof structure. The target is a linear natural-language transcript. It may contain a literal reading, a structurally explicit account, a contextual semantic description, or a guided explanation. Each reading should preserve the information required for its declared purpose.

The proposed pipeline is representation acquisition, structure interpretation, grounding in earlier discourse, and transcript realization. For known structured sources, acquisition can supply a faithful representation directly. PDF extraction is a separate acquisition condition when it is tested, because the text representation may omit important structure.

## 2. Inputs and outputs

| Input to method | Purpose |
| --- | --- |
| Source passage and representation | Own-language prose, original mathematical symbols, MathML/LaTeX/Typst, formal proof state, or an explicitly described graphic. |
| Source span and ordered preceding context | Locate the mathematical object and candidate definitions. |
| Requested language and reading level | English or Swiss High German. Literal, structural, semantic or contextual. |
| Requested reading goal and evidence of communicative purpose | Reconstruct the representation, understand the mathematical claim, or explain a relationship or pattern. Distinguish a task supplied by the evaluator from an explicit author-stated intention. |
| Available structure and extraction warnings | Identify whether interpretation starts from reliable structure or an incomplete representation. |

Reference readings, expected claims, known failure modes and forbidden additions are withheld from the method for independent evaluation. A separately labeled oracle condition may supply verified structure or intended meaning to test the renderer in isolation.

The proposed result contract separates transcript emission, interpretation decision and reviewer assessment. Its [JSON Schema](transcript-result.schema.json) specifies the required fields, controlled status and reading-goal values, evidence-span structure, and typed mathematical representations shared with the [example atlas schema](examples/examples.schema.json). It imposes conditional requirements for emitted, failed, resolved, unresolved and fallback results.

Read the [schema-validated illustrative result](transcript-result.example.json) for the interpretation of $\lvert A\rvert=3$ from an explicit cardinality convention. The source is a typed LaTeX formula, the meaning has a symbolic counterpart, and evidence spans carry document IDs and ordered locations. The example is a proposed contract instance rather than a measured run. `make check` validates both schema and instance and checks the preceding-evidence order.

Proposed emission statuses are `ok`, `unsupported` and `error`. Record the interpretation independently as `resolved`, `structural`, `literal`, `unresolved` or `fallback`, with the provider and explicit reason. A fallback can still produce a useful faithful reading. The evaluator determines semantic preservation from the actual output and evidence.

Record the reader profile separately from source evidence. Visual access (visual, nonvisual or unknown), mathematical familiarity, intended activity, preference for detail and symbol verbalization policy may change the realization while preserving the mathematical claim. Page-relative guidance requires suitable visual access; a nonvisual or unknown-access reading should be self-contained. Mathematical spatial relations can still be stated explicitly. Reader preferences originate from user choice or an explicitly labelled experiment condition. Author intent may remain unknown.

For each located formula, retain the ordered extracted prefix and the smaller set of source-linked assumptions and context selected for its narration. The review version can display the evidence, profile, boxed formula and alternative transcripts in sequence. The clean reading version replaces each formula with exactly the selected transcript in source order, with all symbols verbalized and the review metadata excluded. Inspect adjacent preceding and following prose for grammatical fit, referent continuity and duplicate definitions. The following prose is editorial context alone. It is excluded from the evidence used to establish the current formula's mathematical meaning. The M02-E06 [fixture and schema](experiments/M02-E06-reader-aware-pipeline/README.md) implement this distinction.

Record communicative focus separately. Model-inferred author intention is a hypothesis with quoted cues, even when the author states a goal. Record grounded assumptions as typed claims with exact source spans, scope and normalized expressions. In the operational pipeline, use deterministic validation and a separate automated semantic verifier with bounded repair or explicit withholding. Human studies evaluate research outcomes rather than serving as runtime gates. Its evidence can be `explicit-author`, `task-supplied`, `inferred` or `unknown`. A supported mathematical meaning does not by itself establish the purpose for which its author presented it. Permit multiple candidates when the source admits more than one faithful explanation.

## 3. Comparison design

| Comparison | Control | Outcome to inspect |
| --- | --- | --- |
| Literal vs structural | Same source expression and requested language. | Which grouping, operation and binding information can be reconstructed from the text? |
| Formula-only vs preceding context | Same visible formula; vary context conditions. | Evidence link accuracy, meaning selection and correct uncertainty. |
| Structured source vs flattened extraction | Known common source and intended claim; vary representation availability. | Structure loss, faithful recovery or explicit deferral. |
| Equivalent mathematical presentations | Same target claim or argument, different representation. | Preservation of required claims and logical dependencies. |
| Same representation, different reading goals | Fixed graph, diagram or proof tree; specify structural reconstruction, explanation of a relationship, or pattern-focused description. | What each transcript preserves, abstracts or omits, and its suitability for the stated goal. |
| Oracle meaning vs inferred meaning | Same renderer and source, vary provided semantic ground truth. | Distinguish grounding errors from verbalization errors. |

Start with selected M01 development cases and a small newly authored development fixture for each representation. Record every case group and its rationale. Keep M03 held-out cases separate from rule development. Report English and German outcomes separately.

## 4. Fidelity rubric

Score explicitly defined claim units, such as a quantifier domain, an operation, a hypothesis, an identity, a scope relationship or a graph edge. For each unit use `P` (preserved), `O` (omitted), `D` (distorted), `U` (unresolved and signaled), or `?` (reviewer cannot confidently judge). Record invented mathematical assertions independently. When context is genuinely insufficient, a faithful explicit deferral counts toward correct uncertainty rather than resolved coverage.

Report counts and denominators per condition. Distinguish emitted transcripts, resolved interpretations, correct deferrals, structure-loss warnings, unsupported inputs and errors. Assess reviewer disagreements and the preservation of the same meaning across languages. Lexical overlap and length are supplementary descriptive measures.

### Reconstruction task

Provide the generated transcript to a reviewer who can answer a prewritten mathematical question or reconstruct essential structure. For a fraction, identify the numerator and denominator. For a graph, identify the relevant relation or edge. For a proof, identify the available hypotheses and inferential step. The evaluator judges mathematical understanding of the text directly. Independent human assessment and larger held-out testing are the research objective of M03.

### Communicative focus and human transcription

For a purpose-focused task, ask independent reviewers to describe the same source and explain which feature or pattern they chose to convey. Keep their accounts separate. When possible, obtain the author's own description of their intended takeaway before showing the alternative transcripts. Compare preservation of mathematical claims, fit to the specified reading goal, and agreement about communicative focus. Several different transcripts can satisfy the same goal. Author-intent agreement can be assessed only when the author supplies evidence of that intent. Otherwise, record interpretive disagreement and uncertainty among reviewers. The [interpretation catalogue](examples/catalogue.md#compare-interpretations-at-a-glance) supplies the first designed contrasts.

The [earlier task-oriented research article](examples/breadth.pdf) further distinguishes source-equivalent readings, source-linked guidance, introduced examples and learner prompts. Before comparing outputs, specify the learning objective, whether the source is visible, required information, permitted explanatory additions and a concrete assessment question. The paper includes purposeful readings for formula reconstruction, meaning, visually guided attention, proof structure, execution and transfer. Its pedagogical hypotheses have no measured learner outcomes yet.

## 5. Evidence and provenance

For each execution retain:

- The versioned source passage and permissible preceding context, representation type and cited source locator.
- Exact provider code/version, configuration, actual request and output, language and elapsed time where measured.
- A plain-text transcript and structured result JSON, including explicit failure or fallback information.
- An independently reviewable reference claim list and observed assessment, with AI or human authorship declared.
- Meaningful side-by-side visualizations of source and transcript and a Typst review of known and unresolved questions.

M02-E05 records authored contextual responses, an author-rated claim audit and exact arithmetic checks. M02-E06 records formula selection and prior-region extraction with authored context packets and reader-conditioned transcripts. Independent provider and learner measurements remain pending. Use the [M02 experiment register](experiments/README.md) to record each execution and resulting decision. The [M01 review](../../reports/milestone-1/README.md) remains the evidence base for these hypotheses.

[Back to M02](README.md) · [Milestone index](../README.md)
