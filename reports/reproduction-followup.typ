#set document(title: "Reproduction follow-up — contextual mathematical narration", author: ("Codex (OpenAI)",))
#set page(paper: "a4", margin: (x: 24mm, y: 20mm), footer: context align(center, [#counter(page).display("1") · AI author: Codex (OpenAI)]))
#set text(font: "New Computer Modern", size: 10.8pt, lang: "en")
#set par(justify: true, leading: .6em)
#set heading(numbering: "1.")
#align(center)[
  #text(size: 20pt, weight: "bold")[Reproduction follow-up]
  #v(4pt)
  Contextual mathematical narration
  #v(4pt)
  Codex (OpenAI), AI author
  #v(2pt)
  27 December 2026
]

*Abstract.* The second exploratory round turns previously planned reproduction studies into inspectable experiments. It separates reproduction of released measurements, execution of upstream components, independent conceptual implementations, and prepared but unexecuted human studies. All observations use recorded outputs.

= Context and published metrics

#let readaloud = json("../reproductions/read-aloud-math/output.json")
The pinned Read-Aloud Math export includes 120 formulas and 2,400 scores #cite(<volbach2026readaloud>, supplement: [§III D, §IV Tables II–III]) #cite(<volbach2026corpus>). Reaggregation recovers the reported means. Independent sentence-level BLEU recomputation uses inferred normalization. It agrees within $10^(-5)$ on #readaloud.overall.exact_within_1e-5 of #readaloud.overall.comparisons scores. The mean absolute discrepancy is #calc.round(readaloud.overall.mean_absolute_difference, digits: 3) BLEU points.

#let conditions = (
  ("Simple, no context", "simple_without_context"),
  ("Simple, with context", "simple_with_context"),
  ("Extended, no context", "extended_without_context"),
  ("Extended, with context", "extended_with_context"),
)
#table(columns: (2fr, 1fr, 1fr),
  table.header([Condition], [Exported mean], [Independent mean]),
  ..conditions.map(pair => {
    let r = readaloud.conditions.at(pair.at(1))
    (pair.at(0), str(calc.round(r.exported_mean, digits: 3)), str(calc.round(r.independent_mean, digits: 3)))
  }).flatten()
)
🤖 The released score aggregation is reproduced. The independent preprocessing is an inferred approximation. BLEU tracks wording overlap, and the paper supplies both preceding and following text.

#let align = json("../reproductions/mathalign/output.json")
The historical MathAlign evaluator runs on an independently authored fixture of seven cases and eleven gold identifiers #cite(<alexeeva2020mathalign>, supplement: [§6, Table 3]) #cite(<automates2020evaluator>). The original OSF dataset and legacy extraction system could not be executed. A regex baseline links identifier descriptions under three context conditions.

#table(columns: (1fr, 1fr, 1fr), table.header([Context], [Strict joint F1], [Lenient joint F1]),
  ..("none", "neighboring", "prior").map(scope => {
    let r = align.scope_results.at(scope).metrics
    (scope, str(calc.round(r.strict_joint.f1, digits: 3)), str(calc.round(r.lenient_joint.f1, digits: 3)))
  }).flatten()
)
The source matcher can accept “nonlinear map” versus “linear map” with lenient or soft matching. This illustrates why independently inspected mathematical claims remain essential.

A CARMEN-inspired conceptual implementation executes genuine pinned pylatexenc 2.10 normalization and independently authored context rules #cite(<joice2025carmen>, supplement: [pp. 921–924]) #cite(<faist2021pylatexenc>). The original rule implementation was unavailable.
#let carmen = json("../reproductions/carmen/output.json")
#table(columns: (2fr, 1fr, 1fr, 1fr),
  table.header([Scope, each language], [Transcribed], [Ambiguous], [Deferred]),
  ..("none", "prefix").map(scope => {
    let r = carmen.counts.en.at(scope)
    (scope, str(r.transcribed), str(r.ambiguous), str(r.deferred))
  }).flatten()
)
Both languages show these counts on this controlled corpus. Normalization removes the kernel operator in c01 and flattens the nested fraction in c10. Those cases are deferred explicitly.

= Existing engines and speech-model components

*MathReader.* The pinned 60.6-million-parameter upstream formula translation checkpoint ran locally on CPU, using the upstream Transformers and PyTorch versions #cite(<hyeon2025mathreader>, supplement: [§III C–E]) #cite(<mathreader_t5_checkpoint>). Thirteen formula outputs cover nine original cases. Median CPU generation time was 220 ms in this run, excluding model setup. The projection decomposition is read correctly. The eight identical barred inputs receive “Absolute value of A equals 3.” The formula translation component sees no preceding natural-language context. A nested fraction yields a structurally ambiguous reading. The OCR and original VITS synthesis pipeline remain unexecuted.

*Formula-Speech.* The pinned upstream audio-token demultiplexer and WER evaluation functions were independently executed #cite(<li2026formulaspeech>, supplement: [§3–5.1]) #cite(<formulaspeech_source>). Twenty synthetic interleaved token probes preserved token order, but their text stage removed word boundaries. One hundred lexical transcript comparisons and five targeted probes expose limitations of the metric. For example, its normalization gives WER zero for the difference between the vertical-bar expression and the same expression with both bars removed. The multi-billion-parameter voice model was timeboxed because of substantial hardware and weight requirements.

*MathML author intent.* MathCAT 0.7.2 and SRE 4.1.6 ran on original presentation MathML with and without intent metadata #cite(<carlisle2024intent>, supplement: [§2.1, Fig. 2]) #cite(<mathcat072>) #cite(<sre416>). The test generated 34 recorded speech outputs. MathCAT distinguishes supplied cardinality, determinant and absolute-value intents. Its German cardinality output contains an English concept name. SRE responds to native ClearSpeak preferences, while returning an identical default reading for the tested intent annotations. This provides an actionable interface for an independently validated context resolver.

= Proof-state and listening-study preparation

#let proof = json("../reproductions/proof-informalization/output.json")
The proof-informalization probe instruments Dani Bengl's actual Lean source with trace-state commands, observing #proof.steps.len() tactic states and #proof.scope_probes_passed/#proof.scope_probes_total branch-scope probes #cite(<bengl2026proofs>) #cite(<hattori2025informalization>, supplement: [§4.2–4.3]). It creates bilingual state and transition descriptions from those traces. This explores the upstream paper's organizing principle without running its summarization model.

#let clarity = json("../reproductions/clearspeak-evaluation/stimuli.json")
#let listening = json("../reproductions/roychowdhury-listening/stimuli.json")
The ClearSpeak-inspired experiment holds the voice fixed while varying structural narration style. The Roychowdhury-inspired experiment holds the transcript fixed while varying local voices #cite(<frankel2016clearspeak>) #cite(<roychowdhury2025intelligibility>). Local stimuli comprise #clarity.clips.len() and #listening.clips.len() nonempty audio files respectively. All six matched ClearSpeak clips were shorter than their MathSpeak counterparts under the same voice setting and requested rate. The instruments collect comprehension answers and listening preferences. Human participant counts are #clarity.human_participants and #listening.human_participants at this stage. No human outcome is reported.

= Interpretation

This round provides actual partial reproduction evidence across formula speech, identifier-description evaluation, published score aggregation, proof-state extraction and listening-study preparation. The important distinction is between a successful execution of a component and a full replication of a published experiment. Held-out human semantic and comprehension evaluation, end-to-end OCR and heavyweight speech-model inference remain open.

#bibliography("../references.bib", style: "ieee", title: [Cited works])
