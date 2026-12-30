// AI author: Codex (OpenAI). Semantic diff between the source formula and its selected spoken replacement.
#import "style.typ": academic, title, data, math-body, transcript
#set document(title: "Formula-to-transcript diff", author: "Codex (OpenAI)")
#show: academic
#set page(numbering: none)
#let removed = rgb("#9b2429")
#let added = rgb("#21673e")

#title("Formula-to-transcript diff", subtitle: [Review view · selected nonvisual reading])
#v(1.5mm)
#for b in data.blocks {
  block(above: 0.65em, below: 0.65em)[#b.prose]
  block(
    width: 100%, breakable: false, fill: rgb("#f9eded"),
    stroke: (left: 1pt + removed), inset: (x: 7pt, y: 5pt),
    above: 0.4em, below: 0.3em,
  )[
    #set text(fill: removed)
    #strong([− Original formula]) #h(1fr) #text(size: 9pt)[Source equation (#b.equation_number)]
    #align(center, math-body(b))
  ]
  block(
    width: 100%, breakable: false, fill: rgb("#edf5ee"),
    stroke: (left: 1pt + added), inset: (x: 7pt, y: 5pt),
    above: 0.3em, below: 0.65em,
  )[
    #set par(justify: false)
    #set text(fill: added)
    *+ Replacement transcript.*
    #transcript(b, data.selected_clean_profile)
  ]
}
