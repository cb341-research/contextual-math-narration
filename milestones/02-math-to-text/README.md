# M02 — Mathematical document-to-text

**Status: active research formulation and exploratory comparison.** [Interim results and linear question chain](interim-results.md) · [Academic PDF](interim-results.pdf) · [Research metadata and prompts](meta/README.md). M02-E05 contains authored contextual comparisons, and M02-E06 implements a bounded local PDF pipeline. M02-E08 executes a local MathCAT structural speech baseline. M02-E09 executes a structured OpenAI model pilot on one synthetic linear-algebra target. M02-E10 compares structural, context-rule, mono-model and hybrid object classification. M02-E11 executes a whole-document monolithic transcription baseline on both original synthetic source PDFs. Independent validation and learner studies are proposed.

## Research question

> How can a visually and symbolically structured mathematical discourse be transformed into linear natural language while preserving its mathematical meaning?

Dani Bengl reframed mathematical formulas as miniature presentations. They communicate through compact symbolic structure, spatial arrangement, scope, and context. A mathematical document combines prose with such representations. A linear transcript makes their communicative content accessible to a reader or listener through ordinary natural language.

The target is **mathematically faithful, linear natural-language text**. It can describe an expression literally, render its structure, express its contextual meaning, or guide the reader through the reasoning. The appropriate degree of detail depends on the task and audience.

## Motivation — one representation, multiple interpretations

A mathematical representation can carry information in three distinct ways. Identical notation can designate different mathematical objects, spatial arrangements can convey structure or reasoning, and the same mathematical content can serve different purposes in an exposition.

| Representation | Plausible interpretations or readings | Research problem |
| --- | --- | --- |
| $f^{-1}(y)$ | A unique input $x$ with $f(x)=y$, the reciprocal $\frac{1}{f(y)}$, or the preimage $\{x\in X:f(x)=y\}$ under different conventions. | Ground the mathematical meaning in the appropriate definition and object type. |
| $\frac{1+\frac{x}{y}}{z}$ | Describe the numerator $1+\frac{x}{y}$ and denominator $z$, or explain the calculation in order. | Linearize grouping while preserving precedence and hypotheses. |
| [Directed graph](examples/figures/diamond.svg), $A\to B\to D$, $A\to C\to D$ | Two alternative routes, or two mandatory prerequisites under different edge semantics. | Distinguish observable topology from the meaning assigned to its edges. |
| [Change-of-basis diagram](examples/sources/change-of-basis-user.png), $M'=P^{-1}MP$ | Reconstruct arrows, explain the computation, or describe the equivalence of the paths. | Identify the relationships that matter for a requested explanation. |
| [Set-distributivity proof tree](examples/sources/proof-tree-user.png), $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$ | List inferences, explain the parallel branch pattern, or state the proof strategy. | Preserve dependencies while studying which visual patterns can be communicated efficiently in linear text. |

