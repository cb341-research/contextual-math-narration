# Interactive narration demo

Explore the same mathematical expression across different languages, narration approaches and preceding-context conditions.

## Open the demo

Open [index.html](index.html) in a browser. All case data and recorded benchmark outputs are included in the checked-in page assets, so the demo works without a server. Alternatively, from the repository root:

```sh
make run
```

Visit [localhost:8765/demos/](http://127.0.0.1:8765/demos/).

## Suggested examples

| Case | What to compare |
| --- | --- |
| c01 — Projection decomposition | The contextual reference preserves the kernel, image and direct-sum relationship. Compare with the generated ClearSpeak transcript and the two recorded contextual samples. |
| c04–c07 — Vertical bars | Choose Actual · literal to hear explicit glyph and letter-case names, then compare contextual generation at different context scopes. The source expression stays identical while its meaning changes. |
| c08–c10 — Quantifiers and nested fractions | Compare literal reading and structural speech to see how quantifier order and fraction boundaries affect comprehension. |
| c11 — JavaScript deduplication | Compare speaking punctuation with an explanation of the array's resulting values and first-occurrence order. |
| c13–c22 — Set distributivity | Explore different presentations of a related mathematical argument. |

Reference readings are authored candidates. Choosing an **Actual** approach displays the recorded benchmark output, including unsupported and failed attempts. The summary table reports completed outputs, word counts and elapsed times.

## Reproduction-specific demonstrations

- [MathML author intent comparison](../reproductions/mathml-intent/index.html) displays the same formula with different semantic annotations and the actual MathCAT/SRE transcripts.
- [ClearSpeak listening preparation](../reproductions/clearspeak-evaluation/index.html) compares recorded structural speech styles at a fixed voice.
- [Same-transcript listening preparation](../reproductions/roychowdhury-listening/index.html) compares local voices on identical candidate transcripts.
- [MathReader](../reproductions/mathreader/README.md) includes three playable samples derived from model-generated formula transcripts, including a wrong interpretation.

## Audio

Select a local-service browser voice and press **Play**. The available voices depend on the operating system and browser. Case c01 also offers [pregenerated English and German samples](audio/README.md) when its contextual reference is selected.

## Files and regeneration

- [Glossary](glossary.html) explains the main narration and evaluation terms.
- `data.js` bundles the [corpus](../corpus/README.md), [benchmark results](../benchmarks/README.md) and audio manifest.
- `demo.js` implements selection, rendering and browser speech controls.
- `index.html` and `style.css` provide the static interface.

After changing corpus or results, run `make demo` from the repository root. Run `make check` to validate the data and JavaScript.

[Back to project overview](../README.md)

🤖 AI author: Codex (OpenAI).
