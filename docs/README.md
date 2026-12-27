# Research design

The research design describes how mathematical documents can be transformed into faithful linear natural-language transcripts. The active objective and experimental scope are maintained in the [milestone index](../milestones/README.md).

## Experimental protocol

Read the active [M02 mathematical document-to-text protocol](../milestones/02-math-to-text/protocol.md) for representation types, output contracts, comparison conditions and text-based fidelity evaluation. The [first iteration protocol](protocol.md) records the original contextual narration investigation and its historical integration criteria.

The active research transformation is organized as follows:

```mermaid
flowchart LR
    A[Mathematical document] --> B[Source and structure]
    B --> C[Grounding in earlier context]
    C --> D[Linear natural-language transcript]
    D --> E[Claim preservation and reconstruction]
    D --> F[Downstream local reader application]
```

An extraction error can propagate into a mathematical claim. Structurally faithful input, grounding, and transcript generation provide distinct experimental conditions. Reader integration and TTS are later engineering components.

## Experiment register

The [M01 experiment register](experiments/README.md) links completed investigations to their research question, design, observations, limitations and follow-up decision. The active [M02 experiment register](../milestones/02-math-to-text/experiments/README.md) describes proposed research directions. The [experiment record template](experiments/template.md) remains reusable for milestone-specific investigations and their reviews.

## Follow the evidence

- [Corpus](../corpus/README.md) defines the cases, reference reading levels and context conditions.
- [Benchmark protocol and findings](../benchmarks/README.md) explains how the current experiments were evaluated.
- [Literature map](../literature/README.md) connects the method to prior work.
- [Tooling and Zotero](../literature/tooling.md) explains the proposed integration path.
- [Experiment reports](../reports/README.md) summarize actual observations.

[Back to project overview](../README.md)

🤖 AI author: Codex (OpenAI). Research objective and constraints supplied by Dani Bengl.
