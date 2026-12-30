# M02-E06 — Reader-aware contextual transcription pipeline

Research direction by Dani Bengl. 🤖 AI author: Codex (OpenAI). Protocol v1, 30 December 2026.

## Question

Can a PDF-to-text pipeline make the mathematical and reader context for each formula explicit, support multiple truthful transcripts for the same source, and produce an inline review copy and a clean reading copy?

The development fixture is an original beginner-level two-formula lesson. It deliberately uses Greek letters and a displayed fraction. Profile differences vary visual access independently of mathematical familiarity. Reader preferences are declared by the reader or selected for the demonstration. A person's visual access alone gives no evidence of their mathematical knowledge.

## Design

1. Compile an original source PDF containing two displayed, numbered formulas and preceding prose.
2. Extract page coordinates with Poppler. Locate each numbered equation, including its spatial fraction components, in the actual PDF. Retain its extracted text and page bounding box.
3. Mark the selected regions in a PDF review copy. Preserve the source PDF. This locator is fixture-specific. General formula detection is a separate research problem.
4. Associate the selected formula with the preceding source passages, mathematical assumptions and relevant context, possible author purpose with evidence, stated reader profile, and candidate transcripts. Neither reader preference nor author-intention inference may change the mathematical claims.
5. Produce an inline PDF that retains the source formula, with context packet and transcript directly around it. Produce a separate text-only version from the selected audio-only beginner profile, replacing every mathematical symbol with spoken words. The profile can be changed without changing the source.
6. Produce a visual flowchart using crops of the actual source, marked copy, inline packet and clean transcript.

Compare three illustrative profiles: a beginner looking at the source; a beginner using audio or a screen reader without visual access; a reader already familiar with arithmetic means who prefers a concise nonvisual rendering. All are English and use spoken symbol names. The profile records specific assumed knowledge and concepts to explain as well as general familiarity. The first two are matched on background and goal. The third changes mathematical familiarity and detail preference. No reader is assumed to have a particular skill level because of disability.

The success conditions are two located regions, exact source provenance, context from the permitted earlier prefix, six candidate readings, separate source and clean text exports, and correct beginner-level arithmetic. Inspect the PDF highlights, packet order, reading order, absence of mathematical glyphs in the clean text, and generated flowchart. Preserve the actual context and transcripts in a validated structured record. This is a pipeline prototype with authored context and transcripts. General detection, automatic context retrieval, model generation and human comprehension are separate proposed experiments.


## Example outputs

| Artifact | What it shows |
| --- | --- |
| [Pipeline flowchart](pipeline.pdf) | Actual PDF screenshots for selection, context packet, inline and clean reading outputs |
| [Original source PDF](source.pdf) | One-page beginner lesson |
| Selected source PDF (`selected.pdf`, built locally) | Two native PDFKit rectangle annotations on the original formulas |
| Formula-to-transcript diff (`diff.pdf`, built locally) | Red minus shows each original formula and green plus shows its exact selected replacement within the unchanged prose |
| Inline review PDF (`inline.pdf`, built locally) | Two formula packets with assumptions, other context, writer intention, reader preferences, boxed formula and the three alternative scripts |
| Clean reading PDF (`clean.pdf`, built locally) and [plain text](clean.txt) | One continuous audio-only beginner reading. The PDF boxes the formula replacements in the prose, and the plain-text export contains the same words without visual styling or review metadata. |
| [Semantic pipeline contract](semantic-contract.md) | Explicit delivery parameters, typed assumptions with exact quotations, model prompts and automated release policy |
| [Data](packets.json) and [Draft 2020-12 JSON Schema](packets.schema.json) | Source hash, PDF-point rectangles, actual preceding evidence, authored context claims with provenance, profiles and exact transcript text |

## Division of work and proposed reasoning weight

The [pipeline flowchart](pipeline.pdf) labels the executing component and the expected model reasoning demand. The following levels are qualitative design hypotheses for routing future model calls. They are not observed model performance, token budgets or configured provider reasoning settings.

