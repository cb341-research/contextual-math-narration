# M02-E05 — Context in a sustained linear algebra exposition

Research direction: Dani Bengl. 🤖 AI author and reviewer: Codex (OpenAI).

| Field | Value |
| --- | --- |
| Status | Exploratory authored comparison |
| Stage | Contextual grounding and discourse-level transcription |
| Protocol | 29 December 2026, v1 |
| Independent reviewer | Pending |
| Dependencies | M02-E02, M02-E04; Mejía-Ramos et al. (2012), Leron (1983), Hodds et al. (2014) |

## Question and hypothesis

How does the amount and relevance of preceding context change what a useful spoken explanation can convey across a complete mathematical argument? We hypothesize that local structure supports reconstruction, nearby definitions support symbol grounding, and a longer mathematical prefix supports the purpose and justification of an inference. A longer prefix may also induce redundant or irrelevant explanations.

## Design (recorded before drafting the responses)

The original [source passage](passage.typ) is a connected undergraduate treatment of least squares, projection, a numerical example and change of basis. English, with the mathematical document visible. The experimental unit is a target block within the exposition. Compare four targets (T1–T4) under three fixed prefix conditions:

| Condition | Input |
| --- | --- |
| C0 | Target only |
| C1 | Immediately preceding source block plus target |
| C2 | All source blocks through the target, in reading order |

The precise inputs (in source order) are:

| Target | C0 | C1 | C2 |
| --- | --- | --- | --- |
| T1 | T1 | S2, T1 | S1, S2, T1 |
| T2 | T2 | S3, T2 | S1, S2, T1, S3, T2 |
| T3 | T3 | S4, T3 | S1, S2, T1, S3, T2, S4, T3 |
| T4 | T4 | S6, T4 | S1, S2, T1, S3, T2, S4, T3, S5, S6, T4 |

A matched control replaces the preceding context of T3 with a second linear map onto the same subspace, projecting along a prescribed complement. Its algebraic target and immediate predecessor are identical. The alternative C2 input is A1, S4, T3. Compare its C2 reading with the original C2 reading. The condition tests whether the same symbolic assertion can serve different mathematical purposes. The target has no access to later source blocks in any condition.

Fixed instruction for the context comparison (apply to each indicated input):

> Produce a short natural-language narration for the final target block of this linear algebra passage. Assume the listener is reading the displayed mathematics at the same time. Use the supplied preceding material to ground symbols and explain the mathematical role of the target. Preserve its assumptions, operations and conclusion. If the context is insufficient, retain the symbolic reading and indicate the unresolved meaning. Avoid announcing a future result or adding an exercise. Write a self-contained paragraph of at most 100 words.

A second comparison uses the entire sequence, processing blocks in order. Write two continuous scripts for the same source: a formula-led reading retaining numerical and symbolic steps, and a context-led reading explaining the role of those steps while the reader follows the displayed equations. The fixed instruction is:

> Narrate the passage in source order for a sighted undergraduate who is learning least squares. Use only what has appeared up to the current block. For the formula-led version, make every displayed computation recoverable; for the context-led version, use the visible source to direct attention, keep references explicit, and explain why each step matters. Preserve hypotheses and mark any optional pedagogical prompt separately.

Review each target against a fixed list of claim units. Record preserved, omitted, distorted or explicitly unresolved units, with special attention to semantic additions unsupported by the supplied window. Keep observed claim coverage separate from learner comprehension. The exploratory comparison is sufficient when the complete source, exact conditions, actual drafted scripts, and mathematical analysis can be inspected. It is not designed to estimate model accuracy or a learning effect.

## Execution and provenance

Local Ollama was queried using `ollama list` on 29 December 2026. Client version 0.40.14; the local service replied with an empty installed-model list. No model downloads or external requests were made. The comparisons use Codex-authored candidate outputs in this session. Each window is enacted by restricting the evidence used in its authored response. The author saw the complete design; there is no independent model sampling, concealment or blind evaluation. This is a qualitative development experiment. No provider benchmarking or learner trial was run.

The PDF is built from Typst 0.15.0 using `make m02-examples`. The test uses Python's standard-library rational arithmetic. Local service discovery required access to localhost; only the model list was requested. There were no generation parameters such as temperature or seed applied to the authored readings.

Source and output SHA-256 hashes (UTF-8 source files, v1):

