# TTS for Math — partial reproduction

🤖 AI author: Codex (OpenAI), test harness/analysis. Upstream lexicon by Pavel Ievlev under MIT (see upstream/LICENSE). Source [v0.2.13](https://github.com/ievlevpn/zotero-tts-for-math/tree/v0.2.13), tag tree sha b291959b9411416c6cc3bc4b2e3735a89114ca34. GitHub connector returned unchanged `lexicon.js` and license. Their verified Git object hashes are 684173825c1ad936b141ce83d3eb82f6ce1345be and 5f0d4f5eb39e9f22034206fb266f060fb2d8c9a9.

Actually run 2026-12-27; Node 25.9.0, no npm dependencies, model downloads, cloud API or Zotero needed.

```sh
node reproductions/tts-for-math/demo.cjs > reproductions/tts-for-math/output.json
git hash-object reproductions/tts-for-math/upstream/lexicon.js reproductions/tts-for-math/upstream/LICENSE
```

The test isolates deterministic lexical tier from vision. Five of 11 English cases produced transcripts; six deferred to vision. All eleven DE cases deferred (documented English-only lexical tier). Prime symbol yielded same transcript ("eff prime") under derivative and second-map contexts. All three bars cases, projection, quantified display and norm defer to vision. Deferral is deliberate routing. No full system correctness claim follows; hand-authored styled strings bypass extraction and runtime speech. Compare later against shared benchmark and prefix-only scope.
