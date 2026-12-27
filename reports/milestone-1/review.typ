#set document(title: "Milestone 1 review — contextual mathematical narration", author: ("Codex (OpenAI)",))
#let r = json("review.json")
#let m = r.metrics
#let ink = rgb("#132d3a")
#let accent = rgb("#176d70")
#let muted = rgb("#526875")
#let pale = rgb("#eaf2f1")
#let gold = rgb("#e1ad5b")
#let gray = rgb("#dce4e7")
#set page(paper: "a4", margin: (x: 19mm, top: 17mm, bottom: 20mm),
  header: align(right, text(size: 8pt, fill: muted)[Contextual mathematical narration · Milestone 1]),
  footer: context [
    #line(length: 100%, stroke: 0.5pt + gray)
    #grid(columns: (1fr, auto), text(size: 8pt, fill: muted)[AI author: Codex (OpenAI) · 27 Dec 2026], text(size: 8pt, fill: muted)[#counter(page).display("1 / 1", both: true)])
  ])
#set text(font: "Arial", size: 11pt, fill: ink, lang: "en")
#set par(justify: false, leading: .56em)
#set heading(numbering: none)
#show heading.where(level: 1): it => block(above: 9pt, below: 8pt)[#text(size: 22pt, weight: "bold", fill: ink, it.body)]
#show heading.where(level: 2): it => block(above: 8pt, below: 4pt)[#text(size: 13pt, weight: "bold", fill: accent, it.body)]
#let small(body) = text(size: 8.2pt, fill: muted, body)
#let tag(body) = text(size: 8pt, weight: "bold", fill: accent, body)
#let metric(value, label) = block(width: 100%, fill: pale, inset: 9pt, radius: 3pt)[
  #text(size: 25pt, weight: "bold", fill: accent, value)
  #linebreak()
  #text(size: 9pt, label)
]
#let bar(val, total, color) = rect(width: (val / total * 100%), height: 9pt, fill: color, stroke: none)
#let source-list(paths) = small(paths.join(" · "))
#let exp-table(entries) = {
  set text(size: 9.6pt)
  set par(leading: .48em)
  table(
    columns: (1fr, 2.1fr, 2.35fr),
    inset: (x: 6pt, y: 6pt),
    stroke: (x: none, y: 0.5pt + gray),
    fill: (x, y) => if y == 0 { pale } else { none },
    table.header([*Experiment / scope*], [*Observed result*], [*Limit and software implication*]),
    ..entries.map(e => (
      [*#e.id — #e.title* #linebreak() #small(e.scope)],
      [#e.observed],
      [#e.limitation #linebreak() #text(weight: "bold", fill: accent)[→] #e.software_implication],
    )).flatten()
  )
}

#tag[RESEARCH DECISION · EVIDENCE SNAPSHOT]
#v(2mm)
#text(size: 31pt, weight: "bold")[Milestone 1 review]
#v(1mm)
#text(size: 16pt, fill: muted)[Contextual mathematical narration]
#v(2mm)
#small[Research direction and original proof: Dani Bengl. Review and experimental implementation: Codex (OpenAI).]
#v(6mm)
#block(fill: pale, radius: 4pt, inset: 12pt, width: 100%)[
  #tag[RECOMMENDATION]
  #v(2pt)
  #text(size: 15pt, weight: "bold")[Proceed with a bounded transcript-first reader spike and held-out semantic validation.]
  #v(3pt)
  Begin with selected expressions, earlier definitions, an editable transcript and local speech. Expand only after evaluating scope, extraction, semantics and playback on independent inputs.
]
#v(5mm)
#grid(columns: (1fr, 1fr, 1fr), gutter: 5pt,
  metric(str(m.corpus.cases), [Bilingual cases]),
  metric(str(m.benchmark.attempts), [Common benchmark attempts]),
  metric(str(m.intent.mathcat_outputs + m.intent.sre_outputs), [Actual intent/preference outputs]),
)
#grid(columns: (1fr, 1fr, 1fr), gutter: 5pt,
  metric(str(m.zotero.records), [Verified Zotero references]),
  metric(str(m.listening.clearspeak_clips + m.listening.voice_clips), [Recorded listening clips]),
  metric(str(m.listening.participant_count), [Human listening participants]),
)
== The central correction
132 contextual attempts emitted text. Of these, 88 used a literal or structural fallback and 14 of the remaining 44 were explicit bar ambiguity. The development rules provide feasibility evidence for particular patterns. Meaningful coverage requires separate measurement of resolved meanings, uncertainty and fallbacks.
#v(3pt)
#grid(columns: (54fr, 34fr, 44fr), gutter: 0pt,
  rect(width: 100%, height: 22pt, fill: muted, stroke: none, align(center, text(fill: white, weight: "bold")[54])),
  rect(width: 100%, height: 22pt, fill: gold, stroke: none, align(center, text(weight: "bold")[34])),
  rect(width: 100%, height: 22pt, fill: accent, stroke: none, align(center, text(fill: white, weight: "bold")[44])),
)
#grid(columns: (54fr, 34fr, 44fr), gutter: 0pt,
  small[Literal fallback], small[Structural fallback], small[Pattern response or ambiguity])
