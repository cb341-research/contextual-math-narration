// AI author: Codex (OpenAI).
#set document(author: "Codex (OpenAI)")
#let academic = body => {
  set page(paper: "a4", margin: (x: 40mm, top: 30mm, bottom: 35mm), numbering: "1")
  set text(font: "New Computer Modern", size: 11pt, lang: "en", fill: black, fallback: false)
  set par(justify: true, leading: 0.65em, spacing: 0.75em)
  show math.equation: set text(font: "New Computer Modern Math")
  show heading.where(level: 1): set text(size: 14pt, weight: "bold")
  show figure.caption: set text(size: 9pt)
  body
}
#let title(title, subtitle: none) = align(center)[
  #text(size: 14pt, weight: "bold")[#title]
  #if subtitle != none { [#linebreak() #subtitle] }
  #linebreak()
  #text(size: 9pt)[AI author: Codex (OpenAI)]
]
#let data = json("packets.json")
#let math-body(b) = eval("$ " + b.formula_typst + " $", mode: "markup")
#let transcript(b, profile) = b.transcripts.find(t => t.profile == profile).spoken_text
