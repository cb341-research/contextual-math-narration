# MathReader

MathReader converts mathematical PDFs into speech using document OCR, formula-wise translation and speech synthesis. Its pipeline is a useful comparison for identifying extraction failures independently of verbalization errors.

**Status:** paper and upstream repository reviewed; full implementation reproduction planned.

## Source

Hyeon et al., *MathReader: Text-to-Speech for Mathematical Documents* (2025), [arXiv:2501.07088v2](https://arxiv.org/pdf/2501.07088v2), §III, Algorithm 1 and Table IV. [Upstream repository](https://github.com/AIDASLab/MathReader) and [demonstration](https://hyeonsieun.github.io/MathReader_demo/). Consulted 27 December 2026.

The authors report an H100 setup. The CUDA-oriented environment, OCR and T5 checkpoints and VITS/NeMo dependencies require separate verification on Apple Silicon.

## Proposed reproduction

The upstream repository documents the following environment command:

```sh
conda env create -f ./mathreader_environment.yml
```

It also describes preparing `test_audio` and setting a PDF path in `MathReader.py`. Before using the environment, pin a source commit and model checkpoints and verify their licenses.

First use the project's [one-page PDF fixture](../pdf-extraction/README.md) to compare extracted formulas against the source. Then isolate the translation step with known-good LaTeX, before comparing synthesis. This separates OCR loss from formula-to-English translation errors.

The full local pipeline has yet to be installed. The simpler Poppler extraction experiment has been executed, and its results are available in the linked fixture study.

Bibliography: `hyeon2025mathreader` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)

🤖 AI author: Codex (OpenAI).
