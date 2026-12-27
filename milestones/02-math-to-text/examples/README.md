# Mathematical interpretation atlas

This M02 development atlas collects contrasting interpretations of the same mathematical notation or representation. It examines recoverable content, differences in mathematical meaning, and the author's potentially underspecified communicative purpose.

**[Open the visual atlas (PDF)](examples.pdf)** · [Bilingual candidate data (JSON)](examples.json) · [Typst source](examples.typ)

Eleven example families contain 38 AI-authored candidate contrasts in English and Swiss High German. These are proposed development examples, including deliberate omissions, distortions and unsupported interpretations. Independent human transcripts and author-intent judgments have yet to be collected.

## Compare interpretations at a glance

### Ambiguous symbolic notation

The same printed expression supports different mathematical interpretations under the stated conventions. Each condition in parentheses supplies the relevant evidence.

| ID / page | Symbolic representation | Interpretation 1 | Interpretation 2 | Interpretation 3 | Without disambiguating context |
| --- | --- | --- | --- | --- | --- |
| A01 · 1 | `f⁻¹(y)` | The unique input mapped to y (f is bijective). | One divided by f(y) (pointwise multiplicative inverse convention). | The set of inputs mapped to y (fiber or singleton-preimage convention). | Operation and result type unresolved. |
| A02 · 2 | `\|A\| = 3` | Set A has three elements (finite-set context). | Determinant of A is three (square-matrix context). | Absolute value of A is three (real-number context). | Retain the visible bars and mark the ambiguity. |
| A03 · 3 | `x′ = 2` | The time derivative of x is two (differentiation convention). | The state value after a transition is two (primed-state convention). | | Role of the prime unresolved. |
| A04 · 4 | `A ⊂ B` | A is a proper subset of B (strict convention). | A is a subset of B, allowing equality (inclusive convention). | | Inclusion is established. Strictness is unresolved. |
| A05 · 5 | `A²` | Matrix A multiplied by itself (square matrix). | Ordered pairs of elements of A (Cartesian square of a set). | | Object type and operation unresolved. |

### Structure and communicative focus

These representations also admit different faithful readings according to the intended task. Deliberately distorted or unsupported readings are marked in the final column.

| ID / page | Symbolic or visual representation | Reading 1: reconstruct structure | Reading 2: explain relationship or meaning | Reading 3: alternative focus | Ambiguity or limitation |
| --- | --- | --- | --- | --- | --- |
| S01 · 6 | `(1 + x/y)/z`, y,z ≠ 0 | Outer numerator one plus x divided by y; outer denominator z; both nonzero conditions. | Divide x by y, add one, then divide by z. | | “One plus x over y over z” under-specifies grouping. Flattened text can lose the fraction boundaries. |
| S02 · 7 | `∀x ∈ ℝ, ∃y ∈ ℝ: y > x` | For every real x, there exists a real y greater than x. | The real numbers have no greatest element. | | The compact reading hides quantifier syntax. Reversing their order changes the claim. |
| G01 · 8 | [Change-of-basis diagram](sources/change-of-basis-user.png) | Describe the four states and arrows P, M, P⁻¹ and M′. | Convert coordinates, apply M and return to the new basis. | Both paths represent the same underlying linear map, with M′ = P⁻¹MP. | The diagram alone cannot establish that the author intended to teach eigenvalue invariance. |
| G02 · 9 | [Directed diamond graph](figures/diamond.svg) | A → B → D and A → C → D. | Two possible routes to D (transition-edge semantics). | D requires both B and C (mandatory-prerequisite semantics). | Graph topology establishes the paths. Edge meaning requires a legend or context. |
| G03 · 10 | [Plot of y = x²](figures/square-plot.svg) | Upward-opening parabola through the origin on [−2,2]. | Opposite inputs have the same output. | Minimum displayed value zero at x = 0. | Several supported mathematical features compete for explanatory focus. The author's priority remains unknown. |
| G04 · 11 | [Set-distributivity proof tree](sources/proof-tree-user.png) | Follow premises, inference rules, branch assumptions and discharge. | Both branches use the same membership argument pattern. | Reverse inclusion follows by cases; together the inclusions give equality. | Compression loses individual inference details. The author may intend the symmetry, the theorem, or the full derivation. |

The [visual atlas](examples.pdf) expands each row into the complete English transcript candidates, explicit source evidence, and a question for the author. The JSON includes their German versions.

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