| Stage | Algorithm, tool or reader input | Proposed LLM reasoning weight | Evidence status |
| --- | --- | --- | --- |
| PDF acquisition and formula localization | PDF parsing, text coordinates, numbered-region selection and PDFKit annotations | None for this fixture. Potential model assistance for ambiguous or scanned material | Executed for two numbered displays |
| Collect available context | Page/reading-order extraction, prior-region index, source IDs and adjacent prose | None for an ordered prefix or adjacent prose extraction | Executed for prefixes P1 and P1, F1, P2 and both local prose boundaries |
| Recover formula structure | Structured mathematical source or layout parser when available | Low for straightforward structure, high when grouping or binding is unresolved | Authored structure retained with actual extracted fragments |
| Ground assumptions, symbol meanings and dependencies | Rules or definition indexes can nominate earlier candidates and restrict scope | Low for explicit definitions and directly stated conditions. High for semantic relevance, conflicting scope or multi-step dependencies | Candidate claims and evidence links authored |
| Identify writer intention | Preserve exact goal cues and evidence spans | Low for extracting a direct cue. High for hypothesizing intention from discourse | LLM-authored hypotheses supported by stated-goal cues in P1 and P2 |
| Reader parameters | A declared or default delivery mode, visibility, page cues, continuous-document context, mathematical knowledge, goal, level of detail and symbol policy | None for profile input and validation | Three illustrative parameter sets recorded |
| Generate reading | Deterministic rendering can verbalize known glyphs and operators | Low for direct verbalization of a resolved packet. Medium for adapting to the reader and neighboring prose. High for complex proof or teaching explanation | Six authored in-place candidates. Model routing remains untested |
| Verify fidelity | Schema, exact quote offsets, prefix-order constraints, arithmetic, symbol policy, repeated-definition regression and output-order checks | None for deterministic checks. High for separate automated semantic verification | Tool checks executed. Local model runner preflight passed. No model installed for provider calls. |
| Produce review diff, inline and clean copies | Render preselected text and formula references, apply visual styling, assemble PDF and text | None | Executed |

For a successful low-effort verbalization, the generator can take a resolved context packet and a reader profile as input. An unresolved symbol, ambiguous intent or missing dependency should be handled by the grounding stage or flagged explicitly, so the rendering stage does not silently invent a meaning. A separate automated LLM verifier returns pass, repair or withhold. The runner retries at most twice and withholds unresolved replacements. No mandatory human gate is part of this pipeline. See the [semantic contract](semantic-contract.md).

## Execution and observed results

Executed locally on 30 December 2026 with Typst 0.15.0, Poppler 26.02.0, Python 3, Pillow, JSON Schema and macOS PDFKit via Swift 6.4.4. All mathematical source and narration content are original AI-authored development material from the current session. No external generation provider or learner participated. The fixed drafting instruction was to describe the current formula using only its preceding source, preserve its computation and meaning, vary access and familiarity according to the indicated profile, and spell Greek letters and operations as words. The context and purpose are authored from the source, with an explicit evidence list. Arbitrary semantic retrieval has not been automated.

```sh
make m02-reader-pipeline  # build source, select, assemble and render outputs
make check                # validate the actual schema instance, source/order and outputs
```

The selector uses each displayed equation number and the centered line geometry of this fixture. The raw extractor emits the first fraction as separate numerator, central equation and denominator fragments. The verified authored formula structure is retained apart from that extraction. The selector locates both regions, gathers the earlier source prose directly from the PDF, and records the prior formula fragments where applicable. The two prefixes are P1 and P1, F1, P2. The earlier mean is required when interpreting the second formula. Every context claim points only to one or more of those permitted IDs. The selected copy preserves the source text, and PDFKit verified two persisted annotations. Both calculations were independently checked: the mean is four and the signed difference is two.

The matched beginner profiles differ in page access only. The visual reading refers to the numerator and denominator as locations in the displayed fraction. The nonvisual reading expresses the same arithmetic operation in execution order without relying on the display. A compact third profile varies mathematical familiarity and requested detail. Spatial concepts are part of mathematics and can be stated in a self-contained way. Visual page-dependent directions are a choice conditioned on access. The profile is an input to the generator, while only the selected spoken text enters the clean export. This separation also allows user preference changes without modifying the PDF or its mathematical evidence.

