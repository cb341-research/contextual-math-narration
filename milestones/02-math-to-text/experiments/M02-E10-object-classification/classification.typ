// AI author: Codex (OpenAI). Research direction: Dani Bengl.
#import "/docs/templates/academic-article.typ": academic-article, article-title, abstract, reading-row
#show: academic-article.with(title: "Mathematical object classification and hybrid narration")
#let r = json("results.json")
#let method-labels = (
  "structure-only": "Structure only",
  "context-rules": "Context rules",
  mono: "Mono model",
  hybrid: "Hybrid model",
  "routed-replay": "Routed replay",
)
#article-title([Classifying mathematical objects],
  subtitle: [Mono-model and hybrid narration · M02-E10],
  credits: [Research direction: Dani Bengl · AI author: Codex (OpenAI) #linebreak() 30 December 2026])
#abstract[
  A mathematical reading can use the specific identity and role of an object in
  place of a generic formula reference. We separate source reference, presentation
  structure, mathematical type and meaning, and discourse role. A local parser,
  context rules, a mono-model classifier and a hybrid classifier are compared on
  nineteen prepared MathML expressions. Two actual Codex calls and a conditional
  routing replay identify which categories warrant additional context.
]

= Classify the object before realizing the transcript

The source label is a document reference. Presentation structure describes the
outer mathematical form, such as an equation, matrix display or system of
equations. Mathematical meaning describes the operation and mathematical object
in its context. Discourse role indicates how the passage uses the expression,
for example as a definition, assumption, solution, property, result or proof goal.

#block(sticky: true, width: 100%)[
  #align(center)[$ mat(delim: "[", 1,2;0,1) $]
  #align(center, text(size: 9pt)[Verified source label: Matrix 3.])
]
#reading-row("Classification", [Matrix display; two-by-two matrix; example.])
#reading-row("Reader cue", [Matrix three. A two-by-two matrix with first row one, two, and second row zero, one.], spoken: true)

#block(sticky: true, width: 100%)[
  #align(center)[$ A=mat(delim: "[", 1,2;0,1) $]
  #align(center, text(size: 9pt)[Verified source label: Equation (4).])
]
#reading-row("Classification", [Equation; matrix; definition.])
#reading-row("Reader cue", [Equation four. Matrix A is defined as the two-by-two matrix with first row one, two, and second row zero, one.], spoken: true)

The author-supplied label controls the numbered reference. When a display has
no source label, a descriptor such as “a two-by-two matrix example” can
provide orientation without assigning a fictitious source number. The examples
are authored cue candidates. They have no independent assessment.

= Context changes the communicative role

#block(sticky: true, width: 100%)[
  #align(center)[$ x=A^(-1)b $]
]
#reading-row("Solution setting", [Earlier: seek the unique solution of $A x=b$, with $A$
  invertible. Shape: equation; meaning: inverse product; role: solution.])
#reading-row("Candidate cue", [Equation two. The unique solution x is the inverse of A multiplied by b.], spoken: true)
#reading-row("Definition setting", [Earlier: define the vector $x$ for the remainder
  of a proof. The mathematical representation is identical; the role is definition.])
#reading-row("Candidate cue", [Equation five. Define x as the inverse of A multiplied by b.], spoken: true)

A classification can be consumed as a compact hint inside the isolated
#link("../M02-E09-isolated-block/pipeline.pdf")[equation request]. A source anchor
and role descriptor should remain separate so the final spoken realization
can avoid repeating information already present in nearby prose.

= Small comparison on prepared inputs

Thirteen straightforward development fixtures and six challenge fixtures
compare identical structures in different preceding contexts, including
rebound notation, negation and paraphrased purposes. Reference categories
are authored, and their evaluation is exploratory. The mono model receives
MathML and preceding text; the hybrid model receives those inputs plus the
tool-determined structural class and source label. Both return schema-constrained
classification records. Neither sees the reference labels. See the
#link("results.json")[recorded inputs, exact prompts and responses].

#table(
  columns: (1fr, 16mm, 20mm, 21mm, 13mm),
  align: (left, right, right, right, right),
  stroke: none, inset: (x: 2pt, y: 4pt),
  table.hline(stroke: 0.5pt),
  [*Method*], [*Shape*], [*Subject*], [*Meaning*], [*Role*],
  table.hline(stroke: 0.35pt),
  ..r.methods.map(m => (method-labels.at(m.name), str(m.scores.shape),
    str(m.scores.subject), str(m.scores.meaning), str(m.scores.role))).flatten(),
  table.hline(stroke: 0.5pt),
)
#text(size: 9pt)[Counts in relation to nineteen authored reference categories per column.]

The six challenge cases expose the limits of local keyword matching. The
rules recognize three meanings and one discourse role. Both model conditions
recover all six meanings and roles. Both model conditions differ from the
subject labels on three cases, partly because the subject axis confounds an
operator's operand and result type. In two cases even an unresolved bar
operator is equated to the scalar three. In one case the types of the
operands were unstated. These disagreements motivate distinguishing operand
type, result type and referenced object.

