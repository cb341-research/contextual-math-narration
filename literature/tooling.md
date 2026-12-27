# Tooling and Zotero

🤖 AI author: Codex (OpenAI), 27 December 2026.

## Software and model citations

The [project BibTeX bibliography](../references.bib) includes the following software and model artifacts. Consulted versions, executed configurations and runtime compatibility are distinguished in the linked study notes.

| Software or model | BibTeX key | Version or artifact examined |
| --- | --- | --- |
| [Speech Rule Engine](../reproductions/speech-rule-engine/README.md) | `sre416` | Executed 4.1.6 |
| [MathJax](../reproductions/speech-rule-engine/README.md) | `mathjax322` | Executed 3.2.2 |
| [MathCAT](../reproductions/mathml-intent/README.md) | `mathcat072` | Executed Rust crate 0.7.2 |
| [MathReader checkpoint](../reproductions/mathreader/README.md) | `mathreader_t5_checkpoint` | Executed model revision 49d71c2d |
| [Formula-Speech code](../reproductions/formula-speech/README.md) | `formulaspeech_source` | Executed token and WER functions at 8d6d9aac |
| [pylatexenc](../reproductions/carmen/README.md) | `faist2021pylatexenc` | Executed v2.10 |
| [MathAlign evaluator](../reproductions/mathalign/README.md) | `automates2020evaluator` | Executed scorer at 8de5be30 |
| [Read-Aloud Math dataset](../reproductions/read-aloud-math/README.md) | `volbach2026corpus` | Reaggregated export at 6a95064b |
| [Typst](https://github.com/typst/typst) | `typst0150` | Executed 0.15.0 |
| [Poppler](https://poppler.freedesktop.org/) | `poppler26020` | Executed 26.02.0 |
| [Ollama](../reproductions/ollama-qwen3/README.md) | `ollama04014` | Executed 0.40.14 |
| [Qwen3-4B](https://ollama.com/library/qwen3:4b) | `qwen2025qwen3_4b` | Executed Q4_K_M, digest 359d7dd4bcda |
| [TTS for Math](../reproductions/tts-for-math/README.md) | `ievlev2026ttsformath` | v0.2.13, lexical tier executed |
| Zotero | `zotero10011` | Installed 10.0.11 |
| Kokoro-82M | `kokoro82m2025` | Consulted model v1.0 |
| Kokoro Reader | `kokororeader` | Consulted repository, revision unverified |
| Zotero-OpenReader | `zoteroopenreader` | Consulted repository, revision unverified |

The [Qwen3 announcement](https://qwenlm.github.io/blog/qwen3/) documents the model family. The official Ollama model listing confirms Q4_K_M and the digest prefix recorded locally. The [Ollama source](https://github.com/ollama/ollama) identifies the runtime; the installed version and request parameters are in the experimental records.

## Official functionality and interfaces

Local `/usr/libexec/PlistBuddy -c 'Print CFBundleShortVersionString' /Applications/Zotero.app/Contents/Info.plist` returned **10.0.11**. [Official changelog](https://www.zotero.org/support/changelog) lists Zotero 11.0 (21 Dec 2026). The [Zotero 9 announcement](https://www.zotero.org/blog/page/2/) describes Read Aloud on PDF, EPUB and snapshots, navigation and annotations. [Zotero 10 announcement, Smarter Read Aloud](https://www.zotero.org/blog/category/news/page/2/) explicitly says equations, tables and figures are skipped by layout analysis. [Privacy policy](https://www.zotero.org/support/privacy) states Standard voices process text on Zotero servers, Premium uses external providers. Local use needs an explicit local provider. Use the [plugin development docs](https://www.zotero.org/support/dev/client_coding/plugin_development) and an isolated dev profile. No live compatibility test yet.

[SRE repository](https://github.com/Speech-Rule-Engine/speech-rule-engine) and [locale docs](https://speech-rule-engine.github.io/sre-l10n/yaml.html) document math-specific structural rules, browser/Node and German localization. Verify individual domain/locale combinations; [MathJax generator](https://mathjax.github.io/MathJax-demos-web/speech-generator/convert-with-speech.html).

## Kokoro

[Kokoro-82M v1.0](https://huggingface.co/hexgrad/Kokoro-82M) released 27 Jan 2025, Apache-2.0 weights, official checkpoint SHA256 prefix 496dba11. Its [voice catalogue](https://huggingface.co/hexgrad/Kokoro-82M/blob/c3327e9/VOICES.md) and [Kokoro.js](https://github.com/hexgrad/kokoro/blob/main/kokoro.js/README.md) have English; stock model catalogue has no German. [German PR #317](https://github.com/hexgrad/kokoro/pull/317) describes plumbing/voice stubs with external compatible trained checkpoints required. Use validated separate German provider, e.g. installed local system voice for early tests. Stock Kokoro and German community models untested by this agent.

[Kokoro Reader](https://github.com/dcy456/kokoro-reader), AGPL-3.0, documents in-Zotero ONNX/WebAssembly inference, English voices, worker pool, sentence prefetch and audio caching; continuous reading depends on private `_internalReader._loadSDT()`. Source revision and compatibility untested.

[Zotero-TTS is now Zotero-OpenReader](https://github.com/xujialiu/Zotero-OpenReader), AGPL-3.0, declares Zotero 10.x, supports local Kokoro-FastAPI plus other providers, cache, playback, prefetch and highlighting. [Engineering notes](https://github.com/xujialiu/Zotero-OpenReader/blob/main/notes/NOTES.md) document its reliance on patched private reader hooks and cross-compartment bridge. Test compatibility on 10.0.11/11 before adopting.

## Important overlapping plugin — TTS for Math

Pavel Ievlev, [TTS for Math v0.2.13](https://github.com/ievlevpn/zotero-tts-for-math/releases/tag/v0.2.13), MIT, published 26 Dec 2026, source tag tree sha b291959b9411416c6cc3bc4b2e3735a89114ca34. Initial web/raw URL access failed; GitHub connector recovered exact pinned source and metadata. Repo created 22 Dec. [README](https://github.com/ievlevpn/zotero-tts-for-math/blob/v0.2.13/README.md) documents local lexicon and batched vision crops, optional Ollama, cloud CLI/API providers, editable transcripts, cache, prefetch and native Read Aloud/OpenReader integration. [Manifest](https://github.com/ievlevpn/zotero-tts-for-math/blob/v0.2.13/manifest.json) declares version 0.2.13 and compatible ceiling 11.*; README claims tests on Zotero 7, 8 and 11 beta.

[styles.js](https://github.com/ievlevpn/zotero-tts-for-math/blob/v0.2.13/styles.js) provides natural, literal, intuitive, brief and custom prompts. Natural specifies quantifier/negation preservation; intuitive/brief permit summary. [formulas.js](https://github.com/ievlevpn/zotero-tts-for-math/blob/v0.2.13/formulas.js#L1084) uses preceding and following context around each expression (default inline radius 36); [bootstrap.js](https://github.com/ievlevpn/zotero-tts-for-math/blob/v0.2.13/bootstrap.js#L919) constructs a document notation list heuristically or by optional LLM. [cache.js](https://github.com/ievlevpn/zotero-tts-for-math/blob/v0.2.13/cache.js) and style code use PDF/style cache buckets; README specifies cached output is shared across model switches.

[Local lexical-tier reproduction](../reproductions/tts-for-math/README.md) actually runs unchanged upstream lexicon on 11 authored cases (EN/DE). Five EN rows provide speech text; six are deferred to vision. DE rows all defer; identical prime contexts produce identical output for derivative/second-map meanings. Full plugin quality and compatibility remain untested.

🤖 Integration decision: evaluate this existing MIT plugin before building a new runtime. Possible project contributions include prefix-only interpretation, definition scope and conflict handling, proof-state narration, bilingual claim preservation tests, model+context+prompt-keyed experiment cache. Retain user agency over local/cloud provider selection. No independent live execution result for OpenReader or the vision tier.
