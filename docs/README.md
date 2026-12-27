# Research design

The research design describes how to determine whether contextual narration preserves mathematical meaning.

## Experimental protocol

Read the [first iteration protocol](protocol.md) for the evaluation questions, controlled context conditions, expected claim preservation, and criteria for progressing to Zotero integration.

The project separates three experimental stages:

```mermaid
flowchart LR
    A[Mathematical document] --> B[Extracted text and formula]
    B --> C[Preceding context]
    C --> D[Verbalizer]
    D --> E[Inspectable transcript]
    E --> F[Speech synthesis]
    F --> G[Audio]
```

An extraction error can propagate into a spoken mathematical claim, even if the verbalizer and synthesis are otherwise working. Separating the stages provides evidence about where errors originate.

## Experiment register

The [structured experiment register](experiments/README.md) links each completed investigation to its research question, design, observations, limitations and follow-up decision. The [experiment record template](experiments/template.md) is intended for planning future delegated work and reviewing scientific conclusions.

## Follow the evidence

- [Corpus](../corpus/README.md) defines the cases, reference reading levels and context conditions.
- [Benchmark protocol and findings](../benchmarks/README.md) explains how the current experiments were evaluated.
- [Literature map](../literature/README.md) connects the method to prior work.
- [Tooling and Zotero](../literature/tooling.md) explains the proposed integration path.
- [Experiment reports](../reports/README.md) summarize actual observations.

[Back to project overview](../README.md)

🤖 AI author: Codex (OpenAI). Research objective and constraints supplied by Dani Bengl.
