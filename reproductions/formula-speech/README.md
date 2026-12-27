# Formula-Speech

Formula-Speech improves scientific formula speech through training a speech-language model. It provides a comparison for the project's explicit-transcript approach, in which mathematical meaning can be reviewed before synthesis.

**Status:** literature and upstream documentation reviewed; inference and training planned.

## Source

Li et al., *Improving Scientific Formula Verbalization in Large Speech Language Models for Accessible Learning* (2026), [IJCAI proceedings, pp. 7301–7309](https://ijcai.org/proceedings/2026/0812.pdf). [Upstream source](https://github.com/ai4ed/FormulaSpeech). Consulted 27 December 2026.

The reported evaluation covers English and Chinese. The training setup used a 64-A100 cluster; Apple Silicon inference feasibility and German performance remain untested.

## Proposed reproduction

The upstream README describes installing requirements, configuring `configs/paths.py` for GLM-4-Voice 9B, a LoRA checkpoint, decoder, ASR and an optional quality model, then executing:

```sh
python inference/inference.py
```

This is an upstream entry point, pending local environment setup. Before running, pin the repository and model revisions, verify weight licenses and establish a feasible execution configuration. The documented batch example specifies CUDA.

Compare reproduced audio with the [bilingual corpus](../../corpus/README.md) and [recorded explicit transcripts](../../benchmarks/README.md), separating claim preservation, speech quality and timing. Training and inference were timeboxed out of the first iteration.

Bibliography: `li2026formulaspeech` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)

🤖 AI author: Codex (OpenAI).
