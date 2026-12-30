# Semantic pipeline contract

🤖 AI author: Codex (OpenAI). Research direction by Dani Bengl. M02-E06, 30 December 2026.

The application takes a PDF and a declared reader configuration. Deterministic tools handle positioning, source-order extraction, quote matching, schema validation, checks and assembly. Three separate model calls perform semantic grounding, text generation and automated verification.

[Actual claim records](packets.json) · [Packet JSON Schema](packets.schema.json) · [Model run schema](semantic-run.schema.json) · [Local runner and exact prompts](semantic.py)

## Reader configuration

`audio-only` means the assembled prose and formula replacements are heard in order without relying on the source page. It specifies page access independently of mathematical knowledge.

| Parameter | Meaning and allowed values |
| --- | --- |
| `delivery_mode` | `audio-only` (no reliance on visible page) or `audio-with-visible-source` (the listener follows the page) |
| `visual_access` | `visual`, `nonvisual` or `unknown` |
| `allow_page_cues` | Boolean. False for audio-only or unknown page access. Mathematical spatial relationships can still be described explicitly. |
| `boundary_cues` | `start` (default, speak the verified label once), `start-end` (also speak a closing marker), or `none` |
| `context_mode` | `continuous-document`. Definitions and prior statements have already been read aloud or occur in the surrounding prose. |
| `math_familiarity` | `beginner`, `familiar` or `unknown`, independently of page access |
| `assumed_knowledge` / `explain_concepts` | Explicit lists of known mathematical concepts and concepts to explain |
| `goal` | Intended reading task, such as understanding the computation and meaning |
| `detail` | `step-by-step` or `concise` |
| `language` / `symbol_policy` | English in this fixture, with symbols rendered as spoken names or operations |
| `parameter_source` | `reader-selected`, `default` or `demonstration` |

For an unattended application without preferences, the proposed default is audio-only, unknown mathematical familiarity and visual access, no page cues, no assumed concepts, continuous-document mode and step-by-step explanations. These are explicit configuration defaults. The same PDF context can be reused for several profiles.

## Extracting assumptions and context

**Deterministic tool stage — no model reasoning.**

1. Locate the target formula and recover structured math where available.
2. Collect earlier source regions in order, with stable region IDs, page and PDF-point bounding boxes. Retain earlier verified formula structures.
3. Supply only the ordered prefix, earlier formula structures and the target formula to the grounding model. Retrieve the immediately following text separately for editorial fit.

A definition index can nominate explicit candidates such as quantifier domains, theorem hypotheses, conditional clauses and variable definitions. Selecting relevant active dependencies, interpreting implicit assumptions and resolving scope are model tasks when the structure does not determine the answer. This fixture executes PDF region selection and prefix collection. A generalized definition index is unimplemented.

**Grounding model — low for direct facts, high for scope or inferred dependencies.** Return JSON containing `assumptions`, `other_context` and `writer_intention`. For each claim include an ID and target scope, kind, source-stated/derived/unresolved status, ordinary-language claim, optional normalized ASCII mathematical expressions, exact quotations with region IDs, and a warrant for derived claims. The tool resolves the quoted source spans to actual PDF offsets and verifies them. Unresolved assumptions are labelled explicitly.

One actual assumption record from F1:


```json
{
  "text": "Each friend has equal weight. The divisor is three, which is nonzero.",
  "evidence": [
    "P1"
  ],
  "claim_id": "F1-A2",
  "scope_formula_id": "F1",
  "kind": "domain-constraint",
  "status": "derived",
  "normalized_expressions": [
    "weights = (1/3, 1/3, 1/3)",
    "n = 3 > 0"
  ],
  "derivation": "Equal sharing among three implies equal weights and a nonzero divisor.",
  "evidence_spans": [
    {
      "region_id": "P1",
      "start": 190,
      "end": 239,
      "quote": "if the total were shared equally among the three."
    }
  ]
}
```

The equal weighting and nonzero divisor are derived from equal sharing among three friends. The exact quoted source is mechanically verifiable. Whether the normalized claim is warranted remains a semantic question. The symbolic expressions are inspectable normalization, with their meaning grounded in source and prose. They are not formal executable proof terms.

Writer intention is an LLM hypothesis. A stated goal such as “We want one number…” is evidence for the inference. Even a strong cue does not convert the model's interpretation into a verified author intention. The model may mark its purpose hypothesis unknown when it lacks evidence.

## Source-reference cues

Short spoken labels identify where the replacement starts. The deterministic renderer uses the original printed label recovered by the locator. For this fixture it converts equation (1) to “Equation one.” and equation (2) to “Equation two.” The same label renderer supports a verified figure, table or formula label. Detection of figures and tables has yet to be implemented.

The default start-only cue adds two spoken words to each of these formulas. In closed mode, the renderer appends “End equation.”, which can help when a larger spoken mathematical block has an ambiguous boundary. No label is invented when the source has none. An unnumbered object can instead use a generic label such as “Formula.” The reader can disable cues completely. The original source stays visible in the review PDF.

Each transcript record separates the model-written body from the optional start cue, end cue and exact assembled spoken text. The tool inserts the cues after generation. The model does not spend output tokens reproducing verified equation labels or closing markers.

## Realization and automated verification

The realization model receives the grounded packet, target formula, declared profile and immediately surrounding prose. Low reasoning demand suits direct verbalization of a resolved expression. Medium supports reader adaptation and cohesion, and high supports complex mathematical explanations. Mathematical grounding remains prefix-only.

Verification is automated. The deterministic fixture checks validate schema, source hash, evidence order, exact quotes, arithmetic, symbol policy, repeated definitions and text ordering. A separate model call receives the source evidence, claims, target formula, profile and draft. It checks mathematical fidelity, assumption grounding, reader-parameter compliance and editorial coherence. Its machine-readable result has this shape:

```json
{
  "decision": "pass",
  "checks": {
    "math_fidelity": "pass",
    "assumption_grounding": "pass",
    "profile_compliance": "pass",
    "editorial_coherence": "pass"
  },
  "reason": "All required checks passed.",
  "repair_instruction": null
}
```

This is an illustrative response shape. On a real run the verifier may return repair or withhold, with failed or uncertain checks and a machine-actionable repair instruction. Accept only when all four checks pass. Invalid output and repair instructions trigger a bounded rerun of grounding and realization (up to two repair attempts). On persistent failure, the runner withholds the formula replacement and inserts a clear spoken placeholder. A verified structural fallback could also be used in future. The operational decision requires no human review or acknowledgement. Human learner assessment remains a separate research activity.

The model reviewer can be a different installed model, or the same model given an independent prompt. Exact requests, responses, verdicts, repair attempts and accepted/withheld text are retained in the run report. Reasoning weights describe proposed task demands, rather than measured budgets or configured provider settings.

## Execution

```sh
python3 milestones/02-math-to-text/experiments/M02-E06-reader-aware-pipeline/semantic.py --preflight
```

This passes for two targets and six fixture candidates. The available local Ollama service was queried on 30 December 2026 and has no installed models. Live grounding, generation and automated semantic-review calls could therefore not be exercised. The preflight validates the schemas, resolves the actual fixture quotes, builds grounding, realization and review requests, and checks the candidate text constraints.

With locally installed models, the runner takes the exact local model name through `--model` and optionally a different model through `--reviewer`. It writes a new schema-validated JSON report specified by `--report` and optionally the automatically assembled reading specified by `--clean-text`. It checks the local model list before invoking anything and never downloads a model. Withheld results return a nonzero exit status and an explicit placeholder in the assembled reading. No review UI or human acknowledgement is involved.
