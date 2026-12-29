# Development case catalogue

This M02 development atlas collects contrasting interpretations of the same mathematical notation or representation. It examines recoverable content, differences in mathematical meaning, and the author's potentially underspecified communicative purpose.

**[Read the earlier task-oriented research article](breadth.pdf)** · [Bilingual candidate data (JSON)](examples.json) · [JSON Schema](examples.schema.json) · [Diagnostic catalogue source](catalogue.typ) · [Inline mathematical typesetting](inline-format.typ)

Forty-three example families contain 152 AI-authored candidate contrasts in English and Swiss High German. The original 11 families and 38 candidates retain their IDs. Cases flow across pages and can be located by their PDF headings and bookmarks. The 29 December 2026 extensions add 10 notation families, four structured expressions, 10 diagrams and eight programming examples. These are proposed development examples, including deliberate omissions, distortions and unsupported interpretations. Independent human transcripts and author-intent judgments have yet to be collected.

## Compare interpretations at a glance

### Ambiguous symbolic notation

The same printed expression supports different mathematical interpretations under the stated conventions. Each condition in parentheses supplies the relevant evidence.

| ID | Symbolic representation | Interpretation 1 | Interpretation 2 | Interpretation 3 | Without disambiguating context |
| --- | --- | --- | --- | --- | --- |
| A01 | $f^{-1}(y)$ | Unique $x$ with $f(x)=y$ ($f$ bijective). | $\frac{1}{f(y)}$ (pointwise multiplicative inverse convention). | $\{x\in X:f(x)=y\}$ (fiber or singleton-preimage convention). | Operation and result type unresolved. |
| A02 | $\lvert A\rvert=3$ | Cardinality $\#A=3$ (finite-set context). | $\det(A)=3$ (square-matrix context). | Absolute value, $A\in\{-3,3\}$ (real-number context). | Retain the visible bars and mark the ambiguity. |
| A03 | $x'=2$ | $\frac{dx}{dt}=2$ (differentiation convention). | $x_{\mathrm{next}}=2$ (primed-state convention). | | Role of the prime unresolved. |
| A04 | $A\subset B$ | $A\subseteq B$ and $A\ne B$ (strict convention). | $A\subseteq B$ (inclusive convention). | | Inclusion is established. Strictness is unresolved. |
| A05 | $A^2$ | $AA$ (matrix multiplication, square matrix). | $A\times A=\{(a,b):a,b\in A\}$ (Cartesian square of a set). | | Object type and operation unresolved. |

### Structure and communicative focus

These representations also admit different faithful readings according to the intended task. Deliberately distorted or unsupported readings are marked in the final column.

