# Mathematical interpretation atlas

This M02 development atlas collects contrasting interpretations of the same mathematical notation or representation. It examines recoverable content, differences in mathematical meaning, and the author's potentially underspecified communicative purpose.

**[Open the visual atlas (PDF)](examples.pdf)** · [Bilingual candidate data (JSON)](examples.json) · [JSON Schema](examples.schema.json) · [Typst source](examples.typ)

Eleven example families contain 38 AI-authored candidate contrasts in English and Swiss High German. These are proposed development examples, including deliberate omissions, distortions and unsupported interpretations. Independent human transcripts and author-intent judgments have yet to be collected.

## Compare interpretations at a glance

### Ambiguous symbolic notation

The same printed expression supports different mathematical interpretations under the stated conventions. Each condition in parentheses supplies the relevant evidence.

| ID / page | Symbolic representation | Interpretation 1 | Interpretation 2 | Interpretation 3 | Without disambiguating context |
| --- | --- | --- | --- | --- | --- |
| A01 · 1 | $f^{-1}(y)$ | Unique $x$ with $f(x)=y$ ($f$ bijective). | $\frac{1}{f(y)}$ (pointwise multiplicative inverse convention). | $\{x\in X:f(x)=y\}$ (fiber or singleton-preimage convention). | Operation and result type unresolved. |
| A02 · 2 | $\lvert A\rvert=3$ | Cardinality $\#A=3$ (finite-set context). | $\det(A)=3$ (square-matrix context). | Absolute value, $A\in\{-3,3\}$ (real-number context). | Retain the visible bars and mark the ambiguity. |
| A03 · 3 | $x'=2$ | $\frac{dx}{dt}=2$ (differentiation convention). | $x_{\mathrm{next}}=2$ (primed-state convention). | | Role of the prime unresolved. |
| A04 · 4 | $A\subset B$ | $A\subseteq B$ and $A\ne B$ (strict convention). | $A\subseteq B$ (inclusive convention). | | Inclusion is established. Strictness is unresolved. |
| A05 · 5 | $A^2$ | $AA$ (matrix multiplication, square matrix). | $A\times A=\{(a,b):a,b\in A\}$ (Cartesian square of a set). | | Object type and operation unresolved. |

### Structure and communicative focus

These representations also admit different faithful readings according to the intended task. Deliberately distorted or unsupported readings are marked in the final column.

| ID / page | Symbolic or visual representation | Reading 1: reconstruct structure | Reading 2: explain relationship or meaning | Reading 3: alternative focus | Ambiguity or limitation |
| --- | --- | --- | --- | --- | --- |
| S01 · 6 | $\frac{1+\frac{x}{y}}{z}$, $y,z\ne0$ | Outer numerator $1+\frac{x}{y}$, denominator $z$, and both nonzero conditions. | Compute $u=\frac{x}{y}$, then $v=1+u$, then $\frac{v}{z}$. | | “One plus x over y over z” could also express $1+\frac{x}{yz}$. Flattened text can lose the fraction boundaries. |
| S02 · 7 | $\forall x\in\mathbb{R}\;\exists y\in\mathbb{R}:y>x$ | For every real $x$, there exists a real $y>x$. | No greatest real element: $\neg\exists m\in\mathbb{R}\;\forall x\in\mathbb{R}:x\le m$. | | The compact reading hides quantifier syntax. $\exists y\in\mathbb{R}\;\forall x\in\mathbb{R}:y>x$ reverses the order and changes the claim. |
| G01 · 8 | [Change-of-basis diagram](sources/change-of-basis-user.png), $M'=P^{-1}MP$ | New $\xrightarrow{P}$ standard $\xrightarrow{M}$ transformed standard $\xrightarrow{P^{-1}}$ transformed new, or direct $M'$. | Convert coordinates, apply $M$ and return to the new basis. | Both paths represent the same underlying linear map, with $M'=P^{-1}MP$. | The diagram alone cannot establish that the author intended to teach eigenvalue invariance. |
| G02 · 9 | [Directed diamond graph](figures/diamond.svg), $A\to B\to D$, $A\to C\to D$ | Two directed paths from $A$ to $D$. | Alternative routes via $B$ or $C$ (transition-edge semantics). | $D$ requires both $B$ and $C$ (mandatory-prerequisite semantics). | Graph topology establishes the paths. Edge meaning requires a legend or context. |
| G03 · 10 | [Function plot](figures/square-plot.svg), $f(x)=x^2$, $x\in[-2,2]$ | Upward-opening parabola through $(0,0)$ on $[-2,2]$. | Even symmetry, $f(-x)=f(x)$. | $\min_{x\in[-2,2]} f(x)=f(0)=0$. | Several supported mathematical features compete for explanatory focus. The author's priority remains unknown. |
| G04 · 11 | [Set-distributivity proof tree](sources/proof-tree-user.png), $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$ | Follow premises, inference rules, branch assumptions and discharge. | Both cases, $x\in A\cap B$ and $x\in A\cap C$, establish $x\in A\cap(B\cup C)$. | Prove $\supseteq$ by cases, then combine $\subseteq$ and $\supseteq$ to obtain equality. | Compression loses individual inference details. The author may intend the symmetry, the theorem, or the full derivation. |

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

## Structured data contract

The [Draft 2020-12 schema](examples.schema.json) defines each source as one of four explicit representation types. A formula has LaTeX and separate hypothesis expressions. A graph has vertex identifiers and directed edge objects. A function plot has a typed function, interval and axes. A supplied diagram has a diagram type, original image hash and explicit symbolic content. Candidate records require a condition type, evidence status, symbolic interpretation (LaTeX counterpart, underdetermined meaning, or descriptive focus), bilingual transcript, and concrete interpretation difference. The data carries its schema version and relative `$schema` reference.

`make check` validates the actual JSON against this schema and additionally checks ID uniqueness, edge endpoints, coordinate bounds and source hashes. Schema validity establishes the data contract. Mathematical fidelity and author intention remain separate research judgments.

## Regenerate

From the repository root:

```sh
make m02-examples
```

The Python script renders the authored graph and plot from the JSON data, and Typst compiles the atlas. Run `make check` to verify the candidate data, source hashes and the other project evidence.

[Back to M02](../README.md) · [M02 protocol](../protocol.md) · [Milestone index](../../README.md)

🤖 AI author: Codex (OpenAI). Research questions and the two user-provided visual examples: Dani Bengl.
