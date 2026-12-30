// AI author: Codex (OpenAI). Flowchart with crops from the actual generated PDFs.
#set document(title: "Reader-aware PDF-to-transcript pipeline", author: "Codex (OpenAI)")
#set page(paper: "a4", flipped: true, margin: (x: 20mm, y: 16mm))
#set text(font: "New Computer Modern", size: 11pt, lang: "en", fill: black, fallback: false)
#set par(justify: false, leading: 0.65em, spacing: 0.4em)
#show math.equation: set text(font: "New Computer Modern Math")

#let stage(label, file, note, h: 36mm) = block(width: 100%, stroke: 0.6pt, inset: 5pt)[
  #strong(label)
  #v(1mm)
  #align(center, image("images/" + file + ".png", width: 100%, height: h, fit: "contain"))
  #text(size: 9pt)[#note]
]
#let arrow = align(center + horizon, text(size: 14pt)[$arrow.r$])
#align(center)[
  #text(size: 14pt, weight: "bold")[Reader-aware PDF-to-transcript pipeline]
  #linebreak()
  #text(size: 9pt)[M02-E06 · Working prototype with an original two-formula lesson · AI author: Codex (OpenAI)]
]
#v(2mm)
#grid(
  columns: (1fr, 8mm, 1fr, 8mm, 1fr),
  align: top,
  stage("1. Source PDF", "source", [Original mathematical document. Prose and formulas remain in reading order.]),
  arrow,
  stage("2. Locate and box formulas", "selected", [Poppler locates numbered formulas. PDFKit adds two persisted review annotations.]),
  arrow,
  stage("3. Context packet and profile", "packet", [Extracted prefix with authored assumptions, context and purpose, plus declared reader preferences.]),
)
#block(width: 100%, height: 10mm)[
  #place(top + left, dx: 216.83mm, line(end: (0mm, 4mm), stroke: 0.7pt))
  #place(top + left, dx: 62.25mm, dy: 4mm, line(end: (154.58mm, 0mm), stroke: 0.7pt))
  #for x in (62.25mm, 194.75mm) {
    place(top + left, dx: x, dy: 4mm, line(end: (0mm, 5mm), stroke: 0.7pt))
    place(top + left, dx: x, dy: 9mm, line(end: (-1.3mm, -2mm), stroke: 0.7pt))
    place(top + left, dx: x, dy: 9mm, line(end: (1.3mm, -2mm), stroke: 0.7pt))
  }
]
#grid(
  columns: (1fr, 8mm, 1fr),
  stage("4a. Inline review PDF", "inline", [Boxed original equation followed by the candidate readings. Context and profile metadata remain available for inspection.], h: 54mm),
  [],
  stage("4b. Clean reading copy", "clean", [Choose a nonvisual profile and replace the equation with continuous spoken text. Greek letters and operators are rendered as words.], h: 54mm),
)
#v(1mm)
#text(size: 9pt)[Figure 1. Actual PDF crops from the local prototype. Selection is executed against the source PDF. Context packets and transcripts are authored. General formula detection and automatic semantic context selection remain research tasks.]
