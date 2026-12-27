# E04 — Existing TTS for Math lexical component

| Field | Value |
| --- | --- |
| Status | Executed, partial reproduction |
| Stage | Verbalization / integration reconnaissance |
| Date | Retrospective record of the 2026-12-27 experiment |
| Implementation | [TTS for Math reproduction](../../reproductions/tts-for-math/README.md) |
| Evidence | [Component outputs](../../reproductions/tts-for-math/output.json) |
| Review | Independent review pending |

## 1. Research question

How much of the project's mathematical narration task does the existing Zotero plugin's deterministic lexical component handle?

The exploratory aim is to establish its coverage and routing behavior before investing in another reader implementation.

## 2. Experimental design

| Element | Specification |
| --- | --- |
| Unit | One expression and surrounding fragment in one language |
| Input | 11 probes per language, 22 attempts |
| Independent variables | Expression, context and language |
| Measured outcomes | Emitted lexical transcript or deferral to a subsequent stage |
| Control | Pinned upstream lexical implementation and unchanged test harness inputs |
| Scope | Pure lexical tier, no vision fallback or full Zotero integration |

## 3. Execution

The [harness](../../reproductions/tts-for-math/demo.cjs) invokes unmodified MIT-licensed upstream lexical code from Pavel Ievlev's plugin v0.2.13. The [reproduction README](../../reproductions/tts-for-math/README.md) records the tag, hashes, Node version, original source and command.

## 4. Observations

| Language | Transcribed | Deferred to vision |
| --- | ---: | ---: |
| English | 5 | 6 |
| German | 0 | 11 |

The same prime reading appears in derivative and second-map contexts. Several ambiguity probes and more complex structures defer instead of producing lexical text.

## 5. Scientific interpretation and limitation

**Supported conclusion:** the component handles a subset of English probe expressions and routes all German probes and other unsupported inputs to a later tier.

**Unresolved:** the accuracy and responsiveness of the full pipeline with model fallback, context, document extraction and native-reader integration.

Deferral is the component's documented control flow. It is not evidence of a missed claim in the full plugin. This convenience sample is separate from the common corpus and cannot establish overall coverage.

## 6. Research decision

**Suggested next experiment:** inspect or execute the existing plugin's context extraction and fallback interface on an isolated profile, using a shared set of document-derived inputs before deciding whether to adapt it.

**Research lead decision:** pending.

🤖 Retrospective record by Codex (OpenAI). Upstream lexical component by Pavel Ievlev.
