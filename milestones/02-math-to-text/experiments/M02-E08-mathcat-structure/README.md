# M02-E08 — MathCAT structural speech and algebraic structure sense

**Status:** 16 actual local MathCAT calls on eight inputs, with separately authored reading candidates. No automatic parsing of the source paper, live language-model calls or learner evaluation.

[Academic comparison (PDF)](comparison.pdf) · [Editable Typst source](comparison.typ) · [Open the formula-by-formula comparison](index.html) · [Exact MathML and recorded transcripts](results.json) · [Official MathCAT demo](https://daisy.github.io/MathCATDemo/)

Research direction and supplied example: Dani Bengl, 30 December 2026. 🤖 AI author: Codex (OpenAI). MathCAT by Neil Soiffer and contributors.

## 1. Research question

What can an established symbolic speech engine already provide, and what additional information requires document context or a declared reading task?

The existing [MathML intent reproduction](../../../../reproductions/mathml-intent/README.md) established that MathCAT accepts explicit semantic intent annotations. This experiment adds nested structural speech and school algebra cases. It fixes the MathML and varies the engine speech style (SimpleSpeak and ClearSpeak), with medium verbosity and other pinned engine defaults. Independently authored examples illustrate a plain-text realization, a structure cue or a hint. The goal is to identify tractable responsibilities for a hybrid document-to-text pipeline.

The exact user research prompt was:

> whoa can we integrate https://daisy.github.io/MathCATDemo/ ; x is equal to; fraction, negative b plus or minus; the square root of b squared minus 4 a c, end root; over, 2 a, end fraction - this is direct example we could build on top? limitations of symbolic transscripts?

The user supplied Figure 1 and the [open-access paper](https://cris.unibo.it/retrieve/3a2d6609-dafe-4ca5-8cb7-c93b1cc66c87/s10649-025-10394-0.pdf).

## 2. The quadratic formula

The official demo starts with the quadratic formula. The local pinned MathCAT 0.7.2 engine returned the following raw English outputs.

$$x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}$$

**SimpleSpeak (actual engine output)**

> x is equal to; fraction, negative b plus or minus; the square root of b squared minus 4 eigh c, end root; over, 2 eigh, end fraction

**ClearSpeak (actual engine output)**

> x is equal to; the fraction with numerator; negative b plus or minus; the square root of b squared minus 4 eigh c; and denominator 2 eigh

**Authored reading for continuous audio-only prose**

> X equals a fraction. Its numerator is negative b, plus or minus the square root of the quantity b squared minus four times a times c. Its denominator is two times a.

Both engine styles preserve the nested expression. SimpleSpeak uses explicit scope delimiters. ClearSpeak identifies numerator and denominator. The outputs reproduce the engine's speech-oriented spelling of the letter a as “eigh” and retain digits. A plain-text reading suitable for ordinary document narration requires a text realization policy and checks for pronunciation-oriented spellings, digits and implied multiplication.

The quadratic coefficient condition can be recovered from earlier document context. The declared fixture context specifies real coefficients and a nonzero leading coefficient. Explaining that real roots require a nonnegative discriminant is a derived mathematical claim. It is useful for an explanatory reader goal and may be unnecessary or redundant in the source passage.

## 3. Algebraic structure sense

[Maffia, Manolino and Miragliotta (2025), *There is more to algebra than meets the eye: the case of blindness*](https://doi.org/10.1007/s10649-025-10394-0), Educational Studies in Mathematics 119, 63–77. [Accessible full text](https://d-nb.info/1370556675/34).

Figure 1 on p. 66 shows LaTeX, Lambda code and conventional notation. Figure 2 on p. 68 gives the equation-solving task. The study examines an experienced blind mathematician using NVDA speech and a text editor. In sections 4–6 (pp. 68–75), the reader first scans equation structure, then selectively rereads and manipulates groups. The paper uses Hoch and Dreyfus's account of algebraic structure sense to analyze recognizing entities, familiar substructures and useful transformations. The participant solved C and X. The paper is a single-case qualitative analysis, so we should test how these findings transfer to other readers and tasks.

For equation X from Figure 1, the rendered formula is

$$\frac14-\frac{x}{x-1}-x=5+\left(\frac14-\frac{x}{x-1}\right).$$

**SimpleSpeak (actual)**

> 1 fourth minus, fraction, x over, x minus 1, end fraction; minus x; is equal to; 5 plus; open paren; 1 fourth minus, fraction, x over, x minus 1, end fraction; close paren

**Reader-aware reconstruction (authored)**

> One quarter minus the fraction x over the quantity x minus one, minus x, equals five plus the entire quantity one quarter minus the fraction x over the quantity x minus one.

**Optional hint (authored)**

> Can you identify a quantity on the first side equivalent to the bracketed quantity on the second?

The structural transcript offers the opportunity to discover the repeated quantity. The hint explicitly directs attention to it. An explanation would go further and derive the solution, with the denominator restriction. During an independent exercise that could disclose the answer. The declared task therefore matters even when the mathematical source is perfectly recognized.

The [academic PDF](comparison.pdf) uses the shared article template with A4 margins and an unbroken reading-row grid. The [comparison page](index.html) retains all four equations in the order in the supplied screenshot (A, C, Y, X), the quadratic formula, and three matched interpretation probes. It uses source-ordered formulas and exact raw engine outputs. The authored hints and solution assessments are expandable separately.

## 4. What the baseline establishes

All 16 calls completed successfully.

| Question | Local observation | Implication |
| --- | --- | --- |
| Can an existing engine verbalize nested formulas? | Both styles expose fraction boundaries; SimpleSpeak explicitly marks the square-root end in the quadratic example. | Structural rendering is a deterministic stage with no model inference cost. |
| Does the speech preserve grouping? | Both styles speak parentheses in A, Y and X and distinguish the compound denominators. | Preserve MathML structure through acquisition. |
| Does the speech encode repeated algebraic groups? | The four task equations are read in full without an explicit explanation of cancellation. | Pattern recognition and manipulation are reader activities. Optional cues are additional transformations. |
| Can default speech resolve ambiguous notation? | Both styles read unannotated bars around capital A as a determinant. Explicit cardinality intent changes their output. | Prior source definitions and scope must license intent; an uncertain meaning needs explicit deferral. |
| Can a correct speech string be dropped directly into prose? | Raw outputs include digits, “eigh”, pause punctuation and repeated speech for repeated terms. | Text realization and editorial fit depend on the selected delivery mode and surrounding discourse. |

MathCAT additionally supports expression navigation, braille and preferences, documented in its [user guide](https://daisy.github.io/MathCAT/users.html). We tested full-expression speech through the pinned local Rust engine. Navigating individual subexpressions and editing algebra are distinct application features supported by the paper's observations. They have not been tested in E08. For the audio-only document workflow, stable equation and subexpression anchors could support rereading at the desired granularity.

## 5. Integration

The new [local Python adapter](../../../../core/mathcat.py) calls the existing [locked Rust MathCAT harness](../../../../reproductions/mathml-intent/mathcat/Cargo.toml). It checks the engine version, accepts complete MathML and independently exposes SimpleSpeak and ClearSpeak. A malformed input or failed engine call raises an explicit error. The same adapter was used for all recorded outputs. The official web demo is a useful exploratory interface for TeX, ASCIIMath and MathML. Local execution avoids uploading document content. Input conversion and expression navigation in this project remain separate acquisition and downstream work.

```mermaid
flowchart TD
    A["PDF or authored math source"] --> B["Tool: extract and validate MathML"]
    B --> C["Tool: MathCAT structural baseline"]
    B --> D["Tool: retrieve preceding context"]
    D --> E["LLM: resolve meaning and purpose, conditional medium/high effort"]
    R["Reader input: modality, familiarity, task, detail"] --> F
    E -->|"Resolved intent when supported"| C
    E --> F["LLM: contextual text realization, low/medium effort"]
    C --> F
    F --> V["Automated verification, high for semantic claims"]
    V -->|"Pass"| O["Tool: inline replacement and reference cue"]
    V -->|"Fail"| W["Withhold unsafe reading or use verified structural reading"]
```

The MathCAT stage is executed in E08. The wider architecture reuses [M02-E06](../M02-E06-reader-aware-pipeline/README.md)'s context packet and semantic verification design. The full arbitrary-PDF-to-MathML integration and LLM calls remain proposed. A raw engine fallback must be independently checked for correct structure and unresolved notation before inserting it into the clean reading copy. The original MathML, raw speech and selected final transcript should be retained for audit.

## 6. Reproduction

From the project root:

```sh
make m02-mathcat
python3 -m core.mathcat --style SimpleSpeak <<'MATHML'
<math><mfrac><mn>1</mn><mrow><mi>x</mi><mo>−</mo><mn>1</mn></mrow></mfrac></math>
MATHML
```

For an existing binary, use `make m02-mathcat MATHCAT_BINARY=/absolute/path/to/narration-mathcat-probe`. The adapter can also read a MathML file, or be called as a Python function (`MathCAT().speak(mathml, language="en", style="ClearSpeak")`). The actual run used the existing cached MathCAT 0.7.2 binary under `/private/tmp/narration-mathcat-target/debug/`, using the existing Cargo.lock and embedded rules. No web service or model was called. Run `make m02-mathcat-report` to regenerate both the HTML and the PDF from recorded outputs alone. All MathML inputs were manually prepared from the visible source formulas. The [runner](run.py) records the fixture definitions and exact style calls. [Schema](results.schema.json) validation and generated HTML identity checks are included in `make check`.

## 7. Next experiment

Use matched pairs of equations with and without brackets exposing a repeated subexpression. Ask readers to reconstruct the expression, identify repeated parts, and then solve it. Compare SimpleSpeak, ClearSpeak, an authored plain-text realization, and a separately requested hint. Retain accuracy, time and independently solicited preference. The mathematical tasks and figure provenance are available in the paper. The participants' mathematical familiarity, access modality and preference for navigation should be measured separately.

The immediate engineering task is to acquire validated MathML from located expressions and use the native structural rendering as evidence in the contextual realizer. An explicit meaning annotation can improve the structural rendering, while a contextual passage can explain the role of the equation when its purpose is supported.

[Experiment register](../README.md) · [Milestone overview](../../README.md)
