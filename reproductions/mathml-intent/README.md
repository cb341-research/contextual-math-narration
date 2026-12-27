# MathML author intent and structural speech

The same expression, `|A| = 3`, can represent cardinality, determinant or absolute value. MathML's author-intent annotations can provide the intended concept explicitly. This experiment compares how two installed speech-rule engines respond to identical presentation MathML with and without intent annotations.

**Status:** executed a conceptual reproduction of the expression-level author-intent mechanism with pinned, unmodified MathCAT and Speech Rule Engine. The original paper describes the mechanism; this study supplies new controlled probes.

## Explore the outputs

Open the [comparison demo](index.html) to inspect the same visually rendered MathML expression and recorded transcripts in English and German. Expand the source details to inspect the actual intent/arg metadata.

## Findings

The source glyphs are identical in every row except for metadata. These are recorded English ClearSpeak transcripts, with the letter's spoken form retained as returned by the engine:

| MathML intent metadata | MathCAT 0.7.2 | SRE 4.1.6 |
| --- | --- | --- |
| None | determinant of cap eigh, is equal to 3 | the absolute value of A equals 3 |
| Cardinality | cardinality of cap eigh, is equal to 3 | the absolute value of A equals 3 |
| Determinant | determinant of cap eigh, is equal to 3 | the absolute value of A equals 3 |
| Absolute value | the absolute value of cap eigh; is equal to 3 | the absolute value of A equals 3 |
| Invalid argument reference | determinant of cap eigh, is equal to 3 | the absolute value of A equals 3 |

Whitespace in the table is normalized for readability; [raw MathCAT results](mathcat-results.json) and [raw SRE results](sre-results.json) retain the recorded text. MathCAT honors the three valid intent values in the tested expression. It falls back to the determinant reading for the invalid reference. SRE 4.1.6 returns the same default absolute-value reading for every tested annotation.

SRE provides explicit ClearSpeak style preferences as an alternative interface. In this run, `AbsoluteValue_Cardinality` and `AbsoluteValue_Determinant` select the expected meanings in English and German on the same unannotated expression. German MathCAT uses the English concept name "cardinality" within otherwise German speech, an important localization defect in this pinned version. Both engines assign a default meaning even when the source expression has no preceding definition.

## Mechanism

```mermaid
flowchart LR
    A["Identical presentation MathML"] --> S["SRE default"]
    A --> M["MathCAT default"]
    A --> I["Author-supplied intent and arg"]
    I --> M
    I --> S
    A --> C["Explicit ClearSpeak preference"]
    C --> S
    M --> O["Recorded speech"]
    S --> O
```

This suggests a practical integration route: a validated context resolver can supply an explicit intent annotation or a supported speech preference, while retaining an unresolved state where evidence is insufficient. The current reproduction uses authored ground-truth intent labels. It does not measure automated inference quality or how users perceive the resulting speech.

## Source and versions

Carlisle et al., *Author Intent: Eliminating Ambiguity in MathML*, [arXiv:2407.06720v2](https://arxiv.org/pdf/2407.06720v2), PDF pp. 4–6, §2.1 and Figure 2 (absolute-value intent example), consulted 27 December 2026. The [W3C core concept list](https://w3c.github.io/mathml-docs/intent-core-concepts/) includes cardinality and determinant. The experiment's [fixtures](fixtures.json) independently adapt that syntax to corpus cases c04–c07, with the [reproduction log](../../metadata/intent-reproduction-task.md) recording commands.

- MathCAT by Neil Soiffer and contributors, [MIT-licensed crate release 0.7.2](https://crates.io/crates/mathcat/0.7.2), [API documentation](https://docs.rs/mathcat/0.7.2/libmathcat/). The crate's VCS metadata records commit `cb6747be747bf2ac234d6ca42fb17130e57d7889` and dirty=true; the packaged crate and checksum in [Cargo.lock](mathcat/Cargo.lock) are the authoritative pin.
- Speech Rule Engine 4.1.6, [baseline dependency lock](../speech-rule-engine/package-lock.json).
- Rust 1.97.1, Cargo 1.97.0, Python 3.9.6, Node 25.9.0. Apple Silicon, macOS 26.6.2. Rust debug build, embedded MathCAT rule files, no cloud processing.

## Reproduce locally

From the repository root with Node/npm, Python 3.9+ and Rust/Cargo installed:

```sh
make setup
make intent-probe
```

This runs the 14 SRE attempts and 20 MathCAT attempts against the five fixtures. The first Cargo build downloads the public crate dependencies locked in `mathcat/Cargo.lock`. MathCAT includes its rules through the `include-zip` feature. The engine and its rules are unmodified. The temporary build took approximately 25 seconds on the recorded Mac.

To run individually:

```sh
node reproductions/mathml-intent/run-sre.cjs > reproductions/mathml-intent/sre-results.json
cargo build --locked --manifest-path reproductions/mathml-intent/mathcat/Cargo.toml
python3 reproductions/mathml-intent/run-mathcat.py
python3 reproductions/mathml-intent/build-demo.py
```

The original experiment used an isolated Cargo home and target under `/private/tmp`. The runner accepts `--binary` to point at an alternate build location. It measures process wall time including initialization. SRE separately records setup and invocation time, so these numbers cannot be interpreted as matched throughput.

Bibliography: `carlisle2024intent`, `mathcat072`, `sre416` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)

🤖 AI author: Codex (OpenAI), experiment, fixtures and harness. MathCAT and SRE retain upstream human authorship.
