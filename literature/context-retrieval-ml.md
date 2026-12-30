# Context retrieval and learning mathematical grounding

Given a target expression at a known reading position, how can a system recover the definitions, active hypotheses and earlier results required to verbalize it faithfully? How much can be delegated to retrieval, rules and smaller trained models?

🤖 AI author: Codex (OpenAI), 30 December 2026. Focused literature exploration and proposed experiment design. Quantitative results below are reported by the cited authors; this note did not execute new external benchmarks, train models or conduct a reader study. Existing local measurements are linked at their experiment records.

## 1. Separate the problems

A useful definition somewhere in a paper is different from a resolved definition for a particular occurrence of a symbol. A reader may also need an assumption with little direct lexical overlap with the target.

An original diagnostic example:

> Let A be a finite set. Let vertical bars denote cardinality.
>
> For the next theorem, A instead denotes a square real matrix; vertical bars denote its determinant. Assume A is invertible.
>
> Target: |A| > 0.

The target is intentionally not entailed by the stated hypotheses: invertibility implies a nonzero determinant, but not a positive determinant. A faithful transcript communicates the printed assertion without claiming the assumption is sufficient. The earlier finite-set binding is out of scope. A definition extractor could find both declarations correctly while a subsequent binding selector chooses the wrong meaning.

| Unit | Prediction | Separate failure |
| --- | --- | --- |
| Region or sentence | Declaration, definition, assumption, claim, proof-step candidate | Useful prior region never enters retrieval. |
| Mention span | Identifier, definiens, assumption or conclusion boundary | Missed exponent, negation, domain or qualifier. |
| Typed relation | This span defines this identifier; this theorem invokes this result | Incorrect association in coordinated declarations. |
| Occurrence resolution | Which meaning applies at this use? | A valid earlier definition from a closed scope is selected. |
| Premise status | Active, relevant, source-stated, derived, unresolved or contradicted | A proof goal or conjecture becomes an established fact. |
| Transcript | Readable prose preserving the original claim and reader goal | Meaning changes even though the correct evidence was retrieved. |

The [semantic packet contract](../milestones/02-math-to-text/experiments/M02-E06-reader-aware-pipeline/semantic-contract.md) separates source-linked claims from model hypotheses. Extend it with a scope-aware index that retains alternative bindings, exact source offsets, provenance and the scope at each target.

## 2. Literature and datasets

### Symbol–definition linking

