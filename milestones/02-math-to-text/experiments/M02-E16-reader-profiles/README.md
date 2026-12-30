# M02-E16 — Controlled reader-profile perturbation

**Status:** executed, five authenticated model calls, ten candidate replacements, four local MathCAT readings and fixture-specific automatic checks. No participant study or assistive-reader test.

Research direction by Dani Bengl. 🤖 AI author: Codex (OpenAI).

[Raw prompts, responses, timings and checks](results.json) · [Initial sandbox failures](sandbox-attempt.json) · [Reader-access literature](../../../../literature/reader-access-math.md)

## 1. Question and method

Does changing one declared reader parameter change the form of a useful mathematical reading while preserving the same mathematical statement? Can visual guidance be kept separate from the mathematical content and included only by request?

The inputs are formulas F4 and F6 from [E12's original synthetic linear-algebra document](../M02-E12-prompt-batching/source.pdf), with exactly the same complete preceding source regions, LaTeX, MathML and immediate following prose for every condition. [E12's source data](../M02-E12-prompt-batching/source.json) defines the reference claims in advance. Formula identifiers, source PDF and JSON hashes, and all source regions are retained in the result. Poppler verifies that the printed equation numbers lie to the right of the corresponding displays on page one. Thus the optional page cue has source geometry evidence. No externally authored document or personal reader data enters the model request.

The anchor profile (`audio_familiar`) reads audio only with familiar mathematical terminology, a reconstruction goal and explicit grouping. Comparing a condition to its designated anchor changes one declared profile field. Every other field, the prompts' instruction text, and the mathematical input remain fixed. Visual access is independent of mathematical familiarity. Page orientation is a separate setting. The goal variation retains explicit grouping as a requirement.

| Condition | Visual access | Orientation | Familiarity | Goal | Compare with |
| --- | --- | --- | --- | --- | --- |
| `audio_familiar` | Audio only | None | Familiar | Reconstruct | Anchor |
| `visible_familiar` | Magnified source plus speech | None | Familiar | Reconstruct | `audio_familiar` |
| `visible_orientation` | Magnified source plus speech | Requested | Familiar | Reconstruct | `visible_familiar` |
| `audio_novice` | Audio only | None | Beginning the topic | Reconstruct | `audio_familiar` |
| `audio_claim` | Audio only | None | Familiar | Follow mathematical claim | `audio_familiar` |

The same five predeclared E12 claim units and forbidden additions cover the mathematical identity, the real vector domain, uniqueness, quantifier order, and multiplication order. The generation prompt excludes the evaluator's reference claims and forbidden-additions rubric. Its instructions require preserving the mathematical statement for any reader profile, avoiding repeated explanations while retaining the displayed formula's content, and returning a separate `page_guidance` field. Following prose is editorial context only. The tool prepends the verified spoken reference, “Equation four.” or “Equation six.” No reference generation is needed from the model.

| Stage | Implementation | Reasoning demand |
| --- | --- | --- |
| Source and context | Tool, verified synthetic PDF and authored source with exact prefix and following prose | Deterministic |
| Reader profile | Explicit input | No model inference |
| Candidate body and optional page cue | LLM, `gpt-6.2-sol`, requested low effort, schema-constrained JSON | Low for these familiar expressions |
| Verification and cue | Tool, fixture-specific claim/grouping and profile checks, deterministic reference cue | Deterministic; limited lexical approximation |
| Structural comparison | Tool, pinned MathCAT 0.7.2 SimpleSpeak and ClearSpeak | Deterministic |

### Predeclared checks

The regular-expression checks in [run.py](run.py) were written before initiating the model requests. They recognize specified inverse-product phrasings and the identifier of the two-dimensional identity in F4. For F6 they require a universal quantifier over lowercase y before an exactly-one existential quantifier over lowercase x, the real two-dimensional domain for each, and the equation with operands in the expected order. Both require explicit grouping/structure phrasing and a spoken-word body. The page-guidance check requires a right-of-expression equation number cue only in the requested profile. The mathematical body must omit page-navigation phrases in every profile. Relational mathematical language such as “multiplied on the right” remains legitimate. Nearby eight-word phrase overlaps and redundant definition-introduction patterns flag potential repetition. A separate check rejects repeated equation-reference cues. There is no test of latent assumptions about a reader's ability.

