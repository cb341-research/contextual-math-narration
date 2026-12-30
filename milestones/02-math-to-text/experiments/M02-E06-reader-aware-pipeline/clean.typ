// AI author: Codex (OpenAI). Text-only rendering of the audio-beginner profile.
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
#for paragraph in paragraphs.slice(2) {
  paragraph
  parbreak()
}