| ID | Symbolic or visual representation | Reading 1: reconstruct structure | Reading 2: explain relationship or meaning | Reading 3: alternative focus | Ambiguity or limitation |
| --- | --- | --- | --- | --- | --- |
| S01 | $\frac{1+\frac{x}{y}}{z}$, $y,z\ne0$ | Outer numerator $1+\frac{x}{y}$, denominator $z$, and both nonzero conditions. | Compute $u=\frac{x}{y}$, then $v=1+u$, then $\frac{v}{z}$. | | “One plus x over y over z” could also express $1+\frac{x}{yz}$. Flattened text can lose the fraction boundaries. |
| S02 | $\forall x\in\mathbb{R}\;\exists y\in\mathbb{R}:y>x$ | For every real $x$, there exists a real $y>x$. | No greatest real element: $\neg\exists m\in\mathbb{R}\;\forall x\in\mathbb{R}:x\le m$. | | The compact reading hides quantifier syntax. $\exists y\in\mathbb{R}\;\forall x\in\mathbb{R}:y>x$ reverses the order and changes the claim. |
| G01 | [Change-of-basis diagram](sources/change-of-basis-user.png), $M'=P^{-1}MP$ | New $\xrightarrow{P}$ standard $\xrightarrow{M}$ transformed standard $\xrightarrow{P^{-1}}$ transformed new, or direct $M'$. | Convert coordinates, apply $M$ and return to the new basis. | Both paths represent the same underlying linear map, with $M'=P^{-1}MP$. | The diagram alone cannot establish that the author intended to teach eigenvalue invariance. |
| G02 | [Directed diamond graph](figures/diamond.svg), $A\to B\to D$, $A\to C\to D$ | Two directed paths from $A$ to $D$. | Alternative routes via $B$ or $C$ (transition-edge semantics). | $D$ requires both $B$ and $C$ (mandatory-prerequisite semantics). | Graph topology establishes the paths. Edge meaning requires a legend or context. |
| G03 | [Function plot](figures/square-plot.svg), $f(x)=x^2$, $x\in[-2,2]$ | Upward-opening parabola through $(0,0)$ on $[-2,2]$. | Even symmetry, $f(-x)=f(x)$. | $\min_{x\in[-2,2]} f(x)=f(0)=0$. | Several supported mathematical features compete for explanatory focus. The author's priority remains unknown. |
| G04 | [Set-distributivity proof tree](sources/proof-tree-user.png), $A\cap(B\cup C)=(A\cap B)\cup(A\cap C)$ | Follow premises, inference rules, branch assumptions and discharge. | Both cases, $x\in A\cap B$ and $x\in A\cap C$, establish $x\in A\cap(B\cup C)$. | Prove $\supseteq$ by cases, then combine $\subseteq$ and $\supseteq$ to obtain equality. | Compression loses individual inference details. The author may intend the symmetry, the theorem, or the full derivation. |

The optional diagnostic catalogue (`make m02-catalogue`) expands each row into complete English candidates, explicit source evidence and a question for the author. The JSON includes their German versions. The main research article instead develops purposeful reading tasks.

## Extended collection

### Further notation conventions

| ID | Representation | Alternative meanings | Information needed |
| --- | --- | --- | --- |
| A06 | $a\cdot b$ | Scalar multiplication, Euclidean dot product, group operation | Operand types and operation definition |
| A07 | $[a,b]$ | Closed interval, commutator | Domain and bracket convention |
| A08 | $\langle a,b\rangle$ | Inner product, ordered pair, generated subgroup | Object type and delimiter convention |
| A09 | $\log x$ | Natural, binary, common logarithm | Base convention |
| A10 | $n\in\mathbb N$ | Nonnegative or positive integer | Whether zero belongs to the domain |
| A11 | $\Delta x$ | Finite increment, Laplacian | Object type and delta convention |
| A12 | $\lVert x\rVert$ | Euclidean norm, maximum norm | Defined norm on the space |
| A13 | $AB$ | Matrix product, segment length, function composition | Operand type and composition convention |
| A14 | $A^*$ | Conjugate transpose, Kleene star, optimal choice | Field and defined star operation |
| A15 | $a\sim b$ | Matrix similarity, equivalence relation, asymptotic equivalence | Defined relation and limiting regime |

### Further spatially structured expressions

| ID | Representation | Structural reading | Guided or contextual reading | Deliberate error |
| --- | --- | --- | --- | --- |
| S03 | $\sum_{k=1}^n(u_{k+1}-u_k)$, $n\ge1$ | Bound index and summand | Telescoping cancellation leaves $u_{n+1}-u_1$. | Lose the final index increment. |
| S04 | $\begin{pmatrix}1&2\\0&1\end{pmatrix}$ | Two rows with all entries | Left multiplication of column vectors gives $(x,y)\mapsto(x+2y,y)$. | Transpose the off-diagonal entry. |
| S05 | $f(x)=\begin{cases}x^2&x<0\\x&x\ge0\end{cases}$, $x\in\mathbb R$ | Each formula with its condition | The branches meet continuously at zero. | Reverse the branch conditions. |
| S06 | $-2^{3^2}$ | Nested exponent and external negation | Evaluate to $-512$. | Left-associate the powers. |