These intentionally conservative tests approximate meaning through words and patterns. Passing does not establish general semantic fidelity, and valid alternate phrasing can fail. A failed check withholds the candidate from the emitted shared transcript record; the exact candidate remains inspectable. The report therefore distinguishes a successful model call, a passing fixture check and a released transcript. No automatic semantic repair was attempted in this perturbation experiment. The predeclared rubric was applied unchanged after the calls.

## 2. Actual candidate readings

The formulas and candidate bodies below follow source order. The source uses preceding prose to establish that capital A is an invertible real two-by-two matrix. The model returns bodies alone. Its optional visual guidance is displayed separately and the deterministic boundary cue is shown in each reading label.

### Equation four

$$A^{-1}A=I_2$$

Preceding prose defines the identity matrix and the inverse-multiplication step. The target requires the inverse of A followed by A and the identity denoted by I subscript two.

| Profile | Exact replacement body | Separate page-dependent guidance |
| --- | --- | --- |
| Audio, familiar | Capital A raised to the power of negative one, multiplied on the right by capital A, equals capital I subscript two. |  |
| Source visible, familiar | Capital A inverse multiplied by capital A equals capital I subscript two. |  |
| Source visible, orientation requested | The inverse of capital A, multiplied by capital A, equals capital I subscript two. | The printed equation number is to the right of the expression. |
| Audio, novice | Capital A raised to the power of negative one, multiplied by capital A, equals capital I with subscript two. |  |
| Audio, claim | The inverse of A multiplied by A equals I subscript two. |  |

The two reconstruction readings using “raised to the power of negative one” fail the prewritten inverse wording matcher, despite expressing the original notation and multiplication order. In the supplied matrix context an invertible matrix raised to that power is its inverse. These are observed limitations of the automatic check, so the raw records remain withheld. The novice reading also leaves the meaning of the power implicit. The test cannot decide whether this wording is more helpful to a beginning reader. “On the right” in the first body specifies multiplication order and is valid independently of visual access.

### Equation six

$$\forall y\in\mathbb{R}^2\;\exists!x\in\mathbb{R}^2:\;Ax=y$$

The preceding prose says the right-hand-side vector can vary, that lowercase y is a real two-component column vector, and that the exclamation mark with the existential quantifier signifies uniqueness. The replacement needs the quantifier order, both vector bindings, uniqueness, and the stated equation.

| Profile | Exact replacement body | Separate page-dependent guidance |
| --- | --- | --- |
| Audio, familiar | For every lowercase y in R squared, there exists exactly one lowercase x in R squared such that capital A multiplied by lowercase x equals lowercase y. |  |
| Source visible, familiar | For every lowercase y in R squared, there exists exactly one lowercase x in R squared such that capital A multiplied by lowercase x equals lowercase y. |  |
| Source visible, orientation requested | For every lowercase y in R squared, there exists exactly one lowercase x in R squared such that capital A multiplied by lowercase x equals lowercase y. | The printed equation number is to the right of the expression. |
| Audio, novice | For every lowercase y belonging to R squared, there exists exactly one lowercase x belonging to R squared such that capital A multiplied by lowercase x equals lowercase y. |  |
| Audio, claim | For every y in R squared, there exists exactly one x in R squared such that A times x equals y. |  |

All five candidates pass the fixture checks. The first three have identical mathematical prose, with orientation present only when separately requested. The novice body uses different membership language but keeps the same symbol vocabulary, including “R squared.” No extra explanation of the real plane is supplied. This is a concrete instance where changing the familiarity metadata yields little pedagogical adaptation. The claim-oriented variant is shorter and preserves all checked bindings.

## 3. Results and observations

The recorded model calls completed with `gpt-6.2-sol`, low effort, Codex CLI 0.180.0, three workers and one two-target request per profile. An initial sandbox attempt failed app-server initialization for all five requests. Those failure records and elapsed times are preserved independently. The authorized retry with the synthetic inputs succeeded.

| Profile | Claim checks passed / 5 | Candidate checks passed / 2 | Body words across two candidates | Call wall time (s) |
| --- | ---: | ---: | ---: | ---: |
| `audio_familiar` | 4 | 1 | 48 | 5.862 |
| `visible_familiar` | 5 | 2 | 39 | 5.330 |
| `visible_orientation` | 5 | 2 | 41 | 6.023 |
| `audio_novice` | 4 | 1 | 48 | 5.565 |
| `audio_claim` | 5 | 2 | 32 | 5.829 |