#small[Denominator: 132 contextual rows across EN/DE and three scope conditions. 88/132 = 66.7% fallback. Source: benchmarks/results.json.]
#v(4mm)
#small[Evidence snapshot #text(font: "Menlo")[#r.source_revision.slice(0, 12)]. This review recomputes counts from committed outputs and adds five explicitly exploratory English probes. Full values, source SHA-256 hashes and probe inputs are in review.json. Evidence of execution, semantic quality and listener comprehension are assessed independently.]

#pagebreak()
= 1 · Review of the initial experiments
#small[IDs E01–E07 follow the research experiment register. Status and observations describe completed local work at this milestone.]
#exp-table(r.experiments.slice(0, 7))
#v(2mm)
#block(fill: pale, inset: 7pt, width: 100%)[
  *Read the denominators.* Of 272 common benchmark attempts, 224 emit a transcript, 40 are unsupported inputs, and 8 are local-model errors. E06 records eight additional separate recovery attempts. The success status only means text was emitted. SRE's unsupported inputs reflect the standalone LaTeX harness.
]
#small[Audit trail: docs/experiments/README.md · benchmarks/results.json · benchmarks/claim-review.md · reproductions/pdf-extraction/ · reproductions/tts-for-math/ · benchmarks/ollama-raw-results.json · demos/audio/manifest.json.]

#pagebreak()
= 2 · Review of the follow-up studies
#small[IDs R01–R08 are review labels covering eight follow-up evidence entries; R08 groups two prepared listening instruments. Each study keeps its own local directory and source revision.]
#exp-table(r.experiments.slice(7))
#v(1mm)
#small[Sources: the eight follow-up records point to raw JSON under reproductions/. See reports/reproduction-followup.pdf and literature/README.md for page-grounded literature citations. The reproduction index covers thirteen system/study directories; the follow-up studies vary in scope.]

#pagebreak()
= 3 · Adversarial audit: why a scope index matters
The benchmark's positive lexical probes used the development corpus. Five additional exploratory probes deliberately introduce conflicting or irrelevant context. Each was run against the committed deterministic provider in English with prior and neighboring text. These are targeted failure examples, not a representative held-out accuracy measurement.
#v(2mm)
#let probe-card(p) = block(width: 100%, breakable: false, inset: (x: 8pt, y: 6pt), stroke: 0.65pt + gray, radius: 2pt)[
  #grid(columns: (1fr, auto),
    text(weight: "bold")[#p.id],
    small[#p.assessment])
  #text(size: 8.9pt)[*Input* #raw(p.input.input.text)  ·  *Earlier* #p.input.context.prior.en  ·  *Local* #p.input.context.neighboring.en]
  #line(length: 100%, stroke: .45pt + gray)
  #text(size: 9.2pt)[*Actual* #p.transcript]
  #text(size: 9.2pt, fill: accent)[*Desired behavior* #p.intended_behavior]
]
#for p in r.adversarial_probes {
  probe-card(p)
  v(3pt)
}
#v(1mm)
#small[Four probes introduce unsupported interpretations. The rebinding probe explicitly abstains but misses an available local definition. The projection case may itself describe an inconsistent assertion; the concrete observed failure is introducing the projection role for T. These probes suggest symbol-linked resolution, contextual contradiction handling and code binding awareness as necessary next tests.]

