# First iteration protocol

🤖 AI author: Codex (OpenAI). Project objective and constraints supplied by Dani Bengl.

## Experimental units

Each case supplies a source string, a language, a preceding-context condition, and candidate spoken reference readings. Run deterministic methods and available local providers on the same source string. Hold references, expected claims, failure descriptions and machine-readable definitions out of provider inputs unless explicitly testing an oracle. Distinguish content in earlier definitions from immediately preceding prose. Preserve ambiguity when context is insufficient. No later document segments.

## Independent stages

```mermaid
flowchart LR
  A[Document or source fragment] --> B[Extraction]
  B --> C[Context window]
  C --> D[Swappable verbalizer]
  D --> E[Explicit transcript and uncertainty]
  E --> F[Local speech provider]
  F --> G[Audio]
```

Record extraction failures separately, including missing scripts, mathematical symbols and reading order. Refer back to original document locations. Audio is regenerated from the explicit transcript, making verbalization errors inspectable.

## Evaluation

- Claim preservation: manually compare hypotheses, assertions, quantifier scope, conditions and proof dependencies. Mark each expected element as preserved, omitted, distorted or unresolved. Record any newly invented claim.
- Context use: compare matched inputs with no context, immediately preceding text, prior definitions and all available preceding text. Document whether ambiguity is resolved correctly.
- Intelligibility: a listener reconstructs a claim after hearing the recording once and can request a repeat. Record comprehension and listener comments separately from transcript assessment. Independent human listening is pending.
- Word count and elapsed wall time: measure per produced transcript. Report failures and coverage alongside means. Whole audio generation and initial playback latency are distinct. Record process environment and engine startup assumptions. Small timings are exploratory single-run observations.
- Pair equivalent proof presentations and judge whether the conclusion and inference structure survive.
- English and German: score independently. Authored translations use Swiss High German.
- Automated checks are narrow failure detectors. Human review remains required for general semantic accuracy.

## Integration gate

Proceed with a Zotero transcript-first experiment only after inspecting the existing reader and competing plugin implementations, confirming permissible API reuse, and identifying a reliable extraction boundary. Local speech providers must accept explicit transcripts, allow cancellation and respect user-selected language. Cache identity should include source, preceding context, provider/model version, voice, rate and normalization settings.