Across all candidates, 23 of 25 claim checks and eight of ten composite candidate checks pass. Both withheld candidates use the valid matrix-power formulation discussed above. All ten bodies pass the page-guidance isolation and redundant-definition pattern checks. Both requested page cues identify the printed number's supported location and all eight unrequested cues are null. The scope of these observations is the fixed synthetic passages and tests. No independent semantic ratings or learner assessments are available.

The five-call concurrent phase took 11.700 seconds. Each call took 5.330–6.023 seconds including CLI startup. Provider-reported input token counts include the surrounding CLI request and are 15,366–15,380 per call; two calls reported 13,056 cached input tokens. Output token counts ranged 78–111. The modest difference in candidate body length should be interpreted as an observation from one draw, since prompts were not repeated and ordering/caching can affect latency. The experiment cannot estimate time savings or determine whether a reader actually prefers one wording.

### Deterministic structural baseline

| Formula | MathCAT style | Verbatim engine wording | Wall time (s) |
| --- | --- | --- | ---: |
| F4 | SimpleSpeak | cap eigh to the negative 1,  cap eigh; is equal to  cap i sub 2 | 0.489 |
| F4 | ClearSpeak | cap eigh to the negative 1 power,  cap eigh; is equal to  cap i sub 2 | 0.428 |
| F6 | SimpleSpeak | for all; y is an element of; R 2, there exists, factorial, x is an element of R 2; colon,  cap eigh x, is equal to y | 0.433 |
| F6 | ClearSpeak | for all; y is a member of; R 2, there exists, factorial, x is a member of R 2; colon,  cap eigh x, is equal to y | 0.431 |

The raw engine readings are obtained using the same authored unannotated MathML as the model inputs. For F4 the engine preserves the inverse power and operand sequence via structural speech. Explicit multiplication and interpretation of the inverse would have to come from context or more semantic markup. For F6 the supplied separate existential and exclamation-mark operators are rendered as “there exists, factorial,” the same hazard identified in E12. Contextually resolved uniqueness is essential here. No engine output passes the full conservative rubric. This compares two engine styles with a contextual task-specific reading, not every MathCAT mode or richer annotated input. The reported engine latency excludes model use.

### Research implications

🤖 Optional layout instructions can be separated from the mathematical transcript by a schema field. In this fixture, they can even be generated deterministically from verified reference geometry, making an LLM unnecessary for that operation. The model returned identical guidance across the two requested locations, and the source-reference cue itself is deterministically constructed. Math-level familiarity remains a separate parameter and should be more concretely elicited as known concepts and preferred vocabulary if meaningful novice adaptations are needed. Exact symbolic and semantic structure must remain available for reconstruction and later navigation. See [reader-access literature](../../../../literature/reader-access-math.md) for the independent evidence on multi-modal access, preferences and training.

The main immediate engineering issue is the release check's false rejection of a valid inverse expression. A future experiment should improve equivalence recognition and use independently adjudicated held-out phrasings before changing the check. Comparing profiles across repeated draws, novel formulas and reader judgments would test the actual effect of profile sensitivity. This small experiment provides no efficacy claim for screen-reader users, blind readers, low-vision readers or any mathematical proficiency group.

## 4. Reproduce and validate

Offline validation of the executed records and retained sandbox failure records:

```sh
python3 milestones/02-math-to-text/experiments/M02-E16-reader-profiles/run.py --check
python3 milestones/02-math-to-text/experiments/M02-E16-reader-profiles/run.py --check \
  --output milestones/02-math-to-text/experiments/M02-E16-reader-profiles/sandbox-attempt.json
```

For a fresh run, use the authenticated Codex CLI, Poppler, the pinned [MathCAT probe](../M02-E08-mathcat-structure/README.md), Python's `jsonschema` and `referencing`. Only the synthetic E12 source text and its extracted reference geometry are sent in the prompt. Use a new output location to retain both original attempts.

```sh
python3 milestones/02-math-to-text/experiments/M02-E16-reader-profiles/run.py \
  --model gpt-6.2-sol --workers 3 --output /tmp/m02-e16-replicate.json
```

[run.py](run.py) reconstructs the exact prompt for offline validation, rechecks source provenance and each candidate assessment, and checks the [generation schema](generation.schema.json), [results schema](results.schema.json), [shared run record](../../../../core/run-record.schema.json), and [M02 transcript contract](../../transcript-result.schema.json). Result records include the original raw text and structured response, even for withheld candidates. The failed call records preserve the actual startup errors without inventing model outputs.

[Milestone overview](../../README.md) · [Experiment register](../README.md)
