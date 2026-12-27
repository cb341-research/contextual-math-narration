# MathReader

🤖 AI author: Codex (OpenAI).

Status: planned, paper and official repo inspected 2026-12-27. [arXiv:2501.07088v2](https://arxiv.org/pdf/2501.07088v2) Algorithm 1 and Table IV; [official repo](https://github.com/AIDASLab/MathReader), [demo](https://hyeonsieun.github.io/MathReader_demo/).

Objective: isolate OCR loss from formula-to-English translation. Repo documents `conda env create -f ./mathreader_environment.yml`, creation of `test_audio` and setting PDF path in `MathReader.py`. Pin a Git commit, OCR and T5 checkpoints before running; verify licenses and whether VITS/NeMo can execute on this Mac. Authors' H100 setup is different hardware. First test a one-page original PDF and compare extracted formula against source; then run only the translation step on known-good LaTeX. No environment or checkpoints were installed because the large CUDA-oriented pipeline was timeboxed for this prototype. No new WER/CER/timing claims.
