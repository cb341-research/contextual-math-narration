# Research questions and directions

Research direction: Dani Bengl. 🤖 AI assistant and co-author: Codex (OpenAI).

This is the project-wide record of open questions, working hypotheses and changes of direction. The [milestones](milestones/README.md) organize the research, the [M02 question chain](milestones/02-math-to-text/interim-results.md) records the detailed mathematical document-to-text decisions, and individual experiments retain their measurements and methods. Add dated observations here when they change what we want to investigate. Keep the question IDs stable and link the relevant evidence when revising an answer.

## 30 December 2026 — From narration to mathematical annotations

**Working question.** What is the smallest useful context-aware augmentation of a mathematical document for a particular reading task?

The [interactive prototype](milestones/04-reader-application/experiments/M04-E01-pdf-injection/click-to-reveal-contextual.pdf) suggests a useful intermediate outcome. An equation remains available in its original document, and the reader can inspect a contextual natural-language note attached to it. Continuous narration may be unnecessary for someone who wants to understand a particular formula while reading. A reader who wants uninterrupted nonvisual access may benefit from automatic delivery of the same mathematical information. Flexible access to the information is part of the design question.

### What we learned

- **Symbolic verbalization and contextual interpretation are different content operations.** The original interactive prototype attaches a reading of the operators and symbols. The [contextual derivative](milestones/04-reader-application/experiments/M04-E01-pdf-injection/README.md#contextual-reading-variant) adds the meanings supplied by the surrounding lesson. The example is small and the contextual notes were authored by Codex (OpenAI).
- **Attachment and generation are separable.** The PDF experiment establishes that a generated note can be bound to a formula's region in an existing document. Earlier experiments address how to acquire the formula, gather preceding definitions and assumptions, and generate faithful text. This lets us study the usefulness of contextual content before committing to a particular playback interface.
- **A standalone note has a different editorial job from an inline replacement.** It may need to repeat a nearby definition to make sense when opened independently. An inline transcript should flow through the source prose, using information already introduced. The requested delivery mode must inform the realization step.
- **Structure remains valuable.** Native mathematical structure, a contextual note and a linear reading can coexist. A student reconstructing an equation needs its exact grouping and variable bindings; someone checking what the equation establishes may prefer a shorter semantic reading. Preserve access to both when the task changes. See [M04-E02](milestones/04-reader-application/experiments/M04-E02-mathml-associated/README.md).
- **Useful engineering evidence is already available.** We can create these annotations on the local synthetic fixture and inspect them through PDF libraries. Whether people find the notes helpful, can conveniently discover them with assistive technology, and prefer them to inline narration remains an empirical question.

### Example

Consider the original lesson, where mu is the average count of books and delta is the difference between Cleo's count and that average.

| Reading goal | Equation 2 reading |
| --- | --- |
| Reconstruct the expression | Delta equals six minus mu, which equals two. |
| Open a standalone contextual note | Subtract the mean of four books, mu, from Cleo's six books. Delta is the difference of two books above the average. |
| Follow the immediately preceding prose | Equation two. Delta equals six minus mu, the mean of four, giving two books. |

The first two bodies are available in the respective interactive prototypes; the last is an authored candidate for an inline reading. On its own it relies on earlier prose to establish whose count is six. The comparison shows why a single text may need different degrees of contextual repetition depending on its use.

A more discriminating mathematical case is `|A| = 3`. If the preceding text declares `A` to be a finite set, a contextual note can say that `A` has three elements. If it declares `A` to be a square matrix and establishes the determinant convention, the note can say that the determinant of `A` equals three. A standalone visual annotation can omit a long explanation of the bars while preserving the meaning and allowing the reader to inspect the original expression. A reconstructable linear reading may need the original notation as well. These are proposed test cases, grounded in the [M02 examples](milestones/02-math-to-text/examples/catalogue.md).

### A shared content representation

The proposed annotation record binds a source object to a faithful contextual description, required mathematical claims, evidence and scope. Optional structured math supports detailed navigation. Writer purpose may be inferred from evidence but remains a hypothesis. The reader's task and access preferences determine the selected presentation.

```mermaid
flowchart TD
    A["PDF: formula and preceding document context"] --> B["Tool: locate target and retrieve candidate evidence"]
    B --> C["Tool / LLM (high if ambiguous): resolve meaning, assumptions and scope"]
    P["Reader input: task, access mode and preferred detail"] --> D["LLM (low to medium): generate the requested reading"]
    C --> D
    D --> V["Tool / LLM (high for difficult claims): verify or repair"]
    V --> E["Source-linked mathematical annotation"]
    E --> F["Optional note beside the original formula"]
    E --> G["Inline text-only reading"]
    E --> H["On-demand or continuous speech"]
    A --> I["Structured math for detailed navigation"]
```

*Proposed architecture, AI author: Codex (OpenAI). Extraction and semantic checks remain independent of presentation.*

The existing [architecture proposal](milestones/02-math-to-text/architectures.md) specifies reasoning demands, retrieval, batching and verification in more detail. The annotation can be useful even before all delivery modes are implemented.

## Open questions

| ID | Question | Current hypothesis or evidence | Next decision |
| --- | --- | --- | --- |
| Q01 | What should be augmented? | Formulas first. The same source-linked interface may extend to figures, graphs, diagrams, tables and code. [Visual-object proposal](milestones/02-math-to-text/experiments/M02-E07-visual-object-transcription/README.md). | Identify the minimum object structure and claim types for each category. |
| Q02 | What should a note communicate? | Possible objectives include decoding, reconstruction, conceptual meaning, proof role and orientation. [M02 catalogue](milestones/02-math-to-text/examples/catalogue.md). | Specify which claims each objective requires, and which explanatory additions are licensed. |
| Q03 | How much context is necessary? | Preceding definitions, active scope, types and hypotheses can disambiguate the same symbol; adjacent prose shapes wording. | [M02-E14](milestones/02-math-to-text/experiments/README.md#m02-e14--longer-scope-comparison): longer scope, rebinding and later-only distractors. |
| Q04 | Can software acquire the context reliably? | Rules, retrieval, classifiers and scope resolution can contribute different evidence. [Context retrieval literature](literature/context-retrieval-ml.md), [E15](milestones/02-math-to-text/experiments/M02-E15-real-context-data/README.md). | Test full PDF extraction and scope linking on unseen material; distinguish failed and unresolved acquisition. |
| Q05 | When do we need an LLM? | Deterministic speech and structural tools provide compositional readings. Context-dependent meaning and discourse role can require semantic reasoning. [MathCAT](milestones/02-math-to-text/experiments/M02-E08-mathcat-structure/README.md). | Compare whole-document prompting, structured retrieval and hybrid escalation with identical claims and latency measurement. |
| Q06 | How should the evidence be passed between components? | Isolated structured requests and shared-region batches are feasible on the current fixtures. [E12](milestones/02-math-to-text/experiments/M02-E12-prompt-batching/README.md). | Hold evidence fixed when comparing plain text, XML, JSON and typed intermediate representations. |
| Q07 | How should reading goals change the output? | Visual access, familiarity, desired detail and task are independent. [E16](milestones/02-math-to-text/experiments/M02-E16-reader-profiles/README.md). | Compare standalone notes and inline readings with matched evidence and reader profiles. |
| Q08 | Are contextual annotations sufficient? | Promising for selective inspection. Continuous reading, discoverability and nonvisual navigation remain open. [M04-E01](milestones/04-reader-application/experiments/M04-E01-pdf-injection/README.md). | Compare annotation-only, inline text and on-demand or continuous narration for defined tasks. |
| Q09 | How should the reader encounter an annotation? | A source-bound highlight, accessible note control or navigable structural object could expose the same description. [M04-E02](milestones/04-reader-application/experiments/M04-E02-mathml-associated/README.md). | Test keyboard/AT access, text extraction, formula navigation and exactly-once playback in actual readers. |
| Q10 | How do we know a generated annotation is faithful? | Check bindings, grouping, quantifier scope, hypotheses and unresolved interpretations independently of prose quality. [M03](milestones/03-transcript-validation/README.md). | Measure false acceptance, false rejection, appropriate abstention and reader task performance on unseen passages. |
| Q11 | Could richer annotations support learning? | A reader may benefit from seeing why a formula occurs, which earlier definition it uses, or how it relates to a proof goal. | Compare an exact reading, contextual description and optional reasoning hint without silently solving an exercise or upgrading a conjecture to a fact. |

## Suggested next experiments

### M02-E17 — Standalone note versus inline reading (proposed)

**Research question.** Does the presentation objective change which contextual information a faithful reading needs to express explicitly?

Use unseen short mathematical passages with predeclared claim ledgers, including an ambiguous expression resolved by an earlier type declaration, a scoped hypothesis, and an equation introduced as a proof goal. Hold the source, mathematical evidence, model and reasoning effort fixed. Generate a structural MathCAT reading, standalone contextual note, and inline contextual replacement. Compare both each text in isolation and the resulting complete passage.

Record claim coverage and reconstructability, repetition of adjacent text, new unsupported claims, preservation of proof status, character or word count and latency. A note can repeat context for independent interpretation; an inline reading may rely on the same preceding text still present in the assembled passage. Score these against their respective presentation objectives and preserve a common mathematical fidelity rubric. This is a proposed generation comparison; no participant study is required to execute the initial test.

### M04-E03 — Is narration needed for a reading task? (proposed)

Use the same validated formula content across delivery conditions so semantic quality cannot explain differences in interaction:

1. Source with ordinary mathematical access (visible mathematics or structural math for nonvisual access).
2. Source with accessible, selectable contextual notes.
3. Linear reading copy with contextual equations in source order.
4. Optional on-demand or continuous speech using that same reading content.

First check technical discoverability, keyboard navigation, source linkage and access to full mathematics. Then consider a matched-task study in which participants choose or use the applicable reader modes. Tasks could include interpreting an unfamiliar symbol, identifying an assumption, reconstructing a formula and following a proof. Measure accuracy, time to answer, navigation actions, perceived reading effort and preference. Record visual access, mathematical familiarity and prior assistive-technology experience independently. There is no participant evidence for a general preference at present.

A successful annotation-only condition would establish an independently useful reader feature for its tested task and users. A benefit from continuous narration would justify additional delivery engineering. Both outcomes support the primary research into faithful mathematical document-to-text.

## 30 December 2026 — Where task-specific machine learning may help

**Working decision (Q04–Q06).** Start with an LLM-first implementation of contextual mathematical annotation, retaining a whole-document prompt as the primary baseline. Investigate smaller trained models as independently measurable components where there is a clear bottleneck. Current results justify exploring that route but do not establish its end-to-end advantage.

- [M02-E12](milestones/02-math-to-text/experiments/M02-E12-prompt-batching/README.md) found no demonstrated fidelity improvement over the whole-document LLM on its short fixture. The next comparison must use longer, unfamiliar material with local scopes and ambiguity.
- [M02-E13](milestones/02-math-to-text/experiments/M02-E13-assumption-classifier/README.md) found that the initial trained statement-role classifier underperformed transparent rules on the synthetic split. More examples and stronger baselines are needed before adopting a learned extractor.
- [M02-E15](milestones/02-math-to-text/experiments/M02-E15-real-context-data/README.md) provides positive evidence for a lightweight variable-to-type candidate scorer on real labelled mathematical sentences. It starts with supplied candidate spans, so PDF acquisition and active mathematical scope still need their own evaluation.

The most promising small-model objectives are statement candidate nomination, symbol-to-definition linking, evidence ranking and ambiguity detection. Use deterministic extraction for source locators and explicit structure where available. The LLM can reason over the selected evidence, resolve difficult mathematical meanings and generate context-sensitive annotations for different reader tasks. Training a dedicated annotation generator would require a reliable, sufficiently varied reference dataset and a measured failure of the existing LLM baseline.

For the longer-document comparison, add a condition with oracle evidence to distinguish failures of retrieval from failures of realization. Compare whole-document LLM, full-prefix isolated LLM, rule-based retrieval and trained retrieval with the same realization model. Keep an independent held-out split. Measure evidence recall, incorrect scope or binding, missing claims, appropriate abstention, end-to-end latency and cost. The trained component is useful only if it improves this task or substantially reduces cost at comparable fidelity. A lightweight candidate ranker is the first training target; LLM-produced evidence labels can support data collection, with independent review of the evaluation set and licensing checks before reuse.

## Current priorities

Continue with the difficult held-out whole-document comparison (Q03–Q06). In parallel, treat contextual notes as a concrete intermediate application of the output and design the matched comparison of annotation and inline realization (Q07–Q08). Keep speech synthesis and reader integration downstream of the content-generation research.

[Milestones](milestones/README.md) · [Literature](literature/README.md) · [Detailed M02 research chain](milestones/02-math-to-text/interim-results.md) · [Reader experiments](milestones/04-reader-application/README.md)
