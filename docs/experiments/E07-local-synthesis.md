# E07 — Local synthesis of explicit reference transcripts

| Field | Value |
| --- | --- |
| Status | Executed, audio-generation feasibility probe |
| Stage | Synthesis |
| Date | Retrospective record of the 2026-12-27 experiment |
| Implementation | [Audio generation script](../../scripts/generate-audio.py) |
| Evidence | [Audio samples](../../demos/audio/README.md), [manifest](../../demos/audio/manifest.json) |
| Review | File verification completed; listener evaluation pending |

## 1. Research question

Can explicit English and German reference transcripts be converted to valid local audio files using the installed speech provider?

This is an engineering feasibility question. A subsequent study must evaluate whether people can recover the mathematical claims from the audio.

## 2. Experimental design

| Element | Specification |
| --- | --- |
| Unit | One locale-specific reference transcript rendered with one voice |
| Input | Case c01, contextual reference transcript in English and German |
| Varied input | Language-specific reference text and voice |
| Measured outcomes | File generation success, whole-file generation time, duration, file size |
| Controls | macOS `say`, 175 words/minute, same source mathematical claim |
| Validation | Check that each audio file has a nonzero duration using ffprobe |

Language and voice differ together. This design does not support a controlled comparison of voices or languages.

## 3. Execution

`make audio` invokes the [generator](../../scripts/generate-audio.py). The retained [manifest](../../demos/audio/manifest.json) records exact source transcripts and file measurements. The audio files were verified separately.

## 4. Observations

| Language | Voice | File generation (ms) | Duration (s) |
| --- | --- | ---: | ---: |
| English | Daniel (en-GB) | 850.519 | 4.641587 |
| German | Anna (de-DE) | 1245.974 | 4.664762 |

Both files were generated and have verified positive duration. The audio samples are available in the [demo](../../demos/README.md).

## 5. Scientific interpretation and limitation

**Supported conclusion:** the installed local system produced valid audio files for both reference inputs.

**Unresolved:** mathematical comprehensibility, voice quality, pronunciation reliability, listener preference and first-audible playback latency.

Whole-file generation duration is distinct from audible start latency. A two-file feasibility probe has no participant data and cannot support a performance comparison or human comprehension claim.

## 6. Research decision

**Suggested next experiment:** hold the transcript fixed across a controlled voice comparison or assess listener reconstruction of a mathematical claim. Evaluate accuracy using prespecified comprehension questions and distinguish transcript mistakes from speech mistakes.

**Research lead decision:** pending.

🤖 Retrospective record by Codex (OpenAI).
