// AI author: Codex (OpenAI). Shared academic rendering template for the interim review.
#import "/docs/templates/academic-article.typ": academic-article, article-title
#show: academic-article.with(title: "M02 — Interim results and research question chain", numbering: none)
#show heading.where(level: 1): it => article-title(it.body)

= M02 --- Interim results and research question chain
<m02-interim-results-and-research-question-chain>
#strong[Zwischenresultate, 30 December 2026]

Research direction: Dani Bengl \ AI author: Codex (OpenAI)

This record captures the research direction developed through the M02 discussions and prototypes. The goal is a mathematically faithful, linear transcript of a mathematical document that a learner can read or hear. The primary motivating use is a sighted learner following mathematical text while listening. A self-contained nonvisual reading is another supported condition. M02 remains active.

The sequence below records what we have established, what is a design hypothesis, and the next evidence needed. The #link("meta/README.md")[research metadata] preserves the questions, model instructions and exact delegated literature prompt.

== 1. What should be transcribed?
<what-should-be-transcribed>
Mathematical discourse contains symbols, formulas, tables, diagrams, figures and prose. A formula is a compact presentation of an operation, relationship or argument. The equivalent spoken object may need a larger unit than a single symbol. A proof tree can express several dependencies, while a table cell acquires meaning from its row and column.

#strong[Intermediate result.] The #link("examples/catalogue.md")[interpretation catalogue] contains 43 families and 152 bilingual candidate readings, including diagrams and programming analogies. The current executable selector in #link("experiments/M02-E06-reader-aware-pipeline/README.md")[M02-E06] locates two numbered displayed equations. It retains their PDF rectangles, text fragments and preceding regions. General detection of inline mathematics, unnumbered formulas, scanned documents and other object classes remains open.

#strong[Expected result.] Every transcribable target has a stable document/object ID, a physical region, a logical reading position, a known or unresolved structure, and an associated source representation. The same interface should accept a formula, a proof fragment, a graph or a table region.

#strong[Next test.] Compare extraction and structure preservation for numbered and inline math, then selected non-formula object types.

== 2. What is the desired information content?
<what-is-the-desired-information-content>
A literal formula reading can preserve notation and order of operations. Semantic narration can describe the mathematical object. A procedural reading can help someone execute an algorithm, while a proof-oriented reading can connect an equation to its warrant. The same source can support several faithful readings for different purposes.

#strong[Intermediate result.] The #link("examples/breadth.pdf")[earlier breadth-oriented paper] produced 56 proposed readings and prompts over nine worked cases. The move to #link("examples/examples.pdf")[a sustained linear algebra passage] exposed the difference between symbol reconstruction and explaining a line's role in an argument. The equation expressing idempotence has the same algebraic meaning for an orthogonal and an oblique projector, whereas a closest-point explanation depends on the orthogonal context.

#strong[Expected result.] Specify the reading objective, then judge the transcript against source-supported claims necessary for that objective. This is also a programming analogy. Reading every instruction, explaining what an algorithm computes, and explaining its invariant are separate useful activities.

#strong[Next test.] Hold a passage fixed and vary the requested task. Compare structural reconstruction, interpretation, execution and proof justification. Use the proof-comprehension dimensions of #link("https://doi.org/10.1007/s10649-011-9349-7")[Mejía-Ramos et al.~(2012)] and the structured proof approach of #link("https://doi.org/10.2307/2975544")[Leron (1983)] as task-design evidence.

== 3. With what context should the target be transcribed?
<with-what-context-should-the-target-be-transcribed>
There are two context functions. Earlier discourse establishes symbols, assumptions, definitions and mathematical dependencies. Adjacent prose around the insertion determines grammatical fit, referents, and whether a definition would be needlessly repeated. The following prose may inform editorial continuity. Mathematical grounding uses earlier evidence only.

#strong[Intermediate result.] #link("experiments/M02-E05-linear-algebra/README.md")[M02-E05] compared four mathematical targets with target-only, local preceding and complete preceding windows, plus one matched alternative. The 13 short outputs and two full scripts are authored candidates. Their retrospective author audit preserved 7, 11 and 16 of 16 selected claim units across the three contexts. The comparison illustrates why dependency retrieval might matter. It does not estimate an independently sampled model's performance.

In M02-E06 the initial formula replacements repeated definitions already present in the prose. Adding local editorial boundaries and revising the model-written bodies reduced the two audio-beginner replacements from 76 to 33 words. The deterministic source-reference cues now add four spoken words in total. The source prose remains intact.

