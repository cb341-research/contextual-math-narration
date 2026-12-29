// AI author: Codex (OpenAI). Example atlas for mathematical document-to-text.
#let atlas = json("examples.json")
#let ink = rgb("#132d3a")
#let teal = rgb("#176d70")
#let muted = rgb("#526875")
#let line-gray = rgb("#dce4e7")
#let pale = rgb("#eaf2f1")
#let amber = rgb("#fff0da")
#let rose = rgb("#f8e1e3")
#let blue = rgb("#e2eefa")
#set document(title: "M02 · Mathematical interpretation atlas", author: ("Codex (OpenAI)",))
#set page(paper: "a4", margin: (x: 16mm, top: 14mm, bottom: 18mm),
  header: align(right, text(size: 8pt, fill: muted)[M02 · Mathematical document-to-text · Example atlas]),
  footer: context [
    #line(length: 100%, stroke: .5pt + line-gray)
    #grid(columns: (1fr, auto),
      text(size: 8pt, fill: muted)[AI-authored candidates: Codex (OpenAI) · Research direction: Dani Bengl],
      text(size: 8pt, fill: muted)[#counter(page).display("1 / 1", both: true)])
  ])
#set text(font: "Arial", size: 11pt, fill: ink, lang: "en")
#set par(leading: .4em, spacing: 4pt)
#set block(spacing: 2pt)
#let label(body, color: teal) = text(size: 9.5pt, weight: "bold", fill: color, body)
#let small(body) = text(size: 8.5pt, fill: muted, body)
#let source-box(body) = block(width: 100%, fill: rgb("#f4f6f7"), radius: 3pt, inset: 8pt, body)
#let formula-body(body) = block(width: 100%, height: 72pt,
  align(center + horizon, text(size: 30pt, body)))