The [full comparison tables](examples/catalogue.md#compare-interpretations-at-a-glance) and [earlier task-oriented article](examples/breadth.pdf) make these differences explicit. They supply concrete research examples rather than a single canonical reading for each representation.

The author's communicative intention is a separate question from the mathematical meaning supported by the source. A previous definition may determine what `f⁻¹` means. The purpose of a proof tree or diagram may remain open even when its mathematical content is completely interpretable. An author statement, explicit annotation, surrounding discourse or a user-selected reading goal provides evidence for the intended focus. If that evidence is unavailable, several transcripts may be equally faithful at different levels of detail.

This motivates studying both **grounding** (which meaning is licensed by the source) and **task-conditioned transcription** (which supported information to express for a specified purpose). Human transcribers may contribute by identifying relevant patterns and selecting an appropriate abstraction. Comparing independently authored accounts, and the author's stated purpose when available, can reveal the limits of inference about intention.

### Analogy with programming

Dani Bengl suggested that algorithms provide a parallel example. The same code can be read as literal statements, an execution procedure, an input-output contract, or an invariant that explains correctness. An overloaded `+` requires operand-type context, Python indentation carries scope, and a brief summary of an in-place operation can omit mutation of the caller's state. These parallel contextual notation, spatial structure and information selection in mathematical narration.

The [eight programming cases in the catalogue](examples/catalogue.md#analogy-with-algorithmic-programming) use these differences to sharpen the reading-goal and fidelity distinctions of M02. Selected input-output observations provide a way to test behavioural descriptions. The existing research on [code summarization and task comprehension](../../literature/README.md#adjacent-research) supplies an adjacent evaluation perspective.

### Reading objectives and pedagogy

The [earlier research article on transcription as a tool for reading mathematics](examples/breadth.pdf) develops 56 proposed readings and prompts across nine worked cases. A reader can use a transcript to orient, decode, reconstruct, navigate, understand, execute, justify, illustrate, organize, transfer or retrieve mathematical information. The [pedagogical literature map](../../literature/pedagogy.md) grounds this in representation research, proof comprehension, self-explanation, multimedia instruction, and practical study guides. M02 can compare transcript outputs for declared objectives and separately assess semantic fidelity. The benefit to learners is a further empirical question requiring task-specific comprehension measures.

### Reader context and clean reading output

A reference to the right side of a displayed formula can help a visually following reader. A nonvisual reading should communicate the relationship directly and may use spatial terms when the mathematical relationship itself requires them. Visual access, mathematical background, the learner's goal, and desired detail are separate reader-supplied variables. Unknown access defaults to a self-contained spoken reading. A beginner may need definitions and step-by-step reasoning, while a mathematically familiar reader may prefer concise structure or a proof warrant.

[M02-E06](experiments/M02-E06-reader-aware-pipeline/README.md) implements a bounded prototype: PDF formula selection and prior-region extraction, a review packet containing assumptions, other context, writer-intention status, reader preferences, the reference formula, and alternative transcripts, followed by a clean text-only export. The pipeline diagram uses the actual PDF crops.

[Pipeline flowchart and reasoning allocation](experiments/M02-E06-reader-aware-pipeline/pipeline.pdf) · [Formula-to-transcript diff](experiments/M02-E06-reader-aware-pipeline/diff.pdf) · [Inline review PDF](experiments/M02-E06-reader-aware-pipeline/inline.pdf) · [Clean transcript](experiments/M02-E06-reader-aware-pipeline/clean.pdf)

## What counts as mathematical document content?

| Representation | What a transcript must convey |
| --- | --- |
| Symbolic formula | Operations, precedence, grouping, bound variables and hypotheses. |
| Context-dependent notation | The meaning established for the particular symbol and occurrence, with explicit uncertainty where needed. |
| Formal proof, tree or diagram | Inference relationships, active assumptions, goals, branch boundaries and logical dependencies. |
| Table, plot or mathematical graph | The relevant values, axes, labels, relations, proportions or connectivity supported by the source. |
| Surrounding prose | Definitions, conditions and explanatory context required for the current mathematical claim. |

For example, a finite-set definition followed by `|A| = 3` supports the transcript “The set A has three elements.” A square-matrix definition can support “The determinant of A equals three.” An ambiguous case can retain the bars and explicitly report that their intended meaning is unresolved.

## Research and application boundary

```mermaid
flowchart LR
    S["Mathematical document"] --> R["Structured representation"]
    R --> G["Context and grounding"]
    G --> T["Faithful linear transcript"]
    T --> E["Independent claim and reconstruction checks"]
    T --> A["Downstream applications"]
    A --> V["Text display"]
    A --> P["Text-to-speech and reader playback"]
    G -->|"Insufficient evidence"| T
```

M02 studies the transformation from the document's representation and earlier discourse to a faithful transcript. TTS is an existing infrastructure component. Reader-specific playback, caching, voice selection and speech generation belong to [M04](../04-reader-application/README.md).

## Initial investigations

| Experiment | Research question |
| --- | --- |
| [M02-E01 · Structural linearization](experiments/README.md#m02-e01--structural-linearization) | Which information encoded in spatial or symbolic structure must surface in a linear transcript? |
| [M02-E02 · Contextual grounding](experiments/README.md#m02-e02--contextual-grounding) | Can the transcript bind the correct meaning to an occurrence using earlier definitions, redefinitions and scope? |
| [M02-E03 · Equivalent presentations](experiments/README.md#m02-e03--equivalent-presentations) | Can different representations of a mathematical claim or argument yield equally faithful transcripts? |
| [M02-E04 · Task-conditioned usefulness](experiments/README.md#m02-e04--task-conditioned-usefulness) | Can a faithful transcript serve a specified mathematical reading objective, with an appropriate task assessment? |
| [M02-E05 · Context in linear algebra](experiments/M02-E05-linear-algebra/README.md) | How do target-only, adjacent and full preceding context affect grounding, warrants and purpose within a sustained exposition? |
| [M02-E06 · Reader-aware contextual transcription](experiments/M02-E06-reader-aware-pipeline/README.md) | Can a located formula, preceding evidence and declared reader profile support inspectable context packets and distinct review/reading outputs? |
| [M02-E07 · Visual-object transcription](experiments/M02-E07-visual-object-transcription/README.md) | Can the same source-grounded, reader-aware interface extend to plots, figures, diagrams and tables? Proposed. |
| [M02-E08 · MathCAT and algebraic structure sense](experiments/M02-E08-mathcat-structure/README.md) | How far can a native structural speech engine support reconstruction, and what requires context, task-specific cues or interpretation? Executed 16 engine calls. |
| [M02-E09 · Isolated structured equation request](experiments/M02-E09-isolated-block/README.md) | Can schema-constrained extraction and realization process a self-contained equation block, and how do XML, JSON and reasoning effort affect latency? Executed synthetic pilot. |
| [M02-E10 · Mathematical object classification](experiments/M02-E10-object-classification/README.md) | Which presentation, type, meaning, discourse-role and reference categories can be extracted with tools, and which benefit from contextual reasoning? Nineteen-case executed pilot. |
| [M02-E11 · Whole-document baseline](experiments/M02-E11-whole-document-baseline/README.md) | How well does a single whole-document visual input and general narration prompt perform on the existing synthetic sources? Executed two complete document transcriptions. |

M01's corpus and reproductions are the development evidence. The [M02 protocol](protocol.md) defines the proposed artifact contract, experimental controls and evaluation rubric. New observations and independently written fixtures will be documented per experiment.

The [transcript-result JSON Schema](transcript-result.schema.json) and [validated illustrative instance](transcript-result.example.json) formalize the typed transcript interface. The [atlas data schema](examples/examples.schema.json) supplies the shared representation types, including distinct formula, graph, plot and supplied-diagram shapes.

Start with the [current linear algebra article](examples/examples.pdf) and [M02-E05 experiment record](experiments/M02-E05-linear-algebra/README.md). The controlled authored comparison varies context across a connected treatment of least squares, projection and change of basis. The [earlier article and interpretation catalogue](examples/README.md#prior-development-material) preserve prior development evidence.

## Further steps

[M02-E07](experiments/M02-E07-visual-object-transcription/README.md) proposes extending the located-object and context-packet interface to charts, diagrams and tables, with representation-specific evidence and claims. The [visual annotation literature review](../../literature/visual-annotation.md) records supporting benchmarks, reader studies and accessibility guidance. Work on automatic formula grounding and verification remains the immediate research priority.

## Exit criteria

- Define a transcript interface with linear language, source and context provenance, decision status and explicit ambiguity or structure-loss warnings.
- Execute the focused comparisons on small documented fixtures. Retain inputs, actual text outputs, provider decisions and claim-level assessments.
- Identify which classes of information survive, which require contextual interpretation, and where the present representation or method fails.
- Distinguish mathematical ambiguity from multiple faithful explanatory focuses. Record what is established by explicit source evidence, what is inferred, and what remains uncertain about the author's purpose.
- Select the most promising method and prepare separate, unseen bilingual cases for M03. Preserve remaining uncertainty in the milestone review.

The primary outputs are human-readable transcripts, structured JSON records, visual source/transcript comparisons, and a Typst evidence review. Audio can illustrate a verified transcript using the existing local synthesis tools.

[Milestone index](../README.md) · [M02 protocol](protocol.md) · [Experiment register](experiments/README.md) · [M01 evidence](../01-narration-feasibility/README.md)

🤖 AI author: Codex (OpenAI). Research reframing and formulas-as-presentations idea: Dani Bengl, 27 December 2026.
