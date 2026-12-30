# M02 — Interim results and research question chain

Research direction: Dani Bengl. AI authors: Codex (OpenAI), condensed by Claude (Anthropic). 30 December 2026. M02 is active.

Goal: a mathematically faithful, linear transcript of a mathematical document that a learner can read or hear. The main use is a sighted learner listening while following the text. Self-contained nonvisual reading is a second supported condition.

This page records decisions, open hypotheses and next tests. Measurements live only in the linked experiment records, indexed by the [register](experiments/README.md). [Research metadata](meta/README.md) keeps the user's questions and exact prompts.

| # | Question | Position so far | Evidence | Next test |
| --- | --- | --- | --- | --- |
| 1 | What should be transcribed? | Any object with a stable ID, page region, reading position and known or explicitly unresolved structure. | [Catalogue](examples/catalogue.md), [E06](experiments/M02-E06-reader-aware-pipeline/README.md) (numbered displays only) | Inline, unnumbered and scanned mathematics. |
| 2 | What information should survive? | Fix the reading objective first, then judge the source-supported claims that objective requires. | [Reading objectives](examples/breadth.pdf), [linear algebra passage](examples/examples.pdf) | Same passage, varied task. Use the proof-comprehension dimensions of [Mejía-Ramos et al. (2012)](https://doi.org/10.1007/s10649-011-9349-7) and the structured proofs of [Leron (1983)](https://doi.org/10.2307/2975544). |
| 3 | Which context is needed? | Earlier text grounds the mathematics. Adjacent text, including the following prose, only shapes wording and avoids repetition. | [E05](experiments/M02-E05-linear-algebra/README.md) (authored), E06 | Target only, local, full prefix and dependency-selected prefix, scoring fidelity, deferral and repetition separately. |
| 4 | How are assumptions and intention extracted? | Typed claims with exact quotes, scope and status. Writer intention is always a hypothesis. | [Semantic contract](experiments/M02-E06-reader-aware-pipeline/semantic-contract.md) | Prefix retrieval, rule index and LLM grounding on rebinding, conflicts and implicit premises. |
| 5 | How do readers differ? | Visual access, familiarity, goal and detail are independent inputs. Unknown access gets a reading without page cues. | E06 profiles (authored) | Vary page access with knowledge and goal matched; measure performance and preference separately. |
| 6 | How much model reasoning is needed? | Hypothesis: low for resolved expressions, medium for cohesive explanation, high for ambiguity, nonlocal dependencies and verification. | None measured for transcript quality | Accuracy, tokens, time and deferral by model and effort. |
| 7 | How is the transcript embedded? | Generate the body separately from the source cue, which a tool derives from the verified label. | E06 | Inline replacement, attached description and localized guidance with identical content. See W3C on [complex images](https://www.w3.org/WAI/tutorials/images/complex/) and [PDF reading order](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF3). |
| 8 | What counts as success? | Fidelity and usefulness are separate outcomes. Runtime checks pass, repair or withhold; people assess research results. | Consistency checks only | Held-out bilingual passages (M03), then comprehension. Related: [Hodds et al. (2014)](https://doi.org/10.5951/jresematheduc.45.1.0062), [Clinton-Lisell (2023)](https://files.eric.ed.gov/fulltext/EJ1403866.pdf). |
| 9 | Does this extend to figures and tables? | Plausible for the interface. Acquisition and claim types are object-specific. | [Literature](../../literature/visual-annotation.md) | [E07](experiments/M02-E07-visual-object-transcription/README.md), proposed. |
| 10 | What does a speech engine provide? | MathCAT gives a deterministic structural reading from valid MathML. Meaning still needs explicit intent or context. | [E08](experiments/M02-E08-mathcat-structure/README.md) | Structural reading, realization and optional hints on matched algebra tasks. |
| 11 | Can one equation be isolated in a structured request? | Feasible on one synthetic target. No format or effort ranking is supported. | [E09](experiments/M02-E09-isolated-block/README.md) | Typed packet against plain prefix, with repeated timing. |
| 12 | Which method classifies the object? | Keep source label, structure, meaning and role as separate axes. Tools suffice for label and structure on these fixtures. | [E10](experiments/M02-E10-object-classification/README.md) | Executed routing on held-out targets. The escalation cues overlap the wording of the challenge cases. |
| 13 | How good is one whole-document prompt? | Strong on two short synthetic pages. It is the primary baseline. | [E11](experiments/M02-E11-whole-document-baseline/README.md) | Longer and ambiguous documents, repeated runs, independent claim review. |

## Known defect

The E06 audio-beginner reading omits that mu equals four and that delta equals two. The [E11 output](experiments/M02-E11-whole-document-baseline/average.txt) for the same page keeps both. Current checks do not detect a lost symbol binding.

## Next decision

Compare whole-document prompting, MathCAT and the isolated-context pipeline on the same complete, unseen passages, with required claims written before the runs and scored independently. Keep the pipeline only if it reduces omissions or distortions relative to the single prompt. Visual objects follow later.
