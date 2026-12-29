# Contextual transcription of linear algebra

**[Read the revised research article (PDF)](examples.pdf)** · [Typst source](examples.typ) · [Experiment M02-E05](../experiments/M02-E05-linear-algebra/README.md)

The article follows a single mathematical argument: least squares, normal equations, orthogonal projection, numerical fitting and change of basis. Four target statements are narrated with the target alone, a local preceding block, and the complete preceding exposition. A matched alternative uses the same idempotence equation for oblique projection. Two continuous scripts show how the entire chapter can be read aloud with attention to formula reconstruction or conceptual and proof-oriented guidance. Each source block is immediately followed by its two shaded, source-labelled transcript blocks. The three context-window readings appear at the corresponding target, so the chapter can be read in source order without referring back to a separate script section.

| Material | Purpose |
| --- | --- |
| [Original linear algebra exposition](../experiments/M02-E05-linear-algebra/passage.typ) | Exact source blocks and alternative context |
| [13 context-window responses](../experiments/M02-E05-linear-algebra/responses.txt) | Compare grounding, inference and discourse purpose |
| [Formula-led script](../experiments/M02-E05-linear-algebra/formula-led.txt) | Follow the mathematical operations in source order |
| [Context-led script](../experiments/M02-E05-linear-algebra/context-led.txt) | Hear the meaning and warrants while looking at the mathematics |
| [Evaluation record](../experiments/M02-E05-linear-algebra/README.md#actual-outputs-and-observations) | Exact arithmetic checks, claim review and limitations |
| [Pedagogical literature and teaching resources](../../../literature/pedagogy.md) | Research basis and practical training materials |

The candidate transcripts were authored by Codex; no independent provider or learner comparison has been executed. The numerical results are independently reproducible by exact rational arithmetic.

## Prior development material

The [earlier breadth-oriented paper](breadth.pdf) ([source and provenance](breadth.md)) preserves the 56 proposed readings and prompts across nine cases, including the supplied research article. The [interpretation catalogue](catalogue.md) retains all 43 families and 152 bilingual candidate readings, including diagnostic controls, the two user-supplied diagrams and eight programming cases. The [underlying JSON](examples.json), [schema](examples.schema.json), [drawings](figures/README.md) and [supplied visual sources](sources/README.md) are unchanged.

## Reproduce

```sh
make m02-examples       # current linear algebra article
make m02-breadth        # archived breadth-oriented article
make m02-catalogue      # optional diagnostic catalogue
make check              # numerical checks, schema and citation consistency
```

The current article uses Typst 0.15.0, New Computer Modern and Math, and the project's academic formatting specification. In-text citations and explicit reference links are clickable. The shared [bibliography](../../../references.bib) and local citation manifest remain synchronized.

[Back to M02](../README.md) · [M02 protocol](../protocol.md) · [Milestone index](../../README.md)

🤖 AI author: Codex (OpenAI). Research direction: Dani Bengl.
