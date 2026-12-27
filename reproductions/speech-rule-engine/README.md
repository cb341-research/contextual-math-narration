# Speech Rule Engine and MathJax

🤖 AI author: Codex (OpenAI), 27 December 2026.

**Status:** executed tool baseline / partial replication of formula-level speech generation. SRE is used unmodified, with no claim of reproduced published results.

Pinned dependencies in the package manifest and lockfile: MathJax 3.2.2 and Speech Rule Engine 4.1.6. Node 25.9.0, npm 11.12.1. Sources and API: [Speech Rule Engine](https://github.com/zorkow/speech-rule-engine), [MathJax](https://github.com/mathjax/MathJax-src). The installed SRE README documents `setupEngine`, `engineReady`, `toSpeech`, and locale/domain/style options. `node_modules/.bin/sre --locale de --opt` lists both German MathSpeak and ClearSpeak support. Both languages use default styles.

```sh
cd reproductions/speech-rule-engine
npm ci --ignore-scripts
node run.mjs ../../corpus/cases.json > ../../benchmarks/sre-results.json
```

The runner converts standalone LaTeX through MathJax (base and AMS packages) to MathML, then sends it to SRE. It measures conversion, engine setup and narration separately and stores the exact MathML. Other input formats are marked unsupported. It uses local processing after dependencies are installed.

## Executed observations

- 48 outputs emitted (12 standalone LaTeX cases × 2 languages × 2 domains); 40 unsupported rows for text/code. Output existence is distinct from mathematical faithfulness.
- The direct sum case uses “circled plus” / “eingekreistes Plus”. English ClearSpeak misreads the image operator as “imaginary T”. Both German domains say “der Imaginärteil der komplexen Zahl”. These are mathematical errors under valid structural parsing.
- All four `|A|=3` inputs get the same absolute-value reading. The `--opt` command lists ClearSpeak preferences `AbsoluteValue_Cardinality` and `AbsoluteValue_Determinant` in both locales. A separate context resolver could choose those preferences. This run leaves all settings at defaults.
- Nested fraction c10 is structurally explicit in both languages. ClearSpeak names the outer numerator and denominator and includes the inner division. MathSpeak provides fraction delimiters.
- German ClearSpeak c17 omits B and C after the two inner x terms in propositional distributivity. German MathSpeak and English outputs preserve them.
- No OCR, context or document-level inference is part of SRE here. Malformed TeX producing `merror` is explicitly marked as an error.
