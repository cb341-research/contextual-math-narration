# M04 — Reader application

**Status: proposed engineering milestone.** The application depends on an inspectable transcript interface from the preceding research milestones.

## Goal

Use the mathematical document-to-text transformation in a practical reader, initially a bounded Zotero experiment. TTS is existing infrastructure that receives a verified or edited transcript.

```mermaid
flowchart LR
    A["Zotero selection and preceding text"] --> B["Math-to-text research interface"]
    B --> C["Inspectable editable transcript"]
    C --> D["Local speech provider"]
    D --> E["Playback"]
```

Investigate existing [TTS for Math and Zotero reader tooling](../../literature/tooling.md) in an isolated development profile. Validate selection and ordered prefix acquisition, loss warnings, transcript inspection and editing, and a minimal local playback path. Cache identity must reflect source, context, transcript, provider and voice configuration. Existing local macOS voices are an executed baseline for the application.

## Engineering exit criteria

- Select a source passage and provide correctly located preceding evidence to the transcript component.
- Show and edit the transcript, including explicit ambiguity and extraction warnings.
- Play, pause and stop local speech, with context-sensitive cache invalidation and documented latency.
- Record actual compatibility and implementation constraints for the chosen Zotero integration approach.

These engineering checks support a useful reader. The research evaluations in M02 and M03 concern document-to-text transformation and transcript fidelity.

[Milestone index](../README.md) · [Research validation](../03-transcript-validation/README.md) · [M01 tooling](../../literature/tooling.md)

🤖 AI author: Codex (OpenAI). Research direction: Dani Bengl.