| Work and specific locator | What is learned or annotated | Relevance and limitation |
| --- | --- | --- |
| Alexeeva et al. (2020), MathAlign, [LREC, §§4–6](https://aclanthology.org/2020.lrec-1.269.pdf) | Formula identifier segmentation and links to descriptions in surrounding paper text. | The project already executes the historical scorer on local fixtures; the official evaluation dataset is unavailable in that reproduction. Lenient string-overlap scores can reward opposite mathematical meanings. [Local evidence](../reproductions/mathalign/README.md). |
| Stathopoulos et al. (2018), [Variable Typing](https://doi.org/10.18653/v1/N18-1028), §§4.3, 6–7, Table 5 | 33,524 annotated edges between variables and candidate type terms in 7,803 arXiv sentences. BiLSTM edge F1 78.98%, versus 44.39% for nearest-type baseline. | Supervise candidate selection and a no-type class; text type names lack fully checked structure and dimensions. Sentence-level typing does not determine document scope. [ACL record and dataset bundle](https://aclanthology.org/N18-1028/). |
| Lai et al. (2022), [Symlink](https://doi.org/10.18653/v1/2022.semeval-1.230), Tables 1–2 and §7 | Symbol and description spans, direct/count links and symbol/description coreference relations, in 102 source documents across five disciplines. Best shared-task relation F1 37.19%; entity-type F1 47.70%. | [Dataset and scorer](https://github.com/nlp-uoregon/symlink) provide realistic relation supervision. The source is LaTeX and evaluation paragraph-based; use for candidate extraction. |
| Martin-Boyle et al. (2023), [SymDef and TaDDEx](https://arxiv.org/pdf/2305.14660), §§3–5.2, Table 3 (PDF pp. 3–8) | 5,927 annotated sentences emphasizing complex coordination. The target symbol conditions span tagging. Macro token-label F1 84.82, definition-token F1 73.56; strongest reported baseline macro F1 73.92. | Useful for “respectively”, shared modifiers and nested definitions. Macro measure includes non-definition token class; exact pair and scope accuracy remain separate. [Code and dataset](https://github.com/minnesotanlp/taddex); held-out papers kept apart from training; authors report one run. |

Use these datasets to pretrain or evaluate mention-conditioned span extraction. Given one identifier occurrence and candidate sentence, return its exact describing span or abstain. Preserve original formula tokens and offsets even if the encoder masks them during token classification.

### Document-level binding and scope

| Work and locator | Finding | Implication |
| --- | --- | --- |
| Asakura, Miyao and Aizawa (2022), [Building Dataset for Grounding of Formulae](https://aclanthology.org/2022.lrec-1.519.pdf), §§3–4, Tables 2–4 | 15 papers, 12,352 identifier occurrences, 938 grounding spans. Concept IDs group referring occurrences; additional attributes describe mathematical type, arity and constraints. Paper length correlates with ambiguity (r = .87, 15 papers). | Direct precedent for document-local binding IDs and span evidence. [MioGatto annotation tool](https://github.com/wtsnjp/MioGatto); [grounding data](https://sigmathling.kwarc.info/resources/grounding-dataset/) are access-controlled under the SIGMathLing NDA. No access or redistribution attempted. |
| Asakura and Miyao (2024), [What Is Needed for Intra-document Disambiguation of Math Identifiers?](https://aclanthology.org/2024.lrec-main.1522.pdf) | Existing [source map](README.md#source-map) records the evaluated classifier and candidate-meaning/first-occurrence assumptions. | Position and mathematical structure are useful features. Reproduce these input conditions before interpreting its scores as automatic dictionary discovery. |
| Dev, Asakura and Sætre (2024), [LLM formula grounding](https://aclanthology.org/2024.mathnlp-1.1.pdf), §§3–4, Figs. 5–7 | Candidate dictionary assembled from overlapping document chunks, then LLM choices per occurrence. GPT-4 CoNLL score 80.15 on 40 texts; coverage 92.87%. LaTeXML aligns identifiers and annotations. | Direct precedent for amortizing dictionary extraction and selecting meanings locally. Later text and earlier model predictions can influence choices and propagate mistakes, so the results do not demonstrate compliance with our preceding-only evidence contract. |
| Kang et al. (2020), [HEDDEx](https://aclanthology.org/2020.sdp-1.22.pdf), §§4–5, Tables 5, 8–10 | Joint sentence classification, token spans, contextual encoders, features and filters. Reported macro F1 73.4 on sentence-level versus 50.4 on full documents; document-level definition-token recall 44.7%. Full recall evaluation annotated two papers. | Evaluating only definition-rich sentences can overstate end-to-end recall. Include every eligible region of held-out documents, including genuine no-definition cases. |
| Horowitz and Hathaway (2024), [Fine-Tuning BERTs for Definition Extraction from Mathematical Text](https://arxiv.org/pdf/2406.13827), Tables 1–4, 7 | Binary sentence classification in LaTeX mathematical English. SentenceBERT F1 .939 on Chicago and .571 on TAC, .77 when trained on their combination and tested on WFMALL. | An inexpensive candidate gate is plausible, but class imbalance and domain transfer matter. It predicts whether a definition exists, without its term or scope. Dataset and checkpoint availability remain unverified for a local run. |

### Assumptions, discourse roles and premise retrieval

Consider the distinct roles of “suppose x is positive”, “x is positive by Lemma 2” and “show x is positive”. A sentence classifier can nominate relevant regions for subsequent scope resolution. A region labelled theorem may contain hypotheses, defined notation and a conclusion; a proof may introduce local assumptions and discharge them later.

- Mishra, Gauquier and Senellart (2024), [Multimodal extraction of theorems and proofs](https://pierre.senellart.com/publications/mishra2024multimodal.pdf), §§2–5, Table 1, report validation on approximately 3,500 separate documents with 529k blocks. Text-only sequential model gives mean F1 86.67% across basic/theorem/proof, multimodal sequential fusion 87.18%. Authors exploit LaTeX environment labels for weak supervision and GROBID for PDF paragraph extraction. A possible upstream discourse segmentation tool; it does not recover inner hypothesis lifetimes or distinguish proof goals from derived assertions. [Code, paragraph labels and models](https://github.com/mv96/mm_extraction); raw corpus redistribution is restricted, and authors report about 8,000 GPU-hours for all training and tuning. Evaluating their released model is more feasible than reproducing training.
- Ginev's [arXMLiv statement classification resource](https://sigmathling.kwarc.info/resources/arxmliv-statements-082018/) offers author-environment labels across 50 statement classes and paired variants with and without mathematical lexemes. A useful weak-label source for discourse classification, access-controlled under the SIGMathLing NDA.
- Welleck et al. (2021), [NaturalProofs](https://datasets-benchmarks-proceedings.neurips.cc/paper/2021/file/d9d4f495e875a2e075a1a4a6e1b9770f-Paper-round1.pdf), §§3–6, Table 5, use theorem, definition and proof-reference graph edges. On the in-domain held-out ProofWiki task, TF-IDF recall@10 is 10.27% and the BERT joint model 42.45%; even its top 100 contain every reference in only 50.22% of cases. [Code, data and models](https://github.com/wellecks/naturalproofs) are released. Our query is a specific expression with available earlier hypotheses, not a theorem against an entire library. Adapt their split discipline and complete-evidence recall measure, rather than assuming their trained retriever transfers.

### Direct precedent for a reader interface

Head et al. (2021), [ScholarPhi](https://doi.org/10.1145/3411764.3445648), §§4–6 ([author PDF](https://people.ischool.berkeley.edu/~hearst/papers/scholarphi_chi2021.pdf)), implement position-sensitive symbol and term definition tooltips, occurrence filtering, clickable equation diagrams and an automatically generated glossary over a browser PDF reader. A controlled study of 27 researchers found that interface users answered questions more quickly while viewing less of the document. Its main stimulus paper used curated definitions because automated extraction was limited. The study supports discoverable, on-demand local definitions in scholarly reading, with actual retrieval and accessibility quality needing separate validation. [ScholarPhi source](https://github.com/allenai/scholarphi) includes entity extraction, bounding-box processing, API and reader UI. It exploits author LaTeX and colorized recompilation to align source symbols with PDF positions.

For M04, a natural adaptation is a selectable formula linked to its verified transcript and a secondary on-demand view of definitions and supporting evidence. Continuous audio receives the concise reading while the reader retains a way to inspect details. This adjacent interface study did not evaluate screen-reader behavior.

## 3. Local retrieval architectures

Start with a scope-aware deterministic index and inexpensive ranking. The relevant hypothesis must be active at the target position, which is a separate condition from textual similarity. If scope is unclear, keep competing candidate bindings and explicit uncertainty.

| Stage | Local method or candidate tool | Evidence and checks |
| --- | --- | --- |
| Structured extraction | LaTeXML converts author LaTeX to XML, HTML and MathML. For PDF-only sources, GROBID supplies ordered TEI paragraphs, section heads, reference and formula regions with optional PDF coordinates. Existing Poppler extraction is the baseline. [LaTeXML](https://math.nist.gov/~BMiller/LaTeXML/), [GROBID coordinate documentation](https://grobid.readthedocs.io/en/latest/Coordinates-in-PDF/). | Stable IDs, page and source order, structure losses, bounding boxes. Formula-region detection does not establish accurate math parsing. |
| Candidate index | SQLite tables for document ID, ordered region, exact source, heading path, identifier occurrences, inferred role candidates. FTS5 indexes words, known aliases and labels. [FTS5](https://sqlite.org/fts5.html). | Separate exact mathematical-token matching. Do not conflate lower-case x, upper-case X, a subscripted identifier, or a bound variable sharing the same glyph. |
| Lexical retrieval (deterministic) | Exact symbol/label lookup, BM25 over earlier regions, nearby prose and linked prior statements. Normalise known LaTeX aliases while retaining source strings. | Retrieved IDs, lexical scores, all-evidence recall and ordered context. SQLite FTS5 BM25 scores are smaller when better and should not be treated as probabilities. |
| Semantic retrieval (ML candidate) | Local Sentence Transformers bi-encoder, e.g. intfloat/e5-small-v2 for English or a pinned multilingual encoder tested on German. Compute exact cosine similarity over the same eligible regions for short documents. [Sentence Transformers](https://sbert.net/docs/quickstart.html). | Recall on paraphrases, formula-token handling, cache identity, measured time. No model or scores from a local run claimed here. |
| Fusion and scope | Merge exact identifiers, lexical and dense candidates. Use explicit section/branch events, source-anchored declaration lifetimes and redefinition records. A dependency graph links candidate bindings to source excerpts and cited prior statements. | Reject out-of-scope candidates, retain alternate meanings and reason for each inclusion. Graph reachability alone is not proof of mathematical relevance. |
| Pair reranker (ML candidate) | Local cross-encoder scores target–context candidate pairs using source position and scope cues, trained with correct bindings and difficult wrong ones. [CrossEncoder training](https://sbert.net/docs/cross_encoder/training_overview.html). | Required evidence recall after reranking, wrong-scope rejection, confidence, latency. Retain a simpler no-rerank baseline. |
| Ground and verbalize (LLM / existing tools) | Compact structured packet with target, eligible spans, scope and alternatives. LLM proposes source-linked claims and a realization. MathCAT supplies structural reading under grounded intent. | Validate every quote and source ID, scope, claim status, ambiguity. Use separate automated verification with bounded repair or withholding as in E06. |
| Assemble (deterministic) | Replace the target using original verified source cue, maintain source/template mapping and surrounding prose. | Preserve math claims and order, prevent swaps/duplicates. Post-target prose only informs editorial fit. |

Example FTS5 query skeleton (scope constraints and exact occurrence lookup are separate application logic):

```sql
CREATE VIRTUAL TABLE paragraphs USING fts5(
    document_id UNINDEXED, region_id UNINDEXED, reading_order UNINDEXED,
    text, keywords
);
SELECT region_id, bm25(paragraphs, 0, 0, 0, 1.0, 2.0) AS score
FROM paragraphs
WHERE paragraphs MATCH :query
  AND document_id = :document_id
  AND CAST(reading_order AS INTEGER) < :target_order
ORDER BY score ASC
LIMIT :k;
```

For strict experiments, build corpus statistics from the permitted prefix. If we create a full-document BM25 corpus and only filter candidate hits later, future words could affect term statistics. Do not fit document-specific normalisation or query-expansion features using later text. Preserve source order after selecting the subset.

Illustrative packet for the example in §1:

```xml
<target id="F3" formula="|A| &gt; 0" as_of="P5">
  <candidate-binding id="B2" symbol="A" scope="S2" status="source_stated">
    <evidence region="P4">A instead denotes a square real matrix</evidence>
  </candidate-binding>
  <candidate-binding id="B1" symbol="A" scope="S1" status="out_of_scope">
    <evidence region="P1">Let A be a finite set.</evidence>
  </candidate-binding>
  <assumption id="H1" status="source_stated">
    <evidence region="P4">Assume A is invertible.</evidence>
    <claim>A is invertible.</claim>
  </assumption>
  <meaning status="candidate">determinant</meaning>
  <discourse-role status="unknown"/>
</target>
```

This is a design illustration, not an executed request. The real packet must use stable source offsets and existing schemas, distinguish candidate evidence from verified claims, and retain the printed target whether its truth follows from the assumptions or not.

## 4. Retrieval versus long context

Ju and Dong (2025), [MIRB](https://arxiv.org/pdf/2505.15585), §4, Tables 9–10, evaluate 13 retrievers over 12 mathematical retrieval datasets. General-purpose rerankers often decrease benchmark performance. [Code and data](https://github.com/j991222/mirb). This motivates controlled lexical/dense/reranker comparisons on our document-local task. A relevant premise may have poor lexical similarity to the target.

Li et al. (2024), [Retrieval Augmented Generation or Long-Context LLMs?](https://aclanthology.org/2024.emnlp-industry.66.pdf), §§3–4, Table 1, compare retrieval and direct prompting on general long-document tasks. The table for GPT-4o/Contriever reports average scores 48.67 full context and 32.60 retrieval; their routing method obtains 48.89 using 61.40% of full-context tokens. These are different tasks from mathematical document transcription. Our direct [whole-document baseline](../milestones/02-math-to-text/experiments/M02-E11-whole-document-baseline/README.md) remains essential for assessing whether a more complex system adds value.

Test controlled retrieval conditions on the same targets, reader profile, prompt, model and effort:

| Condition | Grounding evidence |
| --- | --- |
| Target only | Formula and verified source label. |
| Local | Immediately preceding prose and prior formula. |
| Full prefix | Every prior region in order. |
| Lexical subset | Exact candidates plus BM25 under a fixed token budget. |
| Dense subset | Same budget and eligible candidate pool, semantic scoring. |
| Hybrid | Scope constraints plus lexical/dense candidates and optional reranker. |
| Oracle | Independently annotated required prior evidence, same budget; isolates residual model error under correct retrieval. |

The following prose is separately available for editorial fit. Compare full-document prompting, but identify it as a condition with the whole source supplied. To test batching of individual targets, require distinct target IDs and prohibit cross-target inferences; a batch containing later formulas can leak later definitions into earlier targets. Vary serialization and batching independently of retrieval to attribute effects.

Report retrieval recall@k and under a token budget, all-required-evidence coverage, wrong-binding accuracy, wrong-scope hit rate and correct uncertainty. Then independently assess the final transcript for mathematical claim fidelity, omissions, unsupported additions, symbol-value binding, quantifier scope and editorial repetition. Log context size, retrieval cost, model latency, reasoning settings, number of calls and cache conditions. Repeat over complete held-out documents, not randomly split adjacent sentences.

Before model invocation, identify the mandatory evidence regions for each target and allowable alternative support sets. Several source excerpts may convey the same valid premise. Include at least these cases:

- Same symbol in two sections with changed meaning.
- Hypothesis in a closed proof branch and active assumption with closely matching wording.
- Coordinated variables, shared qualifiers and nested subscripts.
- Quantifier binding or shadowing and a domain restriction necessary for the target.
- Distant named definition with weak lexical overlap and a near semantic distractor.
- No source-supported meaning or insufficient evidence for another claim. Uncertainty is a valid outcome; the printed assertion itself must survive.

## 5. Could we train our own model?

Yes, a feasible starting point is fine-tuning a small extractor, classifier or reranker. Train independently checkable intermediate tasks before a general formula verbalizer. Training solely on synthetic LLM verbalizations risks reinforcing errors.

| Component | Training data and objective | Progression |
| --- | --- | --- |
| Region candidate classifier | Multi-label sentences or paragraphs: definition, declaration, assumption, conclusion, result, example, proof goal and unknown/other. | Logistic regression on TF-IDF plus layout/position features, then a small encoder. Use author environment labels as weak supervision and verify finer roles. |
| Target-conditioned span extractor | Target occurrence plus candidate sentence; BIO-style tags for identifier and definition/assumption, multi-span links and explicit no-answer examples. | Train on licensed symbol–description data and then original proof/scope fixtures. Evaluate exact spans and recall of complete qualifiers, not token overlap alone. |
| Binding and role relation model | Candidate pairs/triples, active/closed scope, direct/derived, correct/incorrect binding, unsupported or unknown. | Pair classifier with same-symbol wrong-scope/rebound hard negatives. Apply an explicit scope filter or positional features. |
| Evidence retriever/reranker | Query = target, current role and unresolved symbols; positives = validated prior regions; negatives = similar but irrelevant, contradicted or inactive declarations. | Begin frozen encoder plus lexical index, then train cross-encoder binary classification or bi-encoder contrastive objective. [Hard-negative mining](https://sbert.net/docs/package_reference/util/hard_negatives.html). Include random negatives and multiple valid positives. |
| Formula realization | Structured target, validated claims, prior evidence, reader goal and independently reviewed transcript. | Compare existing structural renderer and direct LLM first. Only then consider local parameter-efficient adaptation with licensed, diverse and claim-preserving reference texts. |

An original development corpus should annotate occurrence IDs, exact declaration and assumption spans, scope lifetimes, mathematical types, quantifier domains, role, cited earlier statements, source-stated/derived/unresolved distinctions, and required transcript claims. Ask a second annotator to scrutinize held-out labels and record equally valid alternatives. Existing AI-authored candidates are suitable for proposing annotations and debugging, with manual or independent checks required before treating them as gold.

Generate synthetic supervision from exact formal or symbolic constructions where appropriate: matrix dimensions, field declarations, quantified predicates, nested scopes and redefinitions. Rephrase prose and perturb symbol names while preserving programmatically known labels. Hard negatives include division by zero, inactive assumptions and wrong-typed operations. Maintain licences and data lineage; split by document, topic and template family so all paraphrases of one held-out source stay together. Fine-tune locally with pinned model version, seeds, preprocessing, splits, class proportions, confidence thresholds and measured resource use. Evaluate English and Swiss High German separately, especially on mathematical symbols with identical spelling.

## 6. Research decision

First isolate retrieval quality with exact annotated earlier regions, including redefinitions and hard negatives. Compare prefix, lexical retrieval, dense retrieval and hybrid at the same budget. Then hold evidence and instructions fixed while varying structured/plain prompt serialization and batching. Only after a measurable deficiency in the inexpensive baselines should we train a new extractor or reranker. Finally compare the best system against whole-document prompting on matched unseen documents, judging whether it improves fidelity, complete-evidence coverage, uncertainty and traceability for its measured cost.

Existing evidence: [MathAlign reproduction](../reproductions/mathalign/README.md), [E10 classification](../milestones/02-math-to-text/experiments/M02-E10-object-classification/README.md), [E11 whole-document baseline](../milestones/02-math-to-text/experiments/M02-E11-whole-document-baseline/README.md). No restricted dataset was downloaded, no model was called and no new retrieval benchmark was executed for this literature note.
