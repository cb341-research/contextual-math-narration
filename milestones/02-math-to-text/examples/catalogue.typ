// AI author: Codex (OpenAI). Mathematical interpretation atlas.
#import "inline-format.typ": inline
#let atlas = json("examples.json")
#set document(title: "M02 · Mathematical interpretation atlas", author: ("Codex (OpenAI)",))
#set page(paper: "a4", margin: (x: 40mm, top: 30mm, bottom: 35mm), numbering: "1",
  footer: context align(center, text(size: 9pt, counter(page).display("1"))))
#set text(font: "New Computer Modern", size: 11pt, lang: "en", fill: black, fallback: false, overhang: false)
#set par(justify: true, leading: 0.65em, spacing: 1.2em)
#set heading(numbering: none)
#show heading: set par(justify: false)
#show heading: set text(hyphenate: false)
#show heading.where(level: 1): set text(size: 14pt, weight: "bold")
#show heading.where(level: 2): set text(size: 11pt, weight: "bold")
#show math.equation: set text(font: "New Computer Modern Math")
#set raw(theme: none)
#show raw: set text(font: "DejaVu Sans Mono", size: 9pt, fallback: false)
#show figure.caption: set text(size: 9pt)
#show figure.caption: set par(justify: false)
#set figure(supplement: [Figure], numbering: "1")

#heading(level: 1)[Mathematical interpretation atlas]
#text[Research direction, programming analogy and supplied examples: Dani Bengl. AI author: Codex (OpenAI). 29 December 2026.]

This development atlas contains #atlas.cases.len() example families and #atlas.cases.map(c => c.candidates.len()).sum() candidate readings. It compares mathematical meaning, recoverable structure and communicative focus. Candidate conditions identify the evidence or reading goal under which a reading is proposed. Deliberately distorted, under-specified and unsupported readings are labelled explicitly. Independent human judgments, author intention and provider evaluation remain unverified. The bilingual candidate data and detailed source provenance are available in #raw("examples.json").

The examples reuse the M01 ambiguity cases A02, the recorded fraction-extraction fixture S01 and the quantifier pattern S02. A01 follows Dani Bengl's motivating inverse-notation example. G01 redraws the user-supplied change-of-basis diagram from 27 December 2026, retaining its four nodes, arrow directions and labels; the original diagram's creator is unestablished. G04 reproduces the supplied proof-tree crop matching Dani Bengl's *Exploring notations for proofs* as source evidence. The remaining examples and drawings are original AI-authored development material. The original supplied images are retained in the source folder. The figures below use grayscale; their numbered captions identify the exhibits.

#let exhibit(body) = block(width: 100%, breakable: false, inset: (y: 0.4em), align(center, text(size: 14pt, body)))
#let formulas = (
  "A01": $f^(-1)(y)$,
  "A02": $abs(A) = 3$,
  "A03": $x' = 2$,
  "A04": $A subset B$,
  "A05": $A^2$,
  "S02": $forall x in RR, exists y in RR: y > x$,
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
  "S05": $f(x) = cases(x^2 & quad "if" x < 0, x & quad "if" x >= 0), quad x in RR$,
  "S06": $-2^(3^2)$,
)

// The original stand-alone SVGs carry their own credit. The document credits the figures in its front matter.
#let atlas-image(path) = {
  let svg = read(path).replace(regex("<text[^>]*>AI-authored figure · Codex \\(OpenAI\\)</text>"), "")
  image(bytes(svg), format: "svg", width: 100%)
}
#let diagram-node(body) = block(width: 100%, stroke: 0.5pt, inset: 4pt, align(center, body))
#let basis-diagram = block(width: 100%)[
  #set par(justify: false)
  #set text(hyphenate: false)
  #grid(
    columns: (45mm, 40mm, 45mm), align: center + horizon, row-gutter: 4pt,
    diagram-node[Vector in #linebreak() new basis],
    [Multiply by $P$ #linebreak() $arrow.r.long$],
    diagram-node[Vector in #linebreak() standard basis],
    [Multiply by #linebreak() $M' = P^(-1) M P$ #linebreak() $arrow.b$], [],
    [Multiply by $M$ #linebreak() $arrow.b$],
    diagram-node[Transformed in #linebreak() new basis],
    [Multiply by $P^(-1)$ #linebreak() $arrow.l.long$],
    diagram-node[Transformed in #linebreak() standard basis],
  )
]
#let view-source(c) = {
  if c.id in formulas {
    exhibit(formulas.at(c.id))
  } else if c.id == "S01" {
    block(width: 100%, breakable: false)[
      #grid(columns: (63mm, 63mm), gutter: 4mm, align: top,
        [Full structure #exhibit[$f(x,y,z) = frac(1 + frac(x,y), z)$] #align(center)[$y != 0, quad z != 0$]],
        [Actual M01 flattened extraction #v(0.6em) #align(center)[$f(x,y,z) =$ #linebreak() $1 + x y$ #linebreak() $z$]],
      )
    ]
  } else if c.id == "G01" {
    figure(basis-diagram, kind: image, caption: [Change-of-basis diagram, redrawn from the supplied source.])
  } else if c.id == "G04" {
    figure(image(c.source.image.path, width: 100%), caption: [Original supplied proof-tree crop.])
  } else if c.visual == "diamond" {
    figure(atlas-image("figures/diamond.svg"), caption: [Directed diamond graph.])
  } else if c.visual == "plot" {
    block(width: 100%, breakable: false)[
      #exhibit[$y = x^2, quad -2 <= x <= 2$]
      #figure(atlas-image("figures/square-plot.svg"), caption: [Function plot on the specified domain.])
    ]
  } else if c.visual == "schematic" {
    figure(atlas-image("figures/" + lower(c.id) + ".svg"), caption: inline(c.title))
  } else if c.visual == "program" {
    figure(raw(c.source.code, block: true), kind: raw, supplement: [Listing], caption: [Python source for #c.id.])
    if c.source.input_assumptions.len() > 0 {
      [Input assumptions. #c.source.input_assumptions.map(inline).join([ ])]
    } else {
      [Input assumptions. None supplied.]
    }
  }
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
#let candidate-row(c, first: false, last: false, question: none) = block(width: 100%, breakable: false, above: 0.4em, below: 0.4em)[
  #if first { line(length: 100%, stroke: 0.5pt) }
  #v(0.25em)
  #grid(columns: (32mm, 94mm), gutter: 4mm, align: top,
    [
      #set par(justify: false)
      #set text(hyphenate: false)
      #strong(inline(c.label)) #linebreak() #emph(status-label(c.status))
    ],
    [#inline(c.condition.description) #linebreak() “#inline(c.transcript.en)” #linebreak() Difference. #inline(c.difference)],
  )
  #v(0.25em)
  #if last [
    #line(length: 100%, stroke: 0.5pt)
    #v(0.4em)
    Question for the author or reviewer. #inline(question)
  ]
]
#for c in atlas.cases {
  heading(level: 1)[#c.id · #inline(c.title)]
  view-source(c)
  parbreak()
  [Evidence. #inline(c.visible_or_established)]
  parbreak()
  [Interpretive question. #inline(c.ambiguity)]
  parbreak()
  heading(level: 2)[Candidate readings (#c.id)]
  for (i, candidate) in c.candidates.enumerate() {
    candidate-row(candidate, first: i == 0, last: i == c.candidates.len() - 1, question: c.author_question)
  }
  parbreak()
}
