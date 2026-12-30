// AI author: Codex (OpenAI). Actual source crops, model context and structured results.
#import "/docs/templates/academic-article.typ": academic-article, article-title, reading-row, reading-rule
#show: academic-article.with(title: "Isolated equation transcription")
#let r = json("results.json")
#let g = r.grounding.response
#let calls = r.realizations
#let selected = calls.find(c => c.stage == "realize-json")
#let display = [$ x=A^(-1)b $]
#let model = r.grounding.model

#article-title([Isolated equation transcription],
  subtitle: [A reproducible linear-algebra experiment · M02-E09],
  credits: [Research direction: Dani Bengl · AI author: Codex (OpenAI) #linebreak() 30 December 2026])

The target is equation (2) in an original linear-algebra fixture. The experiment compares structured XML and JSON requests using Codex, with each stage and its measured latency retained.

= Source

#figure(image("images/source.png", width: 115mm),
  caption: [Source PDF, page 1, cropped to the authored content. #link("source.pdf")[Full source].])

= Highlight

#figure(image("images/highlight.png", width: 115mm),
  caption: [Tool-extracted bounding box for equation (2), marked by a persisted PDFKit annotation. #link("highlight.pdf")[Highlighted PDF].])

#block(width: 100%, breakable: false)[
= Isolated context and assumption extraction

Model extraction (low effort), source-quote checks and deterministic request assembly.
The box shows the mathematical and editorial content. #link("request.xml")[Exact XML]
and #link("results.json")[JSON] preserve the original strings and PDF locator.

#block(width: 100%, stroke: 0.65pt, inset: 6pt, breakable: false)[
  #set par(spacing: 0.45em)
  #raw("<equation id=\"F2\">")
  #h(1fr) #raw(r.input.target.latex)
  #align(center, display)
  #line(length: 100%, stroke: 0.45pt)
  *Preceding source regions (grounding only)*

  *P1.* Let $K = RR$ be the field of real numbers. Let $A in M_(2 times 2)(K)$
  be an invertible matrix, and let $b,x in K^2$ be column vectors. We seek the
  unique vector $x$ satisfying the following equation.

  *F1.* $A x=b$ (equation 1).

  *P2.* The inverse matrix $A^(-1)$ exists because $A$ is invertible. Multiplying
  the equation by this inverse from the left yields the solution.

  #line(length: 100%, stroke: 0.45pt)
  *Extracted typed assumptions* #h(1fr) #text(size: 9pt)[#g.assumptions.len() claims, tool-checked quotes]
  #let typ = (
    A1: [$K=RR$ (field)],
    A2: [$A in M_(2 times 2)(K)$ ($2 times 2$ matrix)],
    A3: [$A$ is invertible],
    A4: [$b in K^2$ (column vector)],
    A5: [$x in K^2$ (column vector)],
    A6: [$A^(-1)$ exists],
    A7: [$A^(-1) in M_(2 times 2)(K)$ ($2 times 2$ matrix)],
  )
  #table(
    columns: (11mm, 1fr, 23mm),
    stroke: none, inset: (x: 0pt, y: 2.5pt),
    table.hline(stroke: 0.45pt),
    [*ID*], [*Type / condition*], [*Evidence*],
    table.hline(stroke: 0.35pt),
    ..g.assumptions.map(a => ([#a.id], typ.at(a.id),
      [#a.evidence_id · #text(size: 9pt, style: "italic", if a.status == "derived" {"derived"} else {"stated"})])).flatten(),
    table.hline(stroke: 0.45pt),
  )
  *Previous statements and proof dependencies*

  S1 (P1). Goal: unique $x in K^2$ satisfying $A x=b$.

  S2 (F1). Previously stated equation $A x=b$.

  S3 (P2). Invertibility implies existence of $A^(-1)$.

  S4 (P2). Derived: $A^(-1)(A x)=A^(-1)b$; hence
  $(A^(-1) A)x=I_2 x=x=A^(-1)b$.

  *Possible writer intention (LLM hypotheses)*

  P1: obtain an explicit expression for the unique solution of the system
  over the real numbers.

  P2: justify that formula by left multiplication with the inverse matrix
  and application of the inverse identity.

  *Immediate surrounding text (editorial fit only)*

  Before: P2 in full, as reproduced above.

  After: #r.input.editorial.after

  *Reader preferences (declared input)*

  Audio-only; visual access: none. First linear algebra course. Goal:
  understand the solution expression while following source prose. Concise
  detail; spell symbols as words; start equation reference cue.

  #line(length: 100%, stroke: 0.45pt)
  #text(size: 9pt)[Source identifier: F2, page 1. Complete exact request representations:
    #link("request.xml")[XML] and #link("results.json")[JSON].]
  #raw("</equation>")
]
]

#block(width: 100%, sticky: true)[
= LLM output

The three calls use #model with a schema-constrained final response. The #link("results.json")[complete responses] retain the public justification and claim IDs. See the #link("https://developers.openai.com/api/docs/guides/structured-outputs")[OpenAI structured-output documentation].
]

#for c in calls {
  let label = if c.stage == "realize-json" { "JSON / low" } else if c.effort == "high" { "XML / high" } else { "XML / low" }
  reading-row(label, if c.status == "completed" { c.response.transcript } else { c.error }, spoken: true)
  if c.status == "completed" {
    block(inset: (left: 36mm), above: 0pt, below: 0.5em)[
      #text(size: 9pt)[Used claims: #c.response.used_claim_ids.join(", ").]
    ]
  }
}

#heading(level: 2, numbering: none)[Latency]

#table(
  columns: (1fr, 20mm, 23mm, 23mm),
  stroke: none, inset: (x: 2pt, y: 5pt),
  align: (left, right, right, right),
  table.hline(stroke: 0.5pt),
  [*Stage*], [*Time (s)*], [*Input tok.*], [*Output tok.*],
  table.hline(stroke: 0.35pt),
  [Ground / low], [#r.grounding.latency_seconds], [#r.grounding.usage.input_tokens], [#r.grounding.usage.output_tokens],
  ..calls.map(c => (
    if c.stage == "realize-json" {"JSON / low"} else if c.effort == "high" {"XML / high"} else {"XML / low"},
    str(c.latency_seconds),
    if c.usage == none {"—"} else {str(c.usage.input_tokens)},
    if c.usage == none {"—"} else {str(c.usage.output_tokens)},
  )).flatten(),
  table.hline(stroke: 0.5pt),
)
Wall times include CLI startup and service time. Realization calls ran concurrently; token counts include the runtime prompt and cache hits. These single observations are descriptive. Source quotes and claim IDs passed mechanical checks. General semantic verification remains open.

= Optional diff

Selected: JSON/low, for explicit product order and vector terminology. The tool adds the equation reference cue.

The inverse matrix $A^(-1)$ exists because $A$ is invertible. Multiplying the
equation by this inverse from the left yields the solution.

#block(width: 100%, stroke: (left: 0.8pt + rgb("#9c2525")), inset: 6pt)[
  #text(fill: rgb("#9c2525"))[− Source formula (2)]
  #align(center, text(fill: rgb("#9c2525"), display))
]
#block(width: 100%, stroke: (left: 0.8pt + rgb("#176a32")), inset: 6pt)[
  #text(fill: rgb("#176a32"), "+ Equation two. " + selected.response.transcript)
]

We can now use the solution to calculate the two unknown coordinates.

#link("README.md")[Reproduction record] · #link("request.xml")[Exact XML request] ·
#link("results.json")[Measured calls and prompts]
