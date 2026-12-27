# Milestone 1 review provenance

🤖 Codex (OpenAI), AI author and reviewer. Research direction: Dani Bengl. 27 December 2026.

## Evidence boundary

The review uses initial and follow-up evidence at Git commit `fc01ba8bbeada4e7bcde42e9c90d2543fcd32310`. The [review JSON](../reports/milestone-1/review.json) records the exact file hashes and experiment-specific evidence references. Existing agent model identifiers were unavailable. No private reasoning is recorded.

## Actual delegated review assignments

Three existing agents were asked to independently review the existing repository. They made no repository edits.

### Benchmark reviewer

> For the milestone review, independently audit the existing benchmark and executed reproduction evidence. Read current committed files, identify what is established quantitatively, limitations, and 3 prioritized next experiments for a real contextual math reader. Return concise evidence with file paths/metrics, no edits.

Reported the 272 attempts, 224 emitted, 40 unsupported and eight errors, with 88 of 132 contextual rows using fallback (54 literal, 34 structural). Among 44 prior-context rows, 28 use fallback. Lexical probes improve from 10/13 through 12/13 to 13/13 in both languages, but the authored development corpus cannot estimate held-out claim accuracy. Verified the actual upstream T5, MathCAT/SRE, scorer and normalization component results, and the distinction between 16 failed local-model outputs and unknown underlying model ability. Recommended independent bilingual semantic evaluation, paired extraction plus reader adapter tests, and randomized listening/playback measurement. Independently ran `make check` and checked corpus hashes.

### Corpus reviewer

> For the milestone review, independently review the corpus, claim preservation, proof scope and listening studies. Identify validated findings, unresolved questions and the strongest next practical tests towards a real contextual math reader. Return concise evidence with paths and metrics, no edits.

Reported that the ten related proof variants are not independent examples, and all 60 common contextual proof-group attempts use fallback. Identified shortcomings in SRE grouping/meaning and German output; checked the actual Lean state and scope results and zero-participant listening instruments. Executed five targeted English counterexamples against the deterministic provider, identifying unsupported determinant, projection and subspace meanings, shadowed code semantics and a conservative missed rebinding.

The follow-up prompt was:

> Please provide exact input cases, contexts, language, method calls and observed transcripts from your fresh adversarial probes, plus executable command or minimal Python snippet to reproduce them. No repository edits.

The reviewer supplied the exact inputs and outputs, reproduced by the parent in [milestone-review.py](../scripts/milestone-review.py). The exact case data, context, decision, observed transcript and intended behavior are in [review.json](../reports/milestone-1/review.json). These are five exploratory targeted examples executed during review; they have no representative held-out sampling claim.

### Literature and tooling reviewer

> For the milestone review, independently audit literature/tooling and Zotero evidence, prioritizing software implementation implications. Identify reusable components, evidence gaps, and recommend a small next milestone with explicit exit checks grounded in current evidence. Return concise findings with files and limitations, no edits.

Confirmed that verified bibliographic API integration cannot establish reader selection, playback, private hook or cache behavior. Identified existing MIT TTS for Math, MathCAT author intent and SRE preferences as candidates for integration; highlighted German concept translation, Kokoro stock-language limits, PDF loss and unreliable local LLM output. Recommended isolated Zotero 10.0.11 transcript-first feasibility testing on synthetic and authorized passages, source-preserving deferral, editable transcript, local bilingual playback, cache invalidation and latency measurements.

## Review artifact generation

- The parent created a reproducible [review builder](../scripts/milestone-review.py) and recomputed coverage, probe counts, component results and literature inventory from the pinned Git evidence. The builder checks the deterministic provider source before executing the five audit probes.
- Report and walkthrough slides are compiled with Typst. The final pages and slides are rendered locally for visual inspection.
- The user requested a more direct, guided, visual presentation. The revised nine-slide deck follows the ambiguous bar expression, the actual context comparison, benchmark coverage, a symbol-binding failure, extraction loss, reusable components, two real audio clips, a proposed interface and next-milestone decision. The detailed report remains available for evidence review.
- [Video builder](../scripts/milestone-video.py) synthesizes review commentary using macOS `say`, includes original project c01 EN/DE reference audio, renders slides to PNG, encodes H.264/AAC with ffmpeg, adds the caption track and verifies streams/duration via ffprobe. The [video manifest](../reports/milestone-1/walkthrough-manifest.json) records actual timing and hashes.
- The report's M2 exit checks are proposed engineering and research criteria. The specific zero high-severity unsupported-claim gate refers only to the reviewed fixture.

[Milestone 1 bundle](../reports/milestone-1/README.md) · [Back to provenance](README.md)