#pagebreak()
= 4 · What the evidence tells us
#for i in r.insights {
  block(breakable: false)[
    #text(size: 11pt, weight: "bold", fill: accent)[#i.title]
    #h(2pt) #i.analysis
  ]
}
== Two measures worth carrying forward
#grid(columns: (1fr, 1fr), gutter: 10pt,
  block(fill: pale, radius: 3pt, inset: 8pt)[
    *Targeted lexical probes (per language)*
    #v(4pt)
    #for (label, value) in (("None", 10), ("Neighbor", 12), ("Prior", 13)) {
      grid(columns: (50pt, 1fr, 23pt), align: horizon, text(size: 8.5pt, label),
        bar(value, 13, accent), text(size: 8.2pt)[#value/13])
      v(3pt)
    }
    #small[Development probes; no held-out accuracy estimate.]
  ],
  block(fill: pale, radius: 3pt, inset: 8pt)[
    *Lexical metrics can disagree with meaning*
    #v(3pt)
    #grid(columns: (1fr, auto), gutter: 3pt,
      [Bars removed], [*WER 0*],
      [Negation lost], [WER 0.125],
      [Faithful paraphrase], [WER 0.875])
    #v(4pt)
    #small[Measured upstream Formula-Speech scorer on controlled pairs. WER values are unitless fractions.]
  ],
)
== Interpretation for a real product
A context-aware reader should expose its decision and selected evidence in a way that can be reviewed. The user's transcript remains the interface between interpretation and speech. A renderer that accepts explicit semantic intent and a local speech provider that accepts plain text can each remain replaceable.
#small[The lexical probe counts come from benchmarks/results.json. WER values come from reproductions/formula-speech/results.json. Related evidence: #cite(<carlisle2024intent>, supplement: [§2.1]) #cite(<asakura2024disambiguation>, supplement: [abstract and feature analysis]) #cite(<li2026formulaspeech>, supplement: [§5.1]).]

