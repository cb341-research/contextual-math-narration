# Architecture choices for mathematical document-to-text

Research direction: Dani Bengl. 🤖 AI author: Codex (OpenAI), 30 December 2026.

The research question is whether a structured, selectively automated pipeline can improve mathematical fidelity, traceability and reader control at an acceptable cost relative to a single whole-document request. The [experiment register](experiments/README.md) indexes measured results. This document records architectural decisions and remaining tests, rather than restating experiment measurements.

## 1. Three competing document-to-text architectures

### A. Whole-document model

Supply every page in source order and ask for one continuous reading, preserving inline and displayed mathematical claims, scope, source references and surrounding prose. Native PDF input and full-page image input are separate acquisition conditions. [E11](experiments/M02-E11-whole-document-baseline/README.md) and the whole-document condition in [E12](experiments/M02-E12-prompt-batching/README.md) are the current direct baselines.

**Advantages:** simple, no separate formula extraction errors, joint access to layout and surrounding context, inexpensive for short sources when prose is the only requested output.

**Risks:** omissions, accidental rewriting of prose, later-text contamination, uncontrolled interpretation, uncertain source alignment, output limits on long documents. The whole-document approach is a strong comparator; add complexity only where matched evaluation shows an advantage or the application needs a capability the direct method lacks.

### B. Structured shared context with batched targets

Extract ordered source regions once, assign stable source identifiers, identify and classify formulas, and maintain a shared catalogue of candidate context. Each target contains its verified source label, source structure, visible region, allowed preceding evidence IDs, adjacent text (editorial only), and reader profile. Return one typed record per target, with a compact spoken body, grounding evidence and uncertainty. Validate each record independently. A separate automated semantic gate selects a verified candidate, requests bounded repair or withholds. A deterministic assembler substitutes bodies at their exact source positions and generates source cues.

```mermaid
flowchart TD
    D["Document + reader profile"] --> X["Tool: extraction, stable IDs, source labels and observed structure"]
    X --> R["Tool + optional ML: scoped source context index"]
    R --> B["Tool: request batch with allowed evidence IDs"]
    B --> L["LLM: typed grounding and spoken bodies"]
    L --> V["Tool: per-target schema, quote, label and order checks"]
    V --> S["Automated semantic review; repair or withhold"]
    S --> O["Tool: ordered substitution, text output and source map"]
```

[E12](experiments/M02-E12-prompt-batching/README.md) executes a bounded version, including two serialization designs, per-target versus batched requests, shared context, real MathCAT speech, masked model review and complete substituted reading. Source structure is known for the experiment; acquisition from arbitrary PDFs remains a separate problem.

**Advantages:** preserve original prose and order, inspect each replacement, retain source-linked context, and regenerate individual replacements. A shared region catalogue avoids copying the same prefix repeatedly. Tool-generated cues preserve indexing and punctuation.

**Costs:** structured evidence and review can cost far more than a raw text response. Incorrect extracted representation or retrieval decisions can cascade. The model can see later information contained in other target packets even when instructed to consult only permitted evidence. Cross-target leakage cannot be ruled out merely by verifying quoted region IDs. Test it with adversarial rebindings, separate scope batches and single-target controls.

### C. Routed hybrid with a reusable document model

Maintain a document-scoped symbol and statement index to reuse earlier grounding. Start with deterministic structure and verified labels. Add a region candidate classifier and target-conditioned span/relationship scorer when evidence supports their recall. For each target, resolve bindings within active scope and collect required assumptions and earlier results; flag unknowns and competing interpretations. MathCAT can verbalize reliable MathML using explicit intent where available. Use a cheap direct realization when structure and meaning are resolved; escalate unclear meanings, proof dependencies, writer-purpose inference and editorial synthesis to a contextual model. A separate automated verifier checks every replacement; deterministic arithmetic, typing and reference checks can reduce model-judged work. Escalate on unsupported claims or failed review.

See [context retrieval and learning mathematical grounding](../../literature/context-retrieval-ml.md) for MathAlign, Symlink, SymDef, MioGatto, HEDDEx, ScholarPhi, NaturalProofs, retrieval models and candidate data. [E13](experiments/M02-E13-assumption-classifier/README.md) is a first local learned-region classifier comparison. It supports treating the prediction as a candidate signal, while a separately grounded binding resolver establishes scope and relevance.

## 2. Proposed shared document representation

The document object includes the source hash, pages, extraction evidence and ordered regions with stable IDs, rectangles and source labels. Distinguish observable presentation structure from mathematical type/meaning and discourse role, as in [E10](experiments/M02-E10-object-classification/README.md). A region can contain several roles simultaneously.

The index should represent:

- **Symbol occurrence:** original expression, identifier and subexpression ID, reading position and current mathematical scope.
- **Binding:** name, typed mathematical referent, evidence span, start and end of scope, status and alternative possible bindings.
- **Statement:** role candidates, normalized mathematical claim, explicit source quote, scope and dependency edges. Distinguish stated assumption, definition, derived assertion, conditional antecedent and proof goal; a discharged assumption is inactive.
- **Retrieval request:** target, unresolved identifiers, applicable scope, allowed maximum reading position, selected candidate evidence and rationale. Keep missing and unresolved assignments explicit.
- **Reader profile:** input parameters for modality and visual access, intended activity, math familiarity, AT familiarity, Braille literacy and preferred detail. Do not derive these from disability labels.
- **Realization:** formula body, original reference, source-linked claim IDs, possible writer-purpose hypothesis and validation status. Retain raw engine/model versions and exact requests.

