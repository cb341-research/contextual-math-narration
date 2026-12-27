# M02 — Mathematical document-to-text

**Status: active research formulation.** Experiments are proposed and await execution.

## Research question

> How can a visually and symbolically structured mathematical discourse be transformed into linear natural language while preserving its mathematical meaning?

Dani Bengl reframed mathematical formulas as miniature presentations. They communicate through compact symbolic structure, spatial arrangement, scope, and context. A mathematical document combines prose with such representations. A linear transcript makes their communicative content accessible to a reader or listener through ordinary natural language.

The target is **mathematically faithful, linear natural-language text**. It can describe an expression literally, render its structure, express its contextual meaning, or guide the reader through the reasoning. The appropriate degree of detail depends on the task and audience.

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

## Three initial investigations

| Experiment | Research question |
| --- | --- |
| [M02-E01 · Structural linearization](experiments/README.md#m02-e01--structural-linearization) | Which information encoded in spatial or symbolic structure must surface in a linear transcript? |
| [M02-E02 · Contextual grounding](experiments/README.md#m02-e02--contextual-grounding) | Can the transcript bind the correct meaning to an occurrence using earlier definitions, redefinitions and scope? |
| [M02-E03 · Equivalent presentations](experiments/README.md#m02-e03--equivalent-presentations) | Can different representations of a mathematical claim or argument yield equally faithful transcripts? |

M01's corpus and reproductions are the development evidence. The [M02 protocol](protocol.md) defines the proposed artifact contract, experimental controls and evaluation rubric. New observations and independently written fixtures will be documented per experiment.

Start with the [mathematical interpretation atlas](examples/README.md). It contains 11 example families and 38 bilingual candidate contrasts, including the two user-supplied diagrams. It explicitly distinguishes notation ambiguity, recoverable structure, and possible communicative focus. It is a development resource for the three investigations.

## Exit criteria

- Define a transcript interface with linear language, source and context provenance, decision status and explicit ambiguity or structure-loss warnings.
- Execute the three focused comparisons on small documented fixtures. Retain inputs, actual text outputs, provider decisions and claim-level assessments.
- Identify which classes of information survive, which require contextual interpretation, and where the present representation or method fails.
- Select the most promising method and prepare separate, unseen bilingual cases for M03. Preserve remaining uncertainty in the milestone review.

The primary outputs are human-readable transcripts, structured JSON records, visual source/transcript comparisons, and a Typst evidence review. Audio can illustrate a verified transcript using the existing local synthesis tools.

[Milestone index](../README.md) · [M02 protocol](protocol.md) · [Experiment register](experiments/README.md) · [M01 evidence](../01-narration-feasibility/README.md)

🤖 AI author: Codex (OpenAI). Research reframing and formulas-as-presentations idea: Dani Bengl, 27 December 2026.
