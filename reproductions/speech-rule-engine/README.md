# Speech Rule Engine and MathJax

Speech Rule Engine (SRE) converts mathematical structure into spoken transcripts. This experiment uses MathJax to parse LaTeX as MathML, then compares MathSpeak and ClearSpeak in English and German.

**Status:** executed formula-level baseline using the unmodified engine.

## Inspect the results

The shared benchmark records 48 structural transcripts and 40 unsupported attempts. In the [interactive demo](../../demos/index.html), compare c01 (kernel and image), c04–c07 (identical vertical bars with different meaning) and c10 (nested fractions).

- [Raw SRE outputs](../../benchmarks/sre-results.json) include MathML, transcript and separate conversion/setup/generation timings.
- [Common benchmark](../../benchmarks/README.md) compares these readings with literal and contextual alternatives.

## Processing stages

```mermaid
flowchart LR
    L["Standalone LaTeX"] --> M["MathJax 3.2.2"]
    M --> X["MathML tree"]
    X --> S["Speech Rule Engine 4.1.6"]
    S --> MS["MathSpeak"]
    S --> CS["ClearSpeak"]
    MS --> T["Recorded transcript"]
    CS --> T
```

MathML conversion, SRE setup and speaking rule execution are timed separately. The run supplies no document context. 🤖 Diagram authored by Codex (OpenAI).

## Reproduce

Pinned dependencies in the [package manifest](package.json) and [lockfile](package-lock.json): MathJax 3.2.2 and Speech Rule Engine 4.1.6. Node 25.9.0, npm 11.12.1. Sources and API: [Speech Rule Engine](https://github.com/zorkow/speech-rule-engine), [MathJax](https://github.com/mathjax/MathJax-src). The installed SRE README documents `setupEngine`, `engineReady`, `toSpeech`, and locale/domain/style options. `node_modules/.bin/sre --locale de --opt` lists both German MathSpeak and ClearSpeak support. Both languages use default styles.

From the repository root:

```sh
cd reproductions/speech-rule-engine
npm ci --ignore-scripts
node run.mjs ../../corpus/cases.json > ../../benchmarks/sre-results.json
```

The runner converts standalone LaTeX through MathJax (base and AMS packages) to MathML, then sends it to SRE. It measures conversion, engine setup and narration separately and stores the exact MathML. Other input formats are marked unsupported. It uses local processing after dependencies are installed.

## Findings and scope

- 48 outputs emitted (12 standalone LaTeX cases × 2 languages × 2 domains); 40 unsupported rows for text/code. Output existence is distinct from mathematical faithfulness.
- The direct sum case uses “circled plus” / “eingekreistes Plus”. English ClearSpeak misreads the image operator as “imaginary T”. Both German domains say “der Imaginärteil der komplexen Zahl”. These are mathematical errors under valid structural parsing.
- All four `|A|=3` inputs get the same absolute-value reading. The `--opt` command lists ClearSpeak preferences `AbsoluteValue_Cardinality` and `AbsoluteValue_Determinant` in both locales. A separate context resolver could choose those preferences. This run leaves all settings at defaults.
- Nested fraction c10 is structurally explicit in both languages. ClearSpeak names the outer numerator and denominator and includes the inner division. MathSpeak provides fraction delimiters.
- German ClearSpeak c17 omits B and C after the two inner x terms in propositional distributivity. German MathSpeak and English outputs preserve them.
- The experiment supplies isolated LaTeX expressions, and the harness identifies malformed TeX via MathML `merror`. PDF OCR and document-level context are separate experimental stages.

Bibliography: `sre416`, `mathjax322` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)

🤖 AI author: Codex (OpenAI), 27 December 2026.