#pagebreak()
= 5 · What we still do not know
#small[These uncertainties determine which observations would change the software plan.]
#table(
  columns: (1fr, 1.65fr, 2fr),
  inset: (x: 6pt, y: 7pt),
  stroke: (x: none, y: 0.5pt + gray),
  fill: (x, y) => if y == 0 { pale } else { none },
  table.header([*Area*], [*Question*], [*Evidence to collect*]),
  ..r.unknowns.map(u => ([*#u.area*], [#u.question], [#u.next_evidence])).flatten()
)
== Quality signals to track separately
#grid(columns: (1fr, 1fr), gutter: 6pt,
  block(fill: pale, inset: 8pt)[*Content*  Expected claim units, hypotheses, introduced claims, omission, distortion, correct deferral, definition/evidence match.],
  block(fill: pale, inset: 8pt)[*Delivery*  Source structure, interface validity, chosen fallback, first audible and total latency, cancellation, cache behavior.],
)
#v(4pt)
#small[Human reconstruction and voice/style preference require their own study outcomes. Human participants at M1: 0. Context and simple-versus-extended speech are studied by #cite(<volbach2026readaloud>, supplement: [§III–IV]); speech clarity and reconstruction are studied by #cite(<roychowdhury2025intelligibility>) and #cite(<frankel2016clearspeak>).]

#pagebreak()
= 6 · Towards an actual reader
#small[Proposed architecture; no installed plugin or local playback integration is claimed at this milestone.]
#let stage-panel(s) = block(width: 100%, fill: pale, radius: 3pt, inset: 7pt)[
  #grid(columns: (1fr, 2.6fr), gutter: 6pt,
    text(size: 11pt, weight: "bold", fill: accent)[#s.stage],
    [#text(size: 8.6pt)[#s.input] #linebreak() #text(size: 9.3pt, weight: "bold")[#s.output]])
]
#for (i, s) in r.architecture.enumerate() {
  stage-panel(s)
  if i < r.architecture.len() - 1 {
    align(center, text(size: 13pt, fill: accent)[↓])
  }
}
== Minimum transcript contract
#block(fill: rgb("#f3f5f6"), inset: 8pt, width: 100%)[
  #raw(block: true, lang: "json", "{\n  \"source\": {\"span\": \"p4:L2\", \"formula\": \"|A| = 3\"},\n  \"language\": \"en\", \"meaning\": \"cardinality\",\n  \"evidence\": [{\"span\": \"p2:L7\", \"symbol\": \"A\", \"meaning\": \"finite set\"}],\n  \"status\": \"resolved\", \"transcript\": \"The cardinality of A is 3.\",\n  \"warnings\": []\n}")
  #small[Illustrative proposed object (example span labels; no real PDF coordinates asserted). A missing or contradictory definition returns explicit uncertainty and a structural/literal transcript.]
]
== Integration decisions
- Inspect MIT TTS for Math v0.2.13's selection and transcript hooks on an isolated Zotero profile; validate the real prefix boundary. Native Read Aloud currently skips equations in the consulted release.
- Render trusted intent with MathCAT or explicit structural preferences with SRE; keep the direct transcript edit and fallback path. The tested German language gap requires independent voice/text checks.
- Cache identity includes #r.cache_identity.join("; "). Keep all local document text within the local provider pipeline.
#small[Component choices are grounded in literature/tooling.md, the MathML intent reproduction, E03/E04/E07 and the local Zotero manifest. Actual reader integration remains an engineering experiment.]

#pagebreak()
= 7 · Next milestone and exit checks
#small[Priorities are proposed research/engineering decisions. They are not preregistered results or completed tasks.]
#for task in r.next_milestone {
  block(breakable: false, stroke: (bottom: .5pt + gray), inset: (bottom: 6pt))[
    #tag[#task.id · #task.priority] #h(4pt) #text(size: 12pt, weight: "bold")[#task.title]
    #v(2pt)
    #task.work
    #v(2pt)
    #text(weight: "bold", fill: accent)[Exit checks] #task.exit_checks
    #v(1pt)
    #small[Motivating evidence: #task.evidence_refs.join(", ")]
  ]
}
#pagebreak()
= References and traceability
The primary empirical evidence of this milestone is the project record at revision #raw(r.source_revision). Published results are attributed to their authors, and the existing literature guide records specific printed and PDF locators. For the full data provenance, inspect the evidence file list in review.json.
== How to inspect the reviewed evidence
- *Human-readable:* review.pdf (this document), review.txt, walkthrough.mp4.
- *Machine-readable:* review.json with results, exact adversarial inputs and outputs, evidence hashes and next tasks.
- *Primary project evidence:* experiment register, reproduction READMEs, raw outputs, interactive demo and Zotero literature notes.
#small[Build using make milestone and make milestone-video. The evidence revision is fixed; later results should receive a new milestone.]
#bibliography("../../references.bib", style: "ieee", title: [Cited works])
#v(5mm)
#text(weight: "bold")[Selected repository evidence files]
#linebreak()
#for f in r.evidence_files {
  if f.path.ends-with(".json") and (f.path.starts-with("benchmarks/") or f.path.starts-with("literature/")) {
    small(f.path)
    linebreak()
  }
}
#v(3mm)
#small[AI attribution: Codex (OpenAI) authored this milestone review and synthesized three delegated reviewers' externally reportable findings. The original research objective and proof material belong to Dani Bengl. See metadata/milestone-review-task.md for the actual reviewer briefs and findings.]