The clean text is checked for absence of Greek or mathematical glyphs and operators, and against the two chosen scripts in source order. The six readings were verified as text records and the PDF displays inspected. P1 and P2 contain stated-goal cues. The contextual writer purposes are LLM-generated hypotheses grounded by those quotes. The schema also supports unknown purpose.

## Revision: fit each replacement into the surrounding prose

The prior version (commit `e17819e`) treated the selected formula's spoken output too much like a standalone explanation. In F1 the preceding paragraph already says the Greek letter mu names the arithmetic mean. The earlier audio-beginner transcript repeated the symbol definition at its end. The next paragraph introduced the new symbol delta, making the transition redundant. The same issue repeated the delta definition in F2.

The revised packet includes the `editorial_context` field, derived from actual neighboring PDF regions. It stores the last preceding sentence, the first following sentence and the extracted following prose region when one exists. This field has the explicitly restricted scope `editorial-cohesion-only`. The next paragraph can constrain phrasing, transition and duplication. The mathematical assumptions, symbol bindings and proof claims still use only permitted preceding evidence. Fixture-specific sentence splitting handles the simple sentence punctuation in this original passage.

The drafting instruction for the revised candidates is to replace the formula as if writing the next natural part of the author's paragraph, preserve the mathematical claim, avoid restating concepts and notation already defined in the surrounding prose, and keep the transition into the following sentence natural. Distinguish the visual and audio-only profiles where a page cue actually helps.

| Target / profile | Previous words | Revised words |
| --- | ---: | ---: |
| F1 visual beginner | 49 | 23 |
| F1 audio beginner | 37 | 18 |
| F1 familiar audio | 20 | 12 |
| F2 visual beginner | 40 | 22 |
| F2 audio beginner | 39 | 15 |
| F2 familiar audio | 17 | 9 |

In the audio-beginner clean copy, the actual transition now reads:

> Add the counts and divide by the number of friends.
>
> **The total is twelve books. Sharing those twelve books equally among three friends gives four books per friend.**
>
> We can now compare Cleo's count with the mean.

F2 likewise follows its existing definition and question with the calculation and conclusion. Its replacement is “Taking four away from six leaves two. Cleo read two books more than the average.”

The original source prose and formula are preserved. The selected model-written bodies fell from 76 to 33 replacement words in the two formulas. The later reference-cue revision adds four tool-rendered words total to identify the two source equations. The regression check now verifies that the two symbol-introduction phrases occur exactly once in each assembled reading profile. This checks the observed duplication specifically. General editorial fluency and mathematical fidelity require separate review. All revised outputs are authored, and quantitative learner benefit remains untested.

## Research decision pending

This prototype demonstrates the proposed artifact structure and local pipeline on a controlled, numbered one-page document. Formula selection for unnumbered, inline, scanned or multi-column mathematical material, semantic context selection from unknown documents, missing prerequisite knowledge and independent fidelity or learning assessment remain unresolved. A future evaluation should vary page access independently of prior knowledge and goal, and ask readers to perform the same arithmetic or explain the concept with the corresponding transcript.

🤖 AI author of sample, code, context annotations and analysis: Codex (OpenAI).

The instance field `selected_clean_profile` controls the independent clean export. It defaults to `audio-beginner`. The selection is validated against the profile records and requires a profile whose scripts do not depend on page cues. The alternate concise profile is also available.

Packet schema v2 records typed claim IDs, source-stated or derived status, normalized expressions, derivation warrants, target scope, exact evidence quotes with machine-resolved offsets, LLM intention hypotheses and explicit audio delivery parameters. The automatic semantic runner is implemented in `semantic.py`, with the report validated against `semantic-run.schema.json`. Preflight passes, but live model calls could not be executed because the local model list is empty. Deterministic verification and output production are executed for the authored fixture.

A short source-reference cue is inserted by the renderer before each replacement. The default start-only policy produces “Equation one.” and “Equation two.”, derived from verified equation numbers. The profile parameter `boundary_cues` can also request `start-end` (explicit closing cue) or `none`. The exact body, cues and assembled spoken text are separate schema fields. This adds four spoken words in the default two-formula sample and requires no model generation for the cues.
