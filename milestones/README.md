# Research milestones

The project investigates the transformation of mathematical documents into faithful, linear natural-language transcripts. Milestones keep the research question, evidence and decision at each stage inspectable. The [project-wide research questions](../QUESTIONS.md) record evolving directions and link the supporting work.

| Milestone | Question | Status | Result or exit criterion |
| --- | --- | --- | --- |
| [M01 · Narration feasibility](01-narration-feasibility/README.md) | Does context change spoken interpretations, and which existing components can we execute? | Completed exploratory review | Quantified feasibility and failure cases, reproducible component studies, and a revised research direction. |
| [M02 · Mathematical document-to-text](02-math-to-text/README.md) | Can symbolic and visually structured mathematical discourse become faithful linear natural language? | Active research formulation | A defined transcript contract, targeted executable comparisons, and reviewed evidence about what the representation preserves. [Interim question chain](02-math-to-text/interim-results.md). |
| [M03 · Independent transcript validation](03-transcript-validation/README.md) | How well does the selected approach generalize to unseen mathematical passages and representations? | Proposed research milestone | Independent bilingual claim-preservation and reconstruction measurements with coverage and provenance. |
| [M04 · Reader application](04-reader-application/README.md) | Can a validated transcript interface support a practical mathematical document reader? | Proposed engineering milestone; PDF transport probe executed | Inspectable transcript and local playback in a bounded Zotero reader experiment. |

```mermaid
flowchart LR
    M1["M01 · Explore narration"] --> M2["M02 · Formulate and prototype math-to-text"]
    M2 --> M3["M03 · Independently validate transcripts"]
    M3 --> M4["M04 · Reader application"]
    M3 -->|"Unresolved interpretation or fidelity"| M2
```

## Working in a milestone

- Begin with the milestone's research question and protocol. Record hypotheses, inputs, comparison conditions and evaluation before running new experiments.
- Give experiments milestone-specific IDs such as `M02-E01`. Preserve the original `E01`–`E07` identifiers in M01. The [experiment template](../docs/experiments/template.md) remains reusable.
- Put a milestone's decisions and experiment records under its directory. Keep reusable core code, source corpora, benchmarks, reproduction directories and bibliographic records at their existing top-level locations. Link to the exact relevant artifacts and revisions.
- Accompany new structured JSON artifacts with a documented, explicit JSON Schema and validate their instances. Use discriminated representations and constrained fields for mathematical structure, outcome status and provenance.
- Close a milestone with a review identifying supported findings, unresolved questions, evidence limits and the decision for subsequent work. Proposed work remains visibly marked until executed.

M01 preserves the original exploration and its report, including the previous recommendation to attempt Zotero integration. The updated project direction places transcript research first and reader integration in M04. The historical measurements retain their original scope and interpretation.

[Project overview](../README.md) · [Research design](../docs/README.md) · [Literature](../literature/README.md)

🤖 AI author: Codex (OpenAI). Research direction: Dani Bengl, 27 December 2026.
