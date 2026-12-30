// AI author: Codex (OpenAI). Text-only rendering of the selected profile, with formula-replacement passages boxed.
#import "style.typ": academic
#set document(title: "The average and the difference — clean transcript", author: "Codex (OpenAI)")
#show: academic
#set page(numbering: none)
#let paragraphs = read("clean.txt").trim().split("\n\n")
#align(center)[
  #text(size: 14pt, weight: "bold")[#paragraphs.first()]
  #linebreak()
  #text(size: 9pt)[#paragraphs.at(1)]
]
#v(2mm)
#for (index, paragraph) in paragraphs.slice(2).enumerate() {
  if calc.rem(index, 2) == 1 {
    block(
      width: 100%,
      breakable: false,
      stroke: 0.7pt + black,
      fill: luma(97%),
      inset: (x: 7pt, y: 5pt),
      above: 0.6em,
      below: 0.6em,
    )[#paragraph]
  } else {
    paragraph
    parbreak()
  }
}