#strong[Expected result.] Retrieve the minimum sufficient preceding evidence for the intended claims, then use the adjacent source sentences to produce a coherent insertion. Avoid unnecessarily repeating material the reader has already read or heard.

#strong[Next test.] Compare target only, immediately preceding text, full prefix and dependency-selected prefix, with a separate controlled editorial before/after condition. Score fidelity, deferral and repetition independently.

== 4. How do we extract assumptions, definitions and writer intention?
<how-do-we-extract-assumptions-definitions-and-writer-intention>
A transcript has to preserve active hypotheses and scope. Previous text can define a symbol, constrain its domain, establish a result or rebind it. A model may infer why the writer introduced an expression, but this communicative hypothesis is distinct from the mathematical evidence.

#strong[Intermediate result.] The #link("experiments/M02-E06-reader-aware-pipeline/packets.json")[semantic packet] contains typed claims with IDs and target scope, source-stated/derived/unresolved status, normalized expressions, derivation warrants and exact quotes. The tool resolves the quotes to character offsets and actual preceding source regions. The #link("experiments/M02-E06-reader-aware-pipeline/packets.schema.json")[schema] validates the records. Writer intention is explicitly an LLM hypothesis backed by a cue, even when the source contains a stated goal.

#strong[Expected result.] Given the target and ordered prefix, a grounding procedure proposes a compact set of relevant, source-linked claims. Rules can retrieve possible definitions, conditions and references. Model reasoning selects, disambiguates and normalizes the necessary claims. Unresolved grounding remains explicit.

#strong[Next test.] Compare prefix retrieval, scoped definition/rule indexes and LLM grounding on cases with rebinding, conflicting definitions and implicit prerequisites. Verify inferred claims independently. See the #link("experiments/M02-E06-reader-aware-pipeline/semantic-contract.md")[semantic contract and exact prompts].

== 5. How does the transcript differ between readers and participants?
<how-does-the-transcript-differ-between-readers-and-participants>
Visual access, mathematical background, specific prior knowledge, reading objective, preferred detail and reading mode are independent variables. Audio-only means a reader hears the source prose and replacements in sequence without seeing the source page. A visual reader can use location cues to follow the displayed representation. Both readers may have the same mathematical background.

#strong[Intermediate result.] The beginner fixture uses three declared profiles: visual beginner, audio-only beginner, and mathematically familiar concise audio. They yield six authored replacements across two formulas. The packet specifies delivery mode, page-cue permission, context mode, knowledge and requested concept explanations. The default unknown-access reading should avoid display-dependent cues. It can still express mathematical spatial relations.

#strong[Expected result.] A transcript uses only the guidance and explanatory depth needed by the specified reader and task. A concise familiar-reader script and a fuller accessible beginner script can preserve the same mathematical claim. A visual guidance condition can direct attention to the numerator, a graph line, or a cell without requiring the nonvisual script to use a page reference.

#strong[Next test.] Match participants on prior knowledge and reading objective while varying page access or source-linked guidance. Compare task performance and preference separately. Vary knowledge and detail in further conditions. Human participation belongs to research evaluation, while operational generation and verification are automated.

== 6. What reasoning effort is required?
<what-reasoning-effort-is-required>
The pipeline is decomposed by the work it must perform. A deterministic tool can locate regions, extract text and coordinates, gather ordered prefix and adjacent prose, check quote provenance, validate structured data, perform known arithmetic, insert reference cues and render outputs. Model calls are useful where meaning or explanation must be inferred.

#strong[Intermediate result.] The #link("experiments/M02-E06-reader-aware-pipeline/pipeline.pdf")[pipeline flowchart] labels tool, reader input and LLM stages. The local #link("experiments/M02-E06-reader-aware-pipeline/semantic.py")[semantic runner] defines separate grounding, realization and automatic verification calls. Its preflight validates schema, actual quoted evidence and failure decisions. It was possible to execute the deterministic fixture checks. No local Ollama model was installed for live semantic calls.

#strong[Expected allocation.] Low reasoning for direct definitions or verbalizing a resolved expression. Medium for reader-appropriate explanations and cohesive realization. High for ambiguous meanings, nonlocal proof dependencies, inferred writer purpose and independent semantic verification. These are routing hypotheses rather than measured token budgets.

#strong[Next test.] Record actual accuracy, token use, runtime and deferrals across models and reasoning settings. Compare a high-effort one-stage model with a grounded, lower-effort realizer plus a separate verifier. Automatically repair or withhold unreliable outputs.