The two models preserve all source references after normalizing punctuation.
The mono model omits terminal periods on seventeen numbered cues. The hybrid
tool guarantees the exact boundary format. All returned non-null evidence
quotes occur in the permitted preceding text.

#table(
  columns: (1fr, 20mm, 22mm, 22mm), align: (left, right, right, right),
  stroke: none, inset: (x: 2pt, y: 4pt),
  table.hline(stroke: 0.5pt),
  [*Batch*], [*Time (s)*], [*Input tok.*], [*Out. tok.*],
  table.hline(stroke: 0.35pt),
  ..r.calls.map(c => (method-labels.at(c.method), str(c.latency_seconds),
    str(c.usage.input_tokens), str(c.usage.output_tokens))).flatten(),
  table.hline(stroke: 0.5pt),
)
One concurrent batch of nineteen targets per condition, using GPT-6.2-Sol
at low effort. Wall times include CLI startup. The replay escalates only
seven targets with missing categories or scope/negation cues. It attains
the recorded hybrid classification scores, but no live latency measurement
was made for that routing policy.

= Allocation of processing stages

#let stage(label, tool, escalation) = [
  #reading-row(label, [#emph[Deterministic or inexpensive ML.] #tool #linebreak()
    #emph[When to escalate.] #escalation])
]
#stage("Locate and parse", [PDF tags, labels, layout detector, MathML parsing.], [Missing structure, uncertain reading order.])
#stage("Types and symbols", [Scoped definitions, grammar, entity and relation extraction.], [Ambiguity, rebinding, implicit constraints.])
#stage("Mathematical meaning", [Typed rules, explicit intent, symbolic computation and proof checking.], [Context-dependent notation or mathematical warrants.])
#stage("Discourse role", [Keyword or supervised text classification.], [Indirect goals, competing purposes, negation or long-range context.])
#stage("Realization", [MathCAT, cue renderer, simple templates.], [Reader-specific conceptual guidance, editorial coherence or explanation.])
#stage("Verification", [Schema, source quote, scope, type and arithmetic checks.], [Independent model review for semantic claims and explanations.])

A large language model is one possible method for these unresolved stages.
Formalized mathematical tasks can also be handled by symbolic systems.
Supervised classifiers need labelled examples and independent tests. The
allocation should follow measured performance and abstention rather than
assuming a class of task requires an LLM in principle.

= Mono versus hybrid

#let node(body) = block(width: 100%, height: 13mm, stroke: 0.5pt,
  inset: 2pt, align(center + horizon, body))
#let arrow = align(center + horizon)[$arrow.r$]
#figure(
  block(width: 100%)[
    #set par(justify: false)
    *Mono model*
    #grid(columns: (1fr, 7mm, 2fr, 7mm, 1fr), node([Source]), arrow,
      node([LLM: joint interpretation
and realization]), arrow, node([Transcript]))
    #v(3mm)
    *Hybrid*
    #grid(columns: (1fr, 4mm, 1fr, 4mm, 1fr, 4mm, 1fr, 4mm, 1fr),
      node([Source]), arrow, node([Parse #linebreak() classify]), arrow,
      node([Ground #linebreak() route]), arrow, node([MathCAT #linebreak() LLM]), arrow,
      node([Verify #linebreak() insert]))
  ],
  caption: [Candidate architectures. The present experiment compares classification stages, with conditional routing assessed by replay.],
)
#block[
#set par(justify: false)
#table(
  columns: (27mm, 1fr, 1fr), stroke: none, inset: (x: 3pt, y: 5pt),
  table.hline(stroke: 0.5pt),
  [*Criterion*], [*Mono model*], [*Hybrid*],
  table.hline(stroke: 0.35pt),
  [Context], [One joint interpretation; dependencies available within the same prompt.],
    [Explicit structure, context and claims; wrong upstream decisions can propagate.],
  [Engineering], [Few handoffs and one output contract.],
    [More components and integration work; intermediate outputs are inspectable.],
  [Reliability], [Flexible inference, variable formatting and decisions.],
    [Stable verified labels and structure, uncertainty routed to semantic reasoning.],
  [Cost and time], [Single model call, potentially substantial input/output.],
    [Cache reusable context and route difficult cases; sequential calls can increase latency.],
  [Evaluation], [Assess overall transcript fidelity and task usefulness.],
    [Test structure, classification, grounding and realization independently, as well as overall fidelity.],
  table.hline(stroke: 0.5pt),
)
]

For a document-to-text comparison, keep the source, reader profile and
transcript-fidelity criteria fixed. Compare a joint model, tool-assisted
joint model and actual conditional hybrid execution. Record overall fidelity,
coverage, correctly identified uncertainty, source-reference accuracy,
token use and repeated elapsed-time measurements.

#link("README.md")[Experiment record and reproduction] ·
#link("results.json")[Machine-readable evidence] ·
#link("../M02-E09-isolated-block/pipeline.pdf")[Isolated-request prototype]
