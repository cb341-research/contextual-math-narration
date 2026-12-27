# Formula-Speech

🤖 AI author: Codex (OpenAI), 27 December 2026. Upstream system by Li et al.

**Status: executed partial reproduction of the pinned upstream interleaved audio/text token demultiplexer and WER metric.** This experiment uses actual upstream function bodies on controlled synthetic inputs and the project's real transcript candidates. The GLM-4-Voice 9B model, LoRA weights, token-to-audio decoder, training and ASR pipeline were not run.

## Source and practical feasibility

Li et al., *Improving Scientific Formula Verbalization in Large Speech Language Models for Accessible Learning* (2026), [IJCAI proceedings pp. 7301–7309](https://ijcai.org/proceedings/2026/0812.pdf), §3–5.1, Fig. 2 and Tables 1–3. [Upstream source commit `8d6d9aa`](https://github.com/ai4ed/FormulaSpeech/tree/8d6d9aac1f1f3990de46b2d918b3c25430f27931). GitHub API reports no repository license and there is no license file in the pinned tree. The code was inspected locally and isolated functions executed without redistribution.

The [provenance manifest](provenance.json) records repository/source hashes, model revisions and dataset metadata. The current public GLM-4-Voice-9B weights total 19.09 GB, decoder 527 MB and tokenizer 1.46 GB. The provided LoRA is 44.58 MB and its configuration leaves base revision unset. The upstream `FormulaSpeechInference` uses BF16, `device_map='auto'` and defaults to CUDA. `requirements.txt` includes CUDA-oriented vLLM plus inference, training and audio dependencies. The model cards have no `license` metadata field but the pinned GLM model files include a [custom GLM-4-Voice License](https://huggingface.co/zai-org/glm-4-voice-9b/blob/352e5a64063448d5e46394753fb65bf1dbab975b/LICENSE), including research-use and commercial-registration provisions. The dataset [Stephen-Lee/FormulaSpeech_datasets](https://huggingface.co/datasets/Stephen-Lee/FormulaSpeech_datasets) API identifies Apache-2.0 at revision `e31c6c4bde423472eca320316f82342e64204dfe`; the formula JSONL is 22.27 MB and its audio archive is 2.58 GB. Neither model weights nor datasets were downloaded in this bounded test.

The published system covers Chinese and English, with training on a 64-A100 cluster. The upstream Chinese ASR function uses FunASR/Paraformer; the English ASR function calls OpenAI through an external client. No external model request or document transfer was made. German ASR is unsupported by the upstream dispatch (`transcribe_audio` raises for other languages).

## Run the executed subset

From the project root, fetch the two small pinned upstream files into a temporary folder:

```sh
mkdir -p /tmp/formulaspeech-repro/{inference,evaluation}
curl -fsSL https://raw.githubusercontent.com/ai4ed/FormulaSpeech/8d6d9aac1f1f3990de46b2d918b3c25430f27931/inference/inference.py -o /tmp/formulaspeech-repro/inference/inference.py
curl -fsSL https://raw.githubusercontent.com/ai4ed/FormulaSpeech/8d6d9aac1f1f3990de46b2d918b3c25430f27931/evaluation/utils.py -o /tmp/formulaspeech-repro/evaluation/utils.py
python3 reproductions/formula-speech/run.py --source-root /tmp/formulaspeech-repro --output /tmp/formulaspeech-repro/results.json
```

The script checks pinned source hashes. It evaluates `FormulaSpeechInference.extract_audio_tokens`, `normalize_text`, `compute_wer` and `_levenshtein_distance` from the source AST without loading the inference class, dependencies or network services. Python 3.9.6 standard library was sufficient. The [results file](results.json) records corpus and baseline hashes, raw synthetic interleaved strings, separated text/tokens, timings, transcript-pair inputs and metric outputs.

## Findings

- **Demultiplexing**: 20 synthetic streams (ten cases, EN and DE) were constructed from authored reference transcripts plus two invented valid-format audio-token markers. All 20 preserve both audio token order and spelling, but all 20 lose word boundaries in the extracted text. This is a property of the actual upstream `extract_audio_tokens`, which removes ASCII spaces from its `clean_text`. Synthetic token IDs were never decoded into audio. The result identifies a specific inspectability concern for whitespace-separated languages, not an observed model-generation or speech-quality failure.
- **WER on real candidate/reference pairs**: 100 direct transcript comparisons use the project's literal, SRE and contextual provider outputs against authored contextual references. These are lexical distances between text candidates, not measured ASR output, semantic accuracy or human ratings. German strings were deliberately routed through the non-Chinese word-normalization path to test its mechanics, outside the upstream ASR language support.

| Metric probe | Actual upstream WER | Observation |
| --- | ---: | --- |
| `\|A\| = 3` versus `A = 3` | 0.000 | Punctuation removal discards the semantic bars. |
| `There does not exist a largest real number.` versus sentence without `not` | 0.125 | A truth-condition reversal is one token error. |
| `The cardinality of A is equal to three.` versus `A contains three elements.` | 0.875 | A faithful paraphrase has very high lexical distance. |
| `three` versus `three extra extra extra extra` | 1.000 | Upstream function caps WER at 1, discarding magnitude of insertion-heavy errors. |
| `\|A\| ist 3` versus `A ist 3` | 0.000 | German mechanical probe has the same punctuation loss. |

🤖 This component-level experiment supports retaining explicit mathematical claims and symbol scopes separately from audio and textual-nearness scores. It does not reproduce the paper's reported speech-generation performance, human ratings, Chinese ASR, BLEU/NMOS results or reinforcement-learning training. A full local model execution requires an independently validated Apple Silicon-compatible token generation and decoder stack, sufficient memory/storage, and source/weight use terms review. Existing corpus [speech samples](../../demos/audio/manifest.json) are generated by another local workflow and do not stand in for Formula-Speech audio.

Bibliography: `li2026formulaspeech`, `formulaspeech_source` in [references.bib](../../references.bib).

[Back to reproduction studies](../README.md)