### Further diagrams, graphs and tables

| ID | Visual source | Possible readings | Specific risk |
| --- | --- | --- | --- |
| G05 | [Venn diagram](figures/g05.svg) | Locate four regions, identify the intersection, identify the symmetric difference. | Confuse intersection and union. |
| G06 | [Number line](figures/g06.svg) | Describe marked endpoints, read the interval, state the inequality. | Include an excluded endpoint. |
| G07 | [Mapping diagram](figures/g07.svg) | Enumerate arrows, explain noninjectivity, explain nonsurjectivity. | Assert bijectivity despite repeated and unused targets. |
| G08 | [Order diagram](figures/g08.svg) | Explain partial order under Hasse conventions, or describe an undirected graph. | Infer order from geometry alone. |
| G09 | [Probability tree](figures/g09.svg) | Read a conditional probability, multiply along one path, sum path probabilities. | Confuse conditional and joint probability. |
| G10 | [Scatter plot](figures/g10.svg) | Describe the point pattern or qualitative association. | Claim causality from a plot. |
| G11 | [Vector diagram](figures/g11.svg) | Reconstruct the parallelogram or describe the vector sum. | Read the diagonal as subtraction. |
| G12 | [Right triangle](figures/g12.svg) | Identify sides and right angle, derive the Pythagorean relation under Euclidean assumptions. | Infer exact length ratios from a schematic. |
| G13 | [Contingency table](figures/g13.svg) | Reconstruct the cells, compare pass rates, describe group composition among passes. | Change the conditioning denominator. |
| G14 | [Bar chart](figures/g14.svg) | Read absolute counts, compute the difference, compute the ratio. | Apply percentage-point units to counts. |

These examples support a comparison between a listener who needs to reconstruct the representation and a sighted learner who can follow the illustration while listening. For the latter, test whether a shorter reading focused on a relevant relation improves understanding, and whether omitting symbol-level details creates new misunderstandings. The intended learning task must be specified before deciding which information can be compressed.

## Analogy with algorithmic programming

Dani Bengl proposed comparing mathematical narration with the narration of code. A short program is another highly structured representation which can be described at several levels: its syntax and execution order, its observable behaviour, its invariant or proof of correctness, and its role in a larger task. Each perspective may serve a distinct learning goal.

For example, a function testing whether all list elements are positive can be described as a loop with an early return, as a universal quantification, or through the empty-list edge case. The first helps reconstruct the implementation, the second helps a caller understand the contract, and the third clarifies a mathematical consequence that a brief summary might omit.

| ID | Python example | Alternative readings | Typical error |
| --- | --- | --- | --- |
| P01 | Remove duplicates | Statements, output contract preserving first occurrences, loop invariant | Introduce sorting |
| P02 | `return a + b` | Integer addition, string or list concatenation, unresolved overload | Assume operand types without caller evidence |
| P03 | Binary search for lower bound | Boundary updates, insertion-index contract, invariant | Treat it as exact search |
| P04 | Euclidean GCD algorithm | Simultaneous assignment, mathematical result, GCD invariant | Treat tuple assignment as sequential |
| P05 | All elements positive | Early return, universal claim, vacuous truth | Replace “all” with “at least one” |
| P06 | Count adjacent increases | Indentation and control flow, cardinality of a set of adjacent indices | Count all increasing pairs |
| P07 | In-place sorting | Method call, returned contents, side effects and aliasing | Invent a sorted copy |
| P08 | Recursive binary tree size | Base case and recursion, node count, structural induction | Confuse size with height |

