# Recorded speech samples

These recordings demonstrate how the same contextual mathematical claim sounds in English and German. They correspond to case c01 in the [corpus](../../corpus/README.md), whose preceding definitions identify the linear operator as a projection.

| Language | Voice | Playback |
| --- | --- | --- |
| English | Daniel (en-GB) | [c01-en.m4a](c01-en.m4a) |
| German | Anna (de-DE) | [c01-de.m4a](c01-de.m4a) |

Both files were produced locally using macOS `say` at 175 words per minute. Their durations, approximately 4.64 and 4.66 seconds, were verified with `ffprobe`. The [manifest](manifest.json) contains the exact transcripts, provider, voice, duration, file size and generation time. Duration and file-generation time measure different things.

To regenerate the samples from the repository root:

```sh
make audio
```

Requires macOS with the named voices installed. The optional `ffprobe` command verifies the generated duration. The sample voices support English and German, and the German transcript uses Swiss High German orthography. Listener intelligibility and first-audible latency require separate experiments.

[Return to the demo](../README.md)

🤖 AI-authored transcripts and machine-synthesized speech. Codex (OpenAI) generated the recordings.
