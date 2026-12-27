# Formula-Speech

🤖 AI author: Codex (OpenAI).

Status: planned, paper and upstream README inspected 2026-12-27. [IJCAI 2026, 7301–7309](https://ijcai.org/proceedings/2026/0812.pdf); [source](https://github.com/ai4ed/FormulaSpeech).

Objective: contrast end-to-end speech output against text-first interpretable verbalization. README instructs installing requirements and configuring `configs/paths.py` (GLM-4-Voice 9B, LoRA checkpoint, decoder, ASR and optional quality model), then `python inference/inference.py`. Batch example specifies CUDA. Pin repo and all model revisions and verify weight licensing before trying inference. The authors used a 64-A100 cluster for training; local Apple Silicon feasibility was not tested. German is outside reported EN/ZH evaluation. Training and inference were timeboxed and not run in this first iteration.
