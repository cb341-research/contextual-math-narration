# MathReader

🤖 AI author: Codex (OpenAI), 27 December 2026. Upstream system by Hyeon, Jung, Kim, Ryu and Do.

**Status: executed partial reproduction using the actual pinned upstream MathReader source functions and published fine-tuned T5 checkpoint.** The local experiment also includes three playable macOS speech samples of the model's actual candidates. The upstream Nougat OCR and NVIDIA NeMo VITS waveform model were not run.

## Source and provenance

Hyeon et al., *MathReader: Text-to-Speech for Mathematical Documents* (2025), [arXiv:2501.07088v2](https://arxiv.org/pdf/2501.07088v2), PDF pp. 3–4, §III C–E, Algorithm 1 and Tables III–IV. [Upstream source at commit `1faeb6d`](https://github.com/AIDASLab/MathReader/tree/1faeb6ddde2d2eccd05a78ffbec8fafc054169b6), [demonstration](https://hyeonsieun.github.io/MathReader_demo/).

[Provenance manifest](provenance.json) records the exact code commit, source hashes and model files. GitHub API reports no repository license and the pinned tree has no license file. [The published T5 model card](https://huggingface.co/Hyeonsieun/GTtoNT_addmoretoken_ver2/tree/49d71c2d8c7649b17e2f5afcbd3bdd5360ce8b2f) has an unspecified license field. Code and weights were downloaded for this local research experiment only and are not included in the project. The model is 60.6 million parameters, with a 242,609,192-byte safetensors file (SHA-256 verified).

Upstream `MathReader.py` selects a CUDA device if available and otherwise CPU. Its published environment pins Linux/CUDA packages, Nougat 0.1.17, NeMo 1.23.0, PyTorch 2.4.0 and transformers 4.38.2. We used matching PyTorch and transformers with SentencePiece 0.2.0. The actual 24 installed Python packages are recorded in `requirements.lock`. CPU test hardware was Apple M1 Pro, 32 GB unified memory, macOS 26.6.2, Python 3.10.20, two Torch threads.

## Reproduce locally

From the project root, download the pinned upstream source to a separate temporary directory (no upstream source is vendored):

```sh
mkdir -p /tmp/mathreader-repro
curl -fsSL https://raw.githubusercontent.com/AIDASLab/MathReader/1faeb6ddde2d2eccd05a78ffbec8fafc054169b6/MathReader.py -o /tmp/mathreader-repro/MathReader.py
python3 reproductions/mathreader/run.py --source /tmp/mathreader-repro/MathReader.py --cases c01 c04 c06 c08 c10 --output /tmp/mathreader-repro/split-results.json
```

The dependency-free run checks authentic upstream delimiter splitting, chunking and T5 special-token postprocessing. For full local **formula translation** with the actual model, set up the pinned Python dependencies and download the exact model revision, which is around 243 MB. Public model downloads require network access. Subsequent inference uses local files and offline mode.

```sh
uv venv --python 3.10 /tmp/mathreader-repro/venv
uv pip install --python /tmp/mathreader-repro/venv/bin/python -r reproductions/mathreader/requirements.lock
python3 reproductions/mathreader/fetch_model.py /tmp/mathreader-repro/model
HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 HF_HOME=/tmp/mathreader-repro/cache \
  /tmp/mathreader-repro/venv/bin/python reproductions/mathreader/run.py \
  --source /tmp/mathreader-repro/MathReader.py --model-dir /tmp/mathreader-repro/model \
  --output /tmp/mathreader-repro/results.json
```

`run.py` verifies the pinned source hash and isolates the upstream pure functions `extract_text_and_latex`, `T5_inference`, `postprocessing_T5`, `process_latex_in_list` and `split_sentence_into_chunks`, plus their regex. The upstream whole-file entrypoint would immediately initialize OCR/TTS and run a hard-coded PDF path. Isolating only those functions avoids unrelated imports and side effects, and preserves the upstream formula-translation call: a fixed English instruction, 325 input/output token limits, five-beam generation and the original special-token postprocessor. Known LaTeX is wrapped in a Nougat-like MMD fixture so extraction correctness and T5 mistakes can be distinguished. The full result includes exact input, split segments, decoded special tokens, postprocessed segments, chunks and invocation timings.

## Actual outcomes

[Recorded T5 results](results.json) cover 13 English translations across nine shared cases, including four identical `|A|=3` expressions in both no-context and prior-context documents. All 13 calls emitted nonempty formula candidates. Setup took 438 ms, and median formula generation 220 ms (range 209–688 ms) in one run. These are verbalization times, not complete PDF reading or speech playback latency.

| Case | Exact model formula transcript | Interpretation |
| --- | --- | --- |
| c01 projection | V equals the kernel of T direct sum the image of T. | Preserves kernel, image and direct sum. Prior projection terminology does not enter the formula prompt. |
| c03 rank-nullity | Dimension of V equals dimension of the kernel of T plus dimension of the image of T. | Good formula-level rendering. |
| c04 cardinality, c05 determinant, c06 absolute value, c07 ambiguous | Absolute value of A equals 3. | All eight rows identical regardless of preceding definitions. Only c06 supports this reading. |
| c08 quantified statement | For all x in the set of real numbers, there exists y in the set of real numbers such that y is greater than x. | Preserves quantifier order and domains. |
| c10 nested fraction | f of x equals one over one plus x over two. | Ambiguous fraction scope, compared with explicit numerator/denominator text. |
| c12 implication | n belongs to 4 the set of integers implies n belongs to 2 the set of integers. | Preserves arrow direction but multiplication/sets-of-multiples are verbally awkward. |

This is direct evidence that a small fine-tuned formula model can produce strong structural and sometimes semantic narration at low CPU latency, but the implemented formula-only interface precludes prior-definition resolution. Passing preceding prose into MMD affects text surrounding a translation, not that translation's T5 input. German translation is not implemented by the fixed-English model instructions and was not claimed or evaluated.

The [split-only run](split-results.json) and [edge probes in the full run](results.json) show that single-line `\(...\)` and `\[...\]` are recognized by the upstream regex, but multiline display, `$...$`, and `equation` environment probes are not. Missing `<pad>` or `</s>` delimiters in artificial postprocessing inputs cause character truncation. The ten-word chunker can split a quantifier's witness at a natural-language dependency boundary. These probe results characterize the provided wrapper; they do not measure typical Nougat output quality.

## Local audio substitution

Three actual T5 translations are rendered using the local macOS Daniel voice at 175 wpm: [c01 projection](audio/c01-en-mathreader-t5.m4a), [c04 incorrect absolute-value reading](audio/c04-en-mathreader-t5.m4a), [c10 nested fraction](audio/c10-en-mathreader-t5.m4a). They retain the original model errors rather than correcting them before speech. [Audio manifest](audio/manifest.json) records nonzero durations, synthesis times and hashes.

```sh
python3 reproductions/mathreader/generate_audio.py --results reproductions/mathreader/results.json --output-dir /tmp/mathreader-repro/audio
```

`ffmpeg`/`ffprobe` and native macOS speech-service access are needed. The local speech substitute took about 0.81–0.87 s per sample, producing 2.27–3.27 s of audio. It is an executed conceptual local substitute for the upstream VITS stage. Native speech does not repair a wrongly resolved formula. No human listening or ASR scoring is claimed. See the separate [PDF extraction experiment](../pdf-extraction/README.md) for real PDF text extraction behavior. The original CUDA H100 page-time results were not reproduced.

Bibliography: `hyeon2025mathreader`, `mathreader_t5_checkpoint` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)
