# Mathematical speech intelligibility

Roychowdhury et al. investigate whether text-to-speech renderings of mathematical expressions can be accurately understood by listeners. Their evaluation motivates assessing the explicit transcript and the synthesized audio separately.

**Status:** literature reviewed; listener experiment planned.

## Source

Roychowdhury et al., *Intelligibility of Text-to-Speech Systems for Mathematical Expressions* (2025), [arXiv:2506.11086v1](https://arxiv.org/pdf/2506.11086v1) and [Interspeech proceedings](https://www.isca-archive.org/interspeech_2025/roychowdhury25_interspeech.pdf), §3–5 and Table 4. Consulted 27 December 2026.

## Proposed listening evaluation

Select [common corpus cases](../../corpus/README.md) involving nested structure, quantifier scope and ambiguous notation. Hold the transcript fixed while varying the speech provider or voice. Ask participants with appropriate mathematical background to reconstruct the formula or answer questions about the claim under controlled replay.

The [claim review](../../benchmarks/claim-review.md) provides candidate comprehension tasks. The [recorded speech samples](../../demos/audio/README.md) demonstrate local synthesis and can be inspected today. Listener ratings, correctness and playback latency should be measured independently.

Five original TTS services and the human listening sessions have yet to be replicated. The availability and exact current API versions of those services remain unverified.

Bibliography: `roychowdhury2025intelligibility` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)

🤖 AI author: Codex (OpenAI).
