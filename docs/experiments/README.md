# Experiment register

A research-lead view of the experiments. Each record separates the question, experimental design, actual observations, interpretation, limitations and the decision that follows.

The records for completed experiments are **retrospective**. They organize the retained results and original plans into a common form. They do not imply that a hypothesis, metric or success threshold was preregistered. The current implementation and its outputs remain the primary evidence.

## Experiment index

| ID | Question | Status | Result for the research lead |
| --- | --- | --- | --- |
| [E01](E01-contextual-rules.md) | Does preceding text help resolve notation? | Exploratory, executed | Lexical probes respond to context on development examples; independent semantic evaluation is pending. |
| [E02](E02-structural-reading.md) | What does formula-level reading preserve or distort? | Exploratory, executed | Structural readings expose some grouping and interpretation failures. |
| [E03](E03-pdf-extraction.md) | What mathematical information survives PDF text extraction? | Feasibility probe, executed | Individual symbols survive, but explicit nested-fraction boundaries are lost. |
| [E04](E04-existing-plugin.md) | What does the existing plugin's lexical component handle? | Partial reproduction, executed | Five English expressions transcribed; remaining inputs deferred. Full plugin remains untested. |
| [E05](E05-local-model.md) | Can the installed small model emit a clean contextual transcript? | Executed, interface failure | No accepted transcript in eight requests. |
| [E06](E06-raw-recovery.md) | Does bypassing the chat template resolve the local-model failure? | Executed, recovery unsuccessful | No accepted transcript in eight additional requests. |
| [E07](E07-local-synthesis.md) | Can local speech generation produce usable audio files from supplied references? | Feasibility probe, executed | Two verified audio files generated. Comprehension and playback latency remain unmeasured. |

## Assigning a new experiment

Copy the [experiment record template](template.md) into a new file with an unused ID. Fill in the question, proposed design, success and stop criteria **before** the execution begins. Mark exploratory decisions as such. Ask another reviewer to challenge the design where appropriate.

```mermaid
flowchart LR
    Q["Research question"] --> D["Proposed design"]
    D --> A{"Lead approves or revises"}
    A -->|"Revise"| D
    A -->|"Approve"| E["Execute and preserve raw evidence"]
    E --> R["Analyse observed results"]
    R --> V["Independent critical review"]
    V --> L{"Scientific judgment"}
    L --> F["Follow-up question or decision"]
    F --> Q
```

## How to judge a record

| Question | What to inspect |
| --- | --- |
| What was claimed? | Research question and conclusion. |
| How was the claim tested? | Experimental units, comparisons, controls and measures. |
| What actually happened? | Recorded outputs, failures and result table. |
| What might explain the result? | Limitations and alternative interpretations. |
| What decision follows? | Recommended next experiment, replication or scoped conclusion. |

The [research protocol](../protocol.md), [benchmark](../../benchmarks/README.md), [reproduction README collection](../../reproductions/README.md) and [compiled reports](../../reports/README.md) provide additional implementation detail.

🤖 AI author: Codex (OpenAI). Research direction: Dani Bengl.
