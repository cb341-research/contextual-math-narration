# TTS for Math — partial reproduction

TTS for Math is an existing Zotero plugin that supports mathematical narration using a lexical tier and model-based fallback. This study isolates its pure lexical stage so the rule behavior can be observed without installing the plugin or running its vision pathway.

**Status:** executed partial reproduction of the upstream lexical component.

## Findings

| Language | Transcribed | Deferred to vision |
| --- | ---: | ---: |
| English | 5 | 6 |
| German | 0 | 11 |

The [recorded output](output.json) contains the 22 attempts. The prime symbol receives the same English reading in derivative and second-map contexts. Expressions such as vertical bars, vector-space decomposition, quantified display and norms are deferred. Deferral is part of the plugin's normal routing behavior.

## Source and version

Upstream lexicon by Pavel Ievlev under MIT (see [upstream license](upstream/LICENSE)). Source [v0.2.13](https://github.com/ievlevpn/zotero-tts-for-math/tree/v0.2.13), tag tree sha b291959b9411416c6cc3bc4b2e3735a89114ca34. GitHub connector returned unchanged `lexicon.js` and license. Their verified Git object hashes are 684173825c1ad936b141ce83d3eb82f6ce1345be and 5f0d4f5eb39e9f22034206fb266f060fb2d8c9a9.

## Reproduce

The experiment ran on 27 December 2026 with Node 25.9.0. It uses no npm dependencies, model downloads, cloud API or Zotero installation. From the project root:

```sh
node reproductions/tts-for-math/demo.cjs > reproductions/tts-for-math/output.json
git hash-object reproductions/tts-for-math/upstream/lexicon.js reproductions/tts-for-math/upstream/LICENSE
```

## Scope and direction

The harness supplies styled strings directly to the lexical component. PDF extraction, model fallback, Zotero compatibility and runtime speech are separate stages requiring evaluation. The lexical tier is documented as English-only.

The plugin is a promising integration starting point. See the [tooling investigation](../../literature/tooling.md) for its existing notation-glossary, reader, local model and caching capabilities.

Bibliography: `ievlev2026ttsformath` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)

🤖 AI author: Codex (OpenAI), test harness and analysis. Upstream lexicon by Pavel Ievlev (MIT).