== 7. How should the transcript be introduced and embedded?
<how-should-the-transcript-be-introduced-and-embedded>
A spoken insertion can fit the document's ordinary prose, or it can be a separate description associated with a labelled equation or figure. The visible review representation, clean reading text and actual embedding mechanism serve different purposes.

#strong[Intermediate result.] M02-E06 produces three related outputs using the same packet.

- #link("experiments/M02-E06-reader-aware-pipeline/inline.pdf")[Inline context packet] with assumptions, context, purpose hypothesis, reader parameters, original boxed expression and alternative readings.
- #link("experiments/M02-E06-reader-aware-pipeline/diff.pdf")[Red/green diff] showing the formula removed and the selected spoken replacement inserted.
- #link("experiments/M02-E06-reader-aware-pipeline/clean.pdf")[Clean reading copy] and #link("experiments/M02-E06-reader-aware-pipeline/clean.txt")[plain text] with the replacement integrated into continuous prose. The PDF visually boxes the replacement. Greek letters, numbers and operators are spoken as words.

The tool can prepend "Equation one." from the verified source label. An explicit end cue is optional. The generated body remains independent of the cue.

#strong[Expected result.] Separate three placement policies: embedded replacement in reading order, attached description identified by the object label, or localized guidance while looking at the original. For a long table or complex figure, a short introduction with an optional extended description may be more usable than inserting every detail into one long uninterrupted passage.

#strong[Next test.] Compare these layouts with identical mathematical or visual content. The actual PDF injection, tagging, metadata and Zotero playback compatibility are downstream M04 investigations. W3C guidance on #link("https://www.w3.org/WAI/tutorials/images/complex/")[describing complex images] and #link("https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF3")[PDF reading order] supplies relevant document-structure techniques. It does not establish how a particular reader application will play our transcript.

== 8. What counts as a successful transcript experiment?
<what-counts-as-a-successful-transcript-experiment>
The immediate M02 question is fidelity of mathematical document-to-text transformation. The further pedagogical question is whether the learner comprehends or uses the material more successfully when reading with the transcript. Quality and usefulness need separate outcomes.

#strong[Intermediate result.] The local command `make check` validates the corpus, actual schema instances, the E05 exact arithmetic check, and the E06 fixture provenance, claims, profiles, source labels and extracted reading order. E06's semantic runner preflight and automated rejection tests pass. The existing prototype does not provide an independent provider accuracy estimate, a measured reasoning budget or a learner-comprehension result.

#strong[Expected result.] A faithful output preserves required hypotheses, relations, quantities, grouping and scope, or explicitly signals insufficient evidence. A useful output fits the declared reading task and supports comprehension without duplicating nearby prose. Operational verification is automatic with bounded repair and withholding. Independent research assessment can evaluate its accuracy separately.

#strong[Next test.] Execute M02-E01--E04 and live provider comparisons for E05--E06. Use held-out bilingual mathematical passages in M03. For later comprehension studies compare source reading, faithful narration and task-guided narration with controlled pacing and prior knowledge. The #link("../../literature/pedagogy.md")[pedagogical literature guide] records practical teaching and listening-reading evidence. In particular, #link("https://doi.org/10.5951/jresematheduc.45.1.0062")[Hodds et al.~(2014)] study self-explanation training. #link("https://files.eric.ed.gov/fulltext/EJ1403866.pdf")[Clinton-Lisell (2023)] examines simultaneous reading and listening primarily for ordinary text, leaving advanced mathematics open.

== 9. Can this generalize to annotation of figures, graphs and tables?
<can-this-generalize-to-annotation-of-figures-graphs-and-tables>
The object-independent interface is a plausible extension. A source region and its structured representation can be paired with context, evidence-linked claims, a guessed communicative purpose, reader parameters and a chosen natural-language description. The mathematics-specific interpretation stage changes with representation.

#strong[Intermediate result.] M02 has authored diagram, graph and table candidates in the existing catalogue. The PDF prototype executes formula selection and preceding-context extraction. It has not executed automatic discovery, extraction or annotation of arbitrary scientific figures, graphs or tables.

The relevant research already treats natural language and visual representations together. Hoque and Islam (2025) organize visualization text generation around why, what, how, where and when, a close parallel to this question chain. #link("https://doi.org/10.1111/cgf.15266")[Survey]. Lundgard and Satyanarayan (2022) distinguish graphical construction, statistical relationships, interpreted patterns and domain-specific insights, and report differing usefulness preferences among their sighted and blind participants. #link("https://doi.org/10.1109/TVCG.2021.3114770")[Four-level model]. These design distinctions reinforce the relevance of profile and purpose-conditioned narration.