The programming examples supply an analogy for the M02 comparisons. Their execution permits direct behaviour checks at specified inputs. Mathematical reconstruction, claim preservation, and human evaluation address the more general fidelity question. See also the project’s [code summarization literature note](../../../literature/README.md#adjacent-research) concerning Stapleton et al. (2020).

### Illustrative execution checks

The eight original Python functions were executed locally with Python 3.9.6 on the concrete inputs below. All checks passed. These checks establish selected input-output observations and demonstrate counterexamples to inaccurate readings. General correctness and human comprehension remain independent research questions.

| ID | Inputs | Observed result |
| --- | --- | --- |
| P01 | `[3, 1, 3]` | `[3, 1]` |
| P02 | `2, 3`; `"ab", "cd"`; `[1], [2]` | `5`; `"abcd"`; `[1, 2]` |
| P03 | `[1, 3, 3, 7]` with `3`, `4`, `8` | `1`, `3`, `4` |
| P04 | `48, 18`; `0, 5` | `6`; `5` |
| P05 | `[]`; `[2, 0, 3]` | `True`; `False` |
| P06 | `[1, 3, 2, 4]`; `[]` | `2`; `0` |
| P07 | `[3, 1, 3]` | Same list object, mutated to `[1, 3, 3]` |
| P08 | `(None, (None, None))`; `None` | `2`; `0` |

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

The two supplied screenshots are retained as [local source evidence](sources/README.md), and twelve original [figures](figures/README.md) are generated from structured data. The German candidates are in the JSON. The diagnostic catalogue uses English for compact comparison.

## Structured data contract

The [Draft 2020-12 schema](examples.schema.json) defines each source as one of six explicit representation types. A formula has LaTeX and separate hypothesis expressions. A graph has vertex identifiers and directed edge objects. A function plot has a typed function, interval and axes. A supplied diagram has a diagram type, original image hash and explicit symbolic content. A schematic has a diagram family and bounded visual primitives describing explicit coordinates, labels, arrows, markers and regions. Schematic coordinates are drawing units; mathematical measurements require visible labels or additional context. A program has an exact Python 3 source fragment, a named entry point and explicit input assumptions. Candidate records require a condition type, evidence status, symbolic interpretation (LaTeX counterpart, underdetermined meaning, or descriptive focus), bilingual transcript, and concrete interpretation difference. The data carries its schema version and relative `$schema` reference.

`make check` validates the actual JSON against this schema and additionally checks ID uniqueness, edge endpoints, coordinate bounds, source hashes, Python syntax and entry-point names. Schema validity establishes the data contract. Mathematical fidelity and author intention remain separate research judgments.

## Regenerate

From the repository root:

```sh
make m02-catalogue
```

The Python script renders the authored graph, plot and schematics from the JSON data, and Typst compiles the diagnostic catalogue. The [inline typesetting source](inline-format.typ) supplies mathematical notation and code identifiers for the exact English text fields while preserving the plain transcript data for generation and evaluation. When editing a displayed string, update its typesetting annotation as well. The typesetting source uses continuous pagination, 130 mm of text width, 11 pt body text and numbered captions. Run `make check` to verify the candidate data, source hashes, annotation keys and the other project evidence.

### Layout verification

The archived 29 December 2026 catalogue layout was compiled with Typst 0.15.0 and inspected using Poppler 26.02.0 (`pdfinfo`, `pdffonts`, `pdftotext -bbox-layout`, `pdftohtml -xml -i -zoom 1` and `pdftoppm`). The 37-page diagnostic catalogue contains all 43 case headings and 152 candidate rows; the status and difference of every row occur on the same page. The first body paragraph has 14.66 pt baseline intervals, measured horizontal bounds of 113.386 and 481.890 pt (130 mm), and 69–78 characters per line. Extracted non-math text uses only 9, 11 and 14 pt at black (`#000000`). Embedded fonts are New Computer Modern, its Math companion and DejaVu Sans Mono for code. There are 14 numbered figures and eight numbered listings; the supplied proof-tree crop is retained as a facsimile of the original evidence. All pages were rendered and reviewed at that revision. The JSON transcript wording remains the original data.

[Back to M02](../README.md) · [M02 protocol](../protocol.md) · [Milestone index](../../README.md)

🤖 AI author: Codex (OpenAI). Research questions, programming analogy and the two user-provided visual examples: Dani Bengl.