| File | SHA-256 |
| --- | --- |
| [passage.typ](passage.typ) | `e675a08d4b1d64bd4778872c46f15cca2d49619ac2d8fddafbb67177c0c6646e` |
| [responses.txt](responses.txt) | `c47792ee619674b4d83dd6b74d01c52056ab07c37c4b91144cdcca303b3772bb` |
| [formula-led.txt](formula-led.txt) | `bbb2787b2aafd2d161f1808cf26cbb5b6f164c3d4b484bb9b1fcd6b50e16f291` |
| [context-led.txt](context-led.txt) | `a34162088678c38ac2ba397d4acf91fb93c340c94ae350556111f7ce3d68e048` |

## Actual outputs and observations

- [13 short responses](responses.txt), ordered by target and context.
- [Formula-led script](formula-led.txt), 11 blocks, 610 words.
- [Context-led script](context-led.txt), 11 blocks, 752 words.
- [Revised academic write-up](../../examples/examples.pdf), including the entire source, all outputs, diagrams and clickable literature references. Each source block is directly followed by its labelled transcripts, with C0–C2 responses at the corresponding target.

The 13 responses contain 35–85 words each. The [exact-arithmetic and structure check](check.py) verifies the Gram matrix, normal-equation solution, residual, basis transformation, orthogonal and oblique projection properties, matched numerical example, and transfer calculation. Run `python3 milestones/02-math-to-text/experiments/M02-E05-linear-algebra/check.py` or `make check` from the repository root.

### Retrospective claim review

The following precise units were identified from the source and reviewed after the candidate drafting. They refine the prewritten qualitative evaluation criterion and are explicitly retrospective. P = explicitly preserved, O = omitted, U = explicitly signaled unresolved. All conditions share the goal of source-visible narration; the units emphasize semantic grounding and warrants, with no separate test of exact equation reconstruction. U is an appropriate outcome when the source window lacks the required evidence.

| Target | Claim unit | C0 | C1 | C2 |
| --- | --- | --- | --- | --- |
| T1 | Solve the equation system via the inverse Gram matrix | P | P | P |
| T1 | Positive quadratic form establishes invertibility | P | P | P |
| T1 | Residual perpendicular to columns yields the system | O | P | P |
| T1 | Coefficients describe the unique closest point in U | U | U | P |
| T2 | Symmetry and reason from transposed factors | P | P | P |
| T2 | Kernel equals orthogonal complement, both directions | P | P | P |
| T2 | P is the nearest-point orthogonal projector | U | P | P |
| T2 | P originates in the least-squares/Gram computation | U | O | P |
| T3 | Applying P twice is equivalent to once | P | P | P |
| T3 | Every element of U is fixed | U | P | P |
| T3 | Image belongs to U and hence is fixed | U | U | P |
| T3 | The first application is orthogonal projection | U | O | P |
| T4 | New coefficients equal S inverse times old coefficients | P | P | P |
| T4 | Two coordinate lists yield the same ambient point | U | P | P |
| T4 | Extra basis-change factors cancel | P | P | P |
| T4 | Least-squares projector P is invariant | U | U | P |
| **Preserved** | 16 claim units per condition | **7** | **11** | **16** |
| **Omitted** | | 1 | 2 | 0 |
| **Unresolved** | | 8 | 3 | 0 |

C2 T1 explains the normal-equation solution while relying on the displayed factor order. It would be insufficient for exact formula reconstruction without visual access. T3 is especially diagnostic: S4 states the fixed-point property but only the earlier S3 provides the image inclusion needed for that proof. The oblique alternative returns the same idempotence explanation with a different map and geometry; it correctly avoids a nearest-point assertion and identifies the chosen direction W. Exact arithmetic checks show that the original squared residual length is 1/3 and the oblique squared residual length is 1. Both maps are idempotent, and only the orthogonal one is symmetric.

## Interpretation and review

The observed authored candidates exhibit three context functions: object grounding, inferential dependencies and discourse purpose. Nearby context can already establish some semantic meanings (T2); a longer prefix can supply essential warrants (T3) or the connection to earlier concepts (T4). The two continuous scripts permit comparison of formula reconstruction against integrated geometric and procedural guidance. Neither length nor claim coverage measures actual usefulness to learners.

The author had knowledge of the complete document and selected context windows intentionally. Therefore the observed counts are illustrations of possible readings under the conditions. A held-out provider study should supply each window independently and have a separate reviewer score outputs against a predeclared rubric. Learner evaluation should use the grounding, proof and transfer tasks proposed in the article. No independent reviewer or research-lead decision has yet been recorded.

🤖 AI-authored assessment: Codex (OpenAI).