Other directly relevant work includes #link("https://doi.org/10.5715/jnlp.31.1140")[SciCap+ (Yang et al., 2024)], which studies figure captioning with document paragraphs that mention the figure, and #link("https://doi.org/10.18653/v1/2023.acl-long.401")[VisText (Tang et al., 2023)], which compares chart representations including a data table, scene graph and bitmap. #link("https://doi.org/10.18653/v1/2020.emnlp-main.89")[ToTTo (Parikh et al., 2020)] provides highlighted table cells as the condition for a natural-language description. #link("https://doi.org/10.1109/TVCG.2022.3209383")[Striking a Balance (Stokes et al., 2023)] examines text placement and semantic content in visual charts.

#strong[Expected result.] A figure can be described structurally, by its supported numerical data, by its relationships or by its role in the author's argument. A table description should retain header relationships, units and uncertainty. Context may establish the meaning of graph edges, plot axes or the scope of a finding. Specific numerical and relational claims should retain region, axis, mark or cell evidence. Model-inferred domain insights must be marked as such. Exact values should be drawn from backing data when available, with uncertainty retained when read from an image.

#strong[Next test --- M02-E07, proposed.] The #link("experiments/M02-E07-visual-object-transcription/README.md")[visual-object experiment plan] specifies chart, table and diagram comparisons. Use source objects and highlighted subregions, with raw images versus known underlying structure, target-only versus preceding-context conditions, reader modes and alternative text placements. Test a claim-level audit before measuring study-task usefulness. The #link("../../literature/visual-annotation.md")[visual annotation literature review] records the supporting sources, evidence scope and transfer hypotheses. No M02-E07 provider or learner study has been run.

== 10. What can an established structural speech engine provide?
<what-can-an-established-structural-speech-engine-provide>
#strong[Intermediate result.] #link("experiments/M02-E08-mathcat-structure/README.md")[M02-E08] calls MathCAT 0.7.2 locally on eight MathML inputs with both SimpleSpeak and ClearSpeak. All sixteen calls succeed. The quadratic-formula reading explicitly announces nested fraction and root boundaries in SimpleSpeak. Both styles preserve parentheses in the algebra cases. Raw speech contains pronunciation-oriented spelling, digits and pause punctuation. In the matched bar-notation probes both styles choose determinant by default, while explicit cardinality intent changes their output.

#link("https://doi.org/10.1007/s10649-025-10394-0")[Maffia, Manolino and Miragliotta (2025)], pp.~66--75, examine how one experienced blind solver reads and manipulates algebra through LaTeX, NVDA and a text editor. Their Figure 1 supplies four of the E08 formulas in LaTeX, Lambda and conventional notation. The study motivates distinguishing accessible expression reconstruction from identifying useful algebraic substructures. An optional hint about cancelling a repeated quantity can help a learner solve an equation, but might also disclose the reasoning the exercise asks the learner to discover.

#strong[Expected allocation.] With validated MathML, a deterministic MathCAT stage provides a structural reading. Earlier evidence may justify explicit semantic intent. Reader-conditioned realization adapts language, specificity and insertion into prose. Derived hints or explanations are optional according to the reader's declared goal, and require claim checks.

#strong[Next test.] Compare structural reconstruction, a plain-text realization and separately requested hints on matched algebraic tasks. Retain the original input, raw engine speech and final transcript. #link("experiments/M02-E08-mathcat-structure/index.html")[Formula comparison] · #link("../../core/mathcat.py")[Local adapter]. The engine stage is executed; automated document conversion, live semantic-model calls and learner outcomes remain untested.

== 11. How can an isolated equation request be structured and measured?
<how-can-an-isolated-equation-request-be-structured-and-measured>
#strong[Intermediate result.] #link("experiments/M02-E09-isolated-block/pipeline.pdf")[M02-E09] shows five consecutive stages: source, highlight, isolated extraction, LLM output and optional diff. The synthetic linear algebra source explicitly defines a field, a two-by-two invertible matrix and two column vectors. The target is the inverse-matrix solution formula. The tool recovers earlier source regions and the adjacent editorial text. The low-effort OpenAI Codex grounding call extracts seven typed assumptions, four previous statements and two writer-intention hypotheses. Exact quote validation succeeds. A deterministic tool creates a single equation request in XML and JSON.

