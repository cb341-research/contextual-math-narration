# Milestone 1 review

The first milestone establishes a contextual narration feasibility result on controlled examples and identifies the remaining evidence needed for a real Zotero reader. The recommendation is a bounded transcript-first reader spike alongside independent semantic evaluation.

This is the closed M01 evidence review. The subsequent [research reframing](../../metadata/research-reframing.md) places mathematical document-to-text transformation in M02 and reader application in M04. Follow the [current milestone index](../../milestones/README.md) for the active project direction.

## Review artifacts

| Artifact | Contents |
| --- | --- |
| [Review PDF](review.pdf) | Nine-page Typst report with experiment ledger, adversarial audit, conclusions, unknowns, architecture and explicit next-milestone exit checks. |
| [Plain-text review](review.txt) | Portable account of the same evidence, actual probe inputs and outputs, proposed next tasks and source hashes. |
| [Machine-readable review](review.json) | Structured metrics, 15 experiment entries, five adversarial probes, unresolved questions, proposed architecture, next tasks, evidence SHA-256 hashes and video storyboard. |
| [Guided presentation (PDF)](walkthrough.pdf) | Nine visual widescreen slides. Follow the same expression from ambiguity through measured evidence and failure cases to the proposed reader and next milestone. |
| [Video walkthrough](walkthrough.mp4) | Narrated version of the guided presentation, local English/German reference playback and selectable captions (2:10). |
| [Captions](walkthrough.srt) | Timestamped narration and reference clip transcripts. |
| [Video provenance](walkthrough-manifest.json) | Actual video duration, slide timings, codecs, local voice configuration, clip hashes and verification. |
| [Typst report source](review.typ) · [Walkthrough slide source](walkthrough.typ) | Editable sources reading the review JSON. |

The evidence revision is `fc01ba8bbeada4e7bcde42e9c90d2543fcd32310`. [Experiment register](../../docs/experiments/README.md), [reproduction index](../../reproductions/README.md) and [Zotero status](../../literature/zotero-status.md) provide the primary context. The [reviewer task record](../../metadata/milestone-review-task.md) preserves the actual delegated reviews and new probe design.

## Milestone decision

Of 132 emitted contextual rows, 88 use literal or structural fallbacks. The audit also exposes four unsupported interpretations and a conservative missed resolution across five new illustrative probes. A context resolver needs symbol-linked definitions, scope and source provenance. Existing math speech engines and local playback are reusable components to test once the transcript is inspectable.

```mermaid
flowchart LR
    A[Reader selection and prior text] --> B[Source span and structure]
    B --> C[Scoped definition index]
    C --> D[Resolver and renderer]
    D --> E[Inspectable transcript]
    E --> F[Local speech and playback]
    B -->|Structure lost| E
    C -->|Meaning unresolved| E
    E --> G[Claim checks and listener reconstruction]
```

The next milestone's two P0 work items are held-out bilingual evaluation and an isolated Zotero transcript-first spike. The PDF and JSON include the proposed exit checks. General semantic accuracy, human listening effectiveness and installed plugin compatibility remain open questions.

## Regenerate

From the project root, with Git history, Python 3.9+ and Typst:

```sh
make milestone
```

This reads the pinned Git revision, computes the recorded counts, checks the source of the deterministic provider before rerunning the five review probes, exports TXT and JSON, and compiles both the detailed report and the nine-slide presentation. The PDF metadata uses the evidence commit's timestamp for deterministic rebuilds.

To regenerate the video, install Poppler (`pdftoppm`), ffmpeg/ffprobe and use macOS with the Daniel voice available. The video uses the local `say` voice for its commentary and the project's two existing reference recordings.

```sh
make milestone-video
```

The encoder writes H.264 video at 1920 × 1080, AAC audio and a selectable subtitle track. Narration generation and encoding can vary across local environments; the manifest records the actual output. The evidence snapshot is fixed; subsequent scientific results belong in a new milestone review.

[Back to reports](../README.md) · [Project overview](../../README.md)

🤖 AI author: Codex (OpenAI). Research direction and original mathematical proof material: Dani Bengl. Narration uses locally synthesized speech.
