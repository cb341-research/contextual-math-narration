// AI author: Codex (OpenAI). Academic rendering template for the interim research record.
#set document(title: "M02 — Interim results and research question chain", author: "Codex (OpenAI)")
#set page(paper: "a4", margin: (x: 40mm, top: 30mm, bottom: 35mm), numbering: "1",
  footer: context align(center, text(size: 9pt, counter(page).display("1"))))
#set text(font: "New Computer Modern", size: 11pt, lang: "en", fill: black, fallback: false)
#set par(justify: true, leading: 0.65em, spacing: 0.5em)
#set heading(numbering: none)
#show heading: set par(justify: false)
#show heading.where(level: 1): it => align(center, text(size: 14pt, weight: "bold", it.body))
#show heading.where(level: 2): set text(size: 14pt, weight: "bold")
#show math.equation: set text(font: "New Computer Modern Math")
#show link: underline
#show raw: set text(font: "DejaVu Sans Mono", size: 9pt)

$body$