An older definition may be retrieved correctly but be out of scope. A source observation can be explicitly true, conditional, negated, or something still to prove. These distinctions must survive classification, retrieval and final text. Keep following material outside the mathematical evidence set; use immediately adjacent prose only for editorial continuity.

## 3. Retrieval and batching experiments

Separate candidate retrieval from binding resolution and realization. Starting methods: literal symbol/label lookup, BM25 over each permitted prefix, scoped definition index, dense similarity and reranking on labelled evidence (see the [literature note](../../literature/context-retrieval-ml.md)). LaTeXML offers structural information when source TeX is available; GROBID or a layout detector can help segment PDF prose, but neither establishes correct mathematical scope by itself. Compare prepared MathML with independently acquired representations so extraction loss is measurable.

Hold the source, target, reader, required claims, model and reasoning effort fixed in matched conditions:

1. **Retrieval:** target only, immediate text, full prefix, lexical and scope-aware retrieval at equal budget, dense and hybrid reranking, oracle required evidence.
2. **Prompt format:** flat constrained input vs nested XML/JSON with identical evidence, and shared-region references. Cross with **output:** plain body vs structured claims plus body, held constant separately.
3. **Batch schedule:** one request per target, per active scope, shared-document batches, different batch sizes and adaptive token budget. Inject later-only conflicting definitions into other packets to test cross-target leakage. Log both per-call duration and measured end-to-end wall time. Cached tokens, rendering, retrieval and verification costs remain distinct.
4. **Runtime verification:** compare independent type/claim checks, semantic review and bounded repair/withholding. Score actual wrong-value bindings and unresolved interpretations alongside JSON validity. E12 already reveals a model-review blind spot in its acceptance of an awkward quantified-engine reading.
5. **Architecture:** use the same complete held-out documents for the whole-document baseline, structured batched resolver and conditional hybrid, evaluating all required claims, structural reconstruction, editorial accuracy, omissions, invented claims, source order, latency and cost. Distinguish generation-only and accepted output with verification.

## 4. Train a small model before training a narrator

The independently inspectable tasks are the best first objectives:

- Candidate region nomination: multilabel classification of definition, type, assumption, result, goal and other. Keep a high-recall lexical and structural baseline.
- Target-conditioned span extraction and relationship linking: predict precisely which source spans define a selected symbol or state an assumption, including no-answer and coordinated examples.
- Scope/binding selection: rank active candidates and reject old scopes, conditional or negated premises and discharged assumptions. Train with hard negatives (same symbol, wrong scope; similar sentence, wrong role; assumption vs proof goal).
- Evidence retrieval: contrastive training or lightweight pair scoring using source-linked relevant regions and irrelevant/contradictory matches. Evaluate evidence completeness and alternative valid support sets.
- Realization: only after a measured deficiency in pretrained structural engines and LLMs, explore parameter-efficient adaptation on licensed, independently checked formula-context-transcript pairs.

Use existing datasets as supervision only when licenses and access permit (see the [detailed source map](../../literature/context-retrieval-ml.md)). Original synthetic fixtures permit exact role and binding labels but do not substitute for independently annotated real documents. Split by documents, topics and template families, report English and Swiss High German separately, and test abstention and calibration. Measure performance relative to rules and retrieval, alongside costs.

## 5. Reader architecture: source plus selectable reading

PDF layers are a transport decision separate from transcript generation. The user may want to follow the visible source while listening, inspect the source formula on demand, navigate mathematical subexpressions or use Braille. The [reader-access literature](../../literature/reader-access-math.md) supports representing these as distinct preferences.

In M04, maintain an immutable source plus a sidecar or reader-managed queue of ordinary text and verified formula replacements, keyed by source hash, page region and reference. The queue can skip the symbolic formula during ordinary speech and substitute the transcript exactly once. The structural math remains available through a dedicated navigation mode. For low vision, synchronize optional source highlighting and magnification. For blind readers, expose navigable MathML or editable source notation where supported, and optional contextual speech. For click-to-reveal inspection, attach a local comment to the precise region. Preserve the same validated transcript in a clean reading export.

[M04-E01](../04-reader-application/experiments/M04-E01-pdf-injection/README.md) tests derivative PDF alternatives, including /Alt, /ActualText, invisible shadow text and selectable highlights, across Poppler, PDF.js and PDFKit. Portable metadata and extraction differ by consumer; hidden text overlays can duplicate narration. Documented MathML support in current readers makes native structure worth preserving. Zotero 10's Read Aloud is documented to skip equations, so injecting PDF metadata alone does not establish that Zotero plays the replacement. A Zotero reader adapter may need to intercept its controlled text queue to replace source formulas.

## Research decision

Keep A as the primary baseline. B is the current inspectable executable experiment. C is a proposed routing and training architecture, and M04 is a downstream artifact/reader compatibility investigation. B and C still require evaluation on unseen full mathematical documents. Use matched longer passages to identify actual omissions and distortions first, then select or revise the architecture based on measured end-to-end fidelity and cost. Actual native screen-reader behavior and participant benefit are separate validation questions.

[Experiment register](experiments/README.md) · [Research metadata](meta/extended-research-prompts.md) · [M04](../04-reader-application/README.md)
