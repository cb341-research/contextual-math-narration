// AI author: Codex (OpenAI). Shared single-column academic template.
#let academic-article(title: "", numbering: "1", body) = {
  set document(title: title, author: "Codex (OpenAI)")
  set page(
    paper: "a4",
    margin: (x: 40mm, top: 30mm, bottom: 35mm),
    numbering: "1",
    footer: context align(center, text(size: 9pt, counter(page).display("1"))),
  )
  set text(font: "New Computer Modern", size: 11pt, lang: "en",
    fill: black, fallback: false, overhang: false)
  set par(justify: true, leading: 0.65em, spacing: 1.2em)
  set heading(numbering: numbering)
  show heading: set par(justify: false)
  show heading: set text(size: 11pt, weight: "bold", hyphenate: false)
  show heading: set block(above: 1.3em, below: 0.6em, sticky: true)
  show math.equation: set text(font: "New Computer Modern Math")
  show math.equation.where(block: true): set text(size: 14pt)
  show figure.caption: set text(size: 9pt)
  show figure.caption: set par(justify: false)
  show raw: set text(font: "DejaVu Sans Mono", size: 9pt)
  show link: underline
  body
}

#let article-title(title, subtitle: none, credits: none) = block(
  width: 100%, breakable: false, below: 1.2em,
)[
  #align(center)[
    #text(size: 14pt, weight: "bold", title)
    #if subtitle != none { v(0.4em); subtitle }
    #if credits != none { v(0.65em); credits }
  ]
]

#let abstract(body) = block(
  inset: (x: 5mm), above: 0.6em, below: 1.1em,
)[
  #align(center)[*Abstract*]
  #body
]

// Each comparison row is independently unbreakable. The rule and grid
// dimensions follow the M02 academic layout specification.
#let reading-row(label, body, spoken: false) = block(
  width: 100%, breakable: false, above: 0pt, below: 0pt,
  inset: (top: 3pt, bottom: 3pt),
)[
  #grid(
    columns: (32mm, 94mm), column-gutter: 4mm,
    align: top,
    block(inset: (top: if spoken { 4pt } else { 0pt }))[
      #set par(justify: false)
      #strong(label)
    ],
    if spoken {
      block(width: 100%, fill: luma(96%), stroke: (left: 0.45pt + black),
        inset: (x: 5pt, y: 4pt))[
        #set par(justify: false)
        #body
      ]
    } else {
      body
    },
  )
]

#let reading-rule(sticky: false) = block(sticky: sticky, above: 0.35em, below: 0.35em)[
  #line(length: 100%, stroke: 0.5pt + black)
]