#let extra-formulas = (
  "A06": $a dot b$,
  "A07": $[a,b]$,
  "A08": $⟨a,b⟩$,
  "A09": $log x$,
  "A10": $n in NN$,
  "A11": $Delta x$,
  "A12": $norm(x)$,
  "A13": $A B$,
  "A14": $A^∗$,
  "A15": $a ∼ b$,
  "S03": $sum_(k=1)^n (u_(k+1)-u_k), quad n in ZZ, n >= 1$,
  "S04": $mat(1, 2; 0, 1)$,
  "S05": $f(x) = cases(x^2 & x < 0, x & x >= 0), quad x in RR$,
  "S06": $-2^(3^2)$,
)
#let view-source(c) = source-box[
  #if c.visual == "inverse" {
    formula-body[$f^(-1)(y)$]
  } else if c.visual == "bars" {
    formula-body[$abs(A) = 3$]
  } else if c.visual == "prime" {
    formula-body[$x' = 2$]
  } else if c.visual == "subset" {
    formula-body[$A subset B$]
  } else if c.visual == "square" {
    formula-body[$A^2$]
  } else if c.visual == "fraction" {
    grid(columns: (1fr, 1fr), gutter: 8pt, align: horizon,
      block[
        #label[FULL STRUCTURE]
        #v(3pt)
        #block(width: 100%, height: 59pt, align(center + horizon, text(size: 20pt)[$f(x,y,z) = frac(1 + frac(x,y), z)$]))
        #v(3pt)
        #align(center, text(size: 10pt)[$y != 0, quad z != 0$])
      ],
      block(fill: rose, radius: 3pt, inset: 7pt)[
        #label(color: rgb("#9b303c"))[ACTUAL M01 FLATTENED EXTRACTION]
        #v(3pt)
        #text(font: "STIX Two Math", size: 14pt)[𝑓(𝑥, 𝑦, 𝑧) =]
        #linebreak()
        #text(font: "STIX Two Math", size: 14pt)[1 + 𝑥𝑦]
        #linebreak()
        #text(font: "STIX Two Math", size: 14pt)[𝑧]
      ])
  } else if c.visual == "quantifiers" {
    formula-body[$forall x in RR, exists y in RR: y > x$]
  } else if c.visual in ("basis-diagram", "proof-tree") {
    align(center, image(c.source.image.path, width: 100%, height: if c.visual == "proof-tree" { 159pt } else { 120pt }, fit: "contain"))
  } else if c.visual == "diamond" {
    align(center, image("figures/diamond.svg", width: 100%, height: 119pt, fit: "contain"))
  } else if c.visual == "plot" {
    align(center, text(size: 11pt, weight: "bold")[$y = x^2, quad -2 <= x <= 2$])
    v(3pt)
    align(center, image("figures/square-plot.svg", width: 100%, height: 139pt, fit: "contain"))
  } else if c.visual == "formula-extra" {
    formula-body(extra-formulas.at(c.id))
  } else if c.visual == "schematic" {
    align(center, image("figures/" + lower(c.id) + ".svg", width: 100%, height: 192pt, fit: "contain"))
  }
  #v(2pt)
  #small(c.origin.description)
]
#let status-color(status) = {
  if status in ("context-supported", "source-supported") { pale }
  else if status == "supported-inference" { blue }
  else if status in ("unresolved", "under-specified") { amber }
  else { rose }
}
#let status-label(status) = (
  "context-supported": "Grounded with context",
  "source-supported": "Supported by source",
  "supported-inference": "Supported inference",
  "unresolved": "Unresolved",
  "under-specified": "Under-specified",
  "distorted": "Distorted claim",
  "unsupported-emphasis": "Unsupported emphasis",
).at(status)
#let candidate-row(c, compact: false) = block(width: 100%, breakable: false, stroke: (bottom: .5pt + line-gray), inset: (y: if compact { 5pt } else { 8pt }))[
  #grid(columns: (110pt, 1fr), gutter: 10pt,
    [
      #text(weight: "bold", size: if compact { 10.5pt } else { 12pt })[#c.label]
      #linebreak()
      #box(fill: status-color(c.status), radius: 2pt, inset: (x: 5pt, y: 3pt),
        text(size: 8pt, weight: "bold", status-label(c.status)))
    ],
    [
      #text(size: if compact { 8.8pt } else { 9.8pt }, fill: muted)[#c.condition.description]
      #linebreak()
      #text(size: if compact { 9.6pt } else { 11.5pt }, weight: "medium")[“#c.transcript.en”]
      #linebreak()
      #text(size: if compact { 8.8pt } else { 10pt }, fill: muted)[*Difference:* #c.difference]
    ])
]
#for (i, c) in atlas.cases.enumerate() {
  label[#c.id · #upper(c.ambiguity_kind)]
  v(2pt)
  block(width: 100%)[#text(size: 22pt, weight: "bold")[#c.title]]
  v(5pt)
  view-source(c)
  v(5pt)
  grid(columns: (1fr, 1fr), gutter: 7pt,
    block(width: 100%, fill: pale, inset: 7pt, radius: 2pt)[
      #label[EXPLICIT OR ESTABLISHED EVIDENCE]
      #linebreak()
      #text(size: if c.id == "G04" { 9pt } else { 10pt })[#c.visible_or_established]
    ],
    block(width: 100%, fill: amber, inset: 7pt, radius: 2pt)[
      #label[WHAT REMAINS AMBIGUOUS]
      #linebreak()
      #text(size: if c.id == "G04" { 9pt } else { 10pt })[#c.ambiguity]
    ])
  v(5pt)
  text(size: 12pt, weight: "bold", fill: teal)[Competing transcript candidates]
  for candidate in c.candidates {
    candidate-row(candidate, compact: c.id in ("G01", "G04"))
  }
  v(5pt)
  block(width: 100%, radius: 3pt, fill: pale, inset: 6pt, breakable: false)[
    #label[QUESTION FOR THE AUTHOR OR HUMAN REVIEWER]
    #linebreak()
    #text(size: 11pt, weight: "bold")[#c.author_question]
  ]
  v(3pt)
  small[Illustrative AI-authored candidates, including deliberately ambiguous or wrong readings. Author intention and human judgments remain unverified. German candidates are in examples.json.]
  if i < atlas.cases.len() - 1 { pagebreak() }
}
