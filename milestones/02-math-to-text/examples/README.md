# Mathematical interpretation atlas

This M02 development atlas collects contrasting interpretations of the same mathematical notation or representation. It examines recoverable content, differences in mathematical meaning, and the author's potentially underspecified communicative purpose.

**[Open the visual atlas (PDF)](examples.pdf)** · [Bilingual candidate data (JSON)](examples.json) · [Typst source](examples.typ)

Eleven example families contain 38 AI-authored candidate contrasts in English and Swiss High German. These are proposed development examples, including deliberate omissions, distortions and unsupported interpretations. Independent human transcripts and author-intent judgments have yet to be collected.

## Browse the examples

| ID / PDF page | Mathematical representation | What changes between interpretations? |
| --- | --- | --- |
| A01 · 1 | `f^{-1}(y)` | A unique inverse-function value, a reciprocal or a set of preimages under differing definitions. |
| A02 · 2 | `\|A\| = 3` | Cardinality, determinant, absolute value or unresolved meaning. Reuses M01 development cases. |
| A03 · 3 | `x' = 2` | A derivative versus an updated state value. |
| A04 · 4 | `A ⊂ B` | Proper inclusion versus inclusion that permits equality, depending on convention. |
| A05 · 5 | `A^2` | Matrix multiplication versus ordered pairs in a Cartesian square. |
| S01 · 6 | Nested fraction | Explicit grouping, sequential calculation, under-specified linear text and flattened-source uncertainty. |
| S02 · 7 | Nested quantifiers | Faithful structure, equivalent proposition and a deliberately reversed quantifier dependency. |
| G01 · 8 | User's change-of-basis diagram | Reconstruction of the square, computational route, conceptual equivalence and speculative purpose. |
| G02 · 9 | Original directed diamond graph | Observable topology, alternative transition routes or mandatory joint prerequisites. |
| G03 · 10 | Original plot of a square function | Visible shape, symmetry and minimum. Each is a possible focus. |
| G04 · 11 | User's proof tree | Detailed inference reconstruction, symmetric branch pattern, theorem-focused account and a deliberately incorrect completeness claim. |

## Three distinct sources of variation

```mermaid
flowchart TD
    A["Mathematical representation"] --> B["Which meaning is supported?"]
    B --> C["Which structural relationships are available?"]
    C --> D["Which information serves the given task?"]
    D --> E["Candidate transcript and evidence"]
    B -->|"Definition unavailable"| U["Explicit uncertainty"]
    C -->|"Structure unavailable"| U
    D -->|"Author's priority unknown"| V["Multiple faithful candidate readings"]
```

**Meaning ambiguity** can change the mathematical object, type, operation or truth conditions. Conditional readings require the supplied definition or convention. **Structure and extraction** can change which information survives the transformation. **Communicative focus** can yield different faithful descriptions of the same source, for example a reconstruction of all edges versus an explanation of the relationship between two paths.

Each page presents the source, explicit or established evidence, what remains ambiguous, competing candidates, their differences, and a targeted question for the author or reviewer. A supported interpretation is conditional on its documented source, context or task. Statements about the author's teaching intention require independent evidence from the author.

## Use the examples in M02

The atlas serves the [structural linearization](../experiments/README.md#m02-e01--structural-linearization), [contextual grounding](../experiments/README.md#m02-e02--contextual-grounding) and [equivalent presentations](../experiments/README.md#m02-e03--equivalent-presentations) investigations. Develop candidate methods against source and permitted context, withholding the candidate transcript and difference analysis as appropriate.

For a human study, provide the source and defined task to several independent reviewers. Ask them to describe the mathematical content, identify what the picture makes clear, and explain which information their transcript preserves or compresses. Separately ask the source author about their intended takeaway when available. Compare the reviewers' transcripts, their claim fidelity and their stated task assumptions. The candidate differences in this atlas are hypotheses and designed contrasts for that evaluation, not measured agreement or intention-recovery results.

The two supplied screenshots are retained as [local source evidence](sources/README.md), and the original [graph and plot](figures/README.md) are generated from exact data. The German candidates are in the JSON. The visual PDF uses English for compact comparison.

## Regenerate

From the repository root:

```sh
make m02-examples
```

The Python script renders the authored graph and plot from the JSON data, and Typst compiles the atlas. Run `make check` to verify the candidate data, source hashes and the other project evidence.

[Back to M02](../README.md) · [M02 protocol](../protocol.md) · [Milestone index](../../README.md)

🤖 AI author: Codex (OpenAI). Research questions and the two user-provided visual examples: Dani Bengl.