The three realization calls (GPT-6.2-Sol) produced schema-conforming candidate bodies. Measured end-to-end wall times in seconds: grounding 23.695, XML/low 7.292, JSON/low 7.762, XML/high 12.987. These are single observations with differing runtime cache hits and concurrent realization calls. The #link("experiments/M02-E09-isolated-block/results.json")[exact prompts, schema and output record] retains measured tokens and latency per call. The author selected JSON/low for its explicit product order and vector terminology. Independent semantic review and repeated controlled timing remain to be tested.

#strong[Next test.] Compare compact typed structures with an unstructured prefix on matched targets. Validate types, premise scope, claim grounding, output fidelity and editorial fit; repeat latency measurements with controlled caching and model effort.

== 12. Which mathematical object is being transcribed, and which method should classify it?
<which-mathematical-object-is-being-transcribed-and-which-method-should-classify-it>
#strong[Intermediate result.] #link("experiments/M02-E10-object-classification/classification.pdf")[M02-E10] distinguishes the verified source reference, outer presentation structure, mathematical type and meaning, and discourse role. "Matrix three" is appropriate when Matrix 3 is the source label. An equation about a matrix can retain its equation reference while its description explains the matrix definition, property, or proof goal.

In a 19-case synthetic development pilot the deterministic MathML parser identifies all outer structures. On the six added challenges, context keyword rules match three meanings and one discourse role, while both actual Codex model conditions match all six meanings and roles. All source cues match after normalization; the mono model varied terminal punctuation. Three subject-type disagreements expose the need to distinguish the operand, result type and referenced object. The observed batch wall times are 24.799 s (mono) and 21.633 s (hybrid). A retrospective rule-first routing replay escalates 7 of 19 cases and preserves the hybrid scores. Repeated timing and actual conditional execution remain pending.

#strong[Expected allocation.] Deterministic geometry, layout and structural analysis can establish reference and presentation categories. Scoped declarations, symbolic rules and inexpensive supervised classifiers may handle direct definitions and common discourse roles. Escalate uncertain grounding, rebinding, implicit mathematical warrants and purpose-sensitive synthesis. A mono-model baseline captures joint context with few handoffs; a hybrid design offers inspectability, stable labels and scoped validation but may introduce cascading errors or sequential latency. Compare total claim fidelity, cost, coverage and reconstruction on held-out targets before selecting the architecture.

== 13. What does the simplest whole-document baseline achieve?
<what-does-the-simplest-whole-document-baseline-achieve>
#strong[Intermediate result.] #link("experiments/M02-E11-whole-document-baseline/baseline.pdf")[M02-E11] uses one plain-text instruction and one actual Codex call per original synthetic document. Each of the two source PDFs (E06 average and difference, E09 invertible linear system) is supplied as its complete 180 DPI full-page raster. No selected representation, context packet, or structured output schema is supplied. Both responses preserve surrounding prose, original author attribution, mathematical expressions and equation reference cues. The linear-system output is concise and uses the earlier prose to convey the solution's uniqueness. Measured CLI wall times are 9.942 s and 7.943 s, with different cache hits. Native PDF-file input remains untested.

#strong[Next test.] Use this direct whole-document method as a primary baseline for the hybrid approach on matched full documents, with repeated measurements and independent claim review, including longer expositions and ambiguities. The #link("experiments/M02-E11-whole-document-baseline/results.json")[exact prompt, inputs and outputs] and plain text reading copies are retained.

== Intermediate conclusion and next decision
<intermediate-conclusion-and-next-decision>
The project's present hypothesis is a reader-conditioned document-object-to-text transformation. The source object is located and structured, the mathematical meaning is grounded in prior evidence, the realization adapts to the reader and nearby prose, and deterministic tools assemble and verify the outputs. A separate model verifier handles semantic fidelity with automatic pass, repair or withholding. The formula prototype demonstrates the inspectable artifacts needed for this process.

The immediate priority is comparing direct whole-document transcription with the isolated context and MathCAT-assisted architecture on matched complete mathematical passages, then evaluating scope and fidelity independently. The proposed visual-object comparison can then test which parts of the existing abstraction transfer to figures, graphs and tables and which require representation-specific acquisition and claim types.

#strong[Status.] Active development and interim research formulation. Independent model and learner evidence remains to be collected.

#link("README.md")[Milestone overview] · #link("experiments/README.md")[Experiment register] · #link("meta/README.md")[Research metadata and prompts]
