// AI author: Codex (OpenAI). Flowchart with real PDF crops and proposed model reasoning demands.
#set document(title: "Reader-aware PDF-to-transcript pipeline", author: "Codex (OpenAI)")
#set page(paper: "a4", flipped: true, margin: (x: 20mm, y: 16mm))
#set text(font: "New Computer Modern", size: 11pt, lang: "en", fill: black, fallback: false)
#set par(justify: false, leading: 0.65em, spacing: 0.4em)
#show math.equation: set text(font: "New Computer Modern Math")

#let stage(label, role, file, note, h: 31mm) = block(width: 100%, stroke: 0.6pt, inset: 5pt)[
  #strong(label)
  #linebreak()
  #text(size: 9pt, weight: "bold")[#role]
  #v(0.5mm)
  #align(center, image("images/" + file + ".png", width: 100%, height: h, fit: "contain"))
  #text(size: 9pt)[#note]
]
#let process(label, role, note) = block(width: 100%, stroke: 0.6pt, inset: 5pt)[
  #strong(label)
  #linebreak()
  #text(size: 9pt, weight: "bold")[#role]
  #linebreak()
  #text(size: 9pt)[#note]
]
#let arrow = align(center + horizon, text(size: 14pt)[$arrow.r$])
#align(center)[
  #text(size: 14pt, weight: "bold")[Reader-aware PDF-to-transcript pipeline]
  #linebreak()
  #text(size: 9pt)[M02-E06 · Original two-formula prototype · AI author: Codex (OpenAI)]
]
#v(1mm)
#grid(
  columns: (1fr, 8mm, 1fr, 8mm, 1fr),
  align: top,
  stage("1. Source PDF", "INPUT · no model", "source", [The mathematical document and its written expressions.]),
  arrow,
  stage("2. Locate and collect prefix", "TOOL · no model · executed", "selected", [Poppler extracts formula bounds and preceding content. PDFKit adds review annotations.]),
  arrow,
  stage("3. Ground the context packet", "LLM · low–high · authored illustration", "packet", [
    Low for explicit definitions. High for dependencies or inferred intent.
    #strong[READER · no model.] Profile preferences.
  ]),
)
#block(width: 100%, height: 8mm)[
  #place(top + left, dx: 216.83mm, line(end: (0mm, 3mm), stroke: 0.7pt))
  #place(top + left, dx: 62.25mm, dy: 3mm, line(end: (154.58mm, 0mm), stroke: 0.7pt))
  #place(top + left, dx: 62.25mm, dy: 3mm, line(end: (0mm, 4mm), stroke: 0.7pt))
  #place(top + left, dx: 62.25mm, dy: 7mm, line(end: (-1.3mm, -2mm), stroke: 0.7pt))
  #place(top + left, dx: 62.25mm, dy: 7mm, line(end: (1.3mm, -2mm), stroke: 0.7pt))
]
#grid(
  columns: (1fr, 8mm, 1fr),
  align: top,
  process("4. Generate the selected reading", "LLM · low–medium · authored illustration", [Low for resolved expressions, medium for reader adaptation, high for complex proof explanations. Unresolved meaning returns to grounding.]),
  arrow,
  process("5. Check and verify", "TOOL · no model · executed checks", [Schema, evidence order, exact arithmetic and text checks. Independent semantic review by human or LLM (high) remains pending.]),
)
#block(width: 100%, height: 8mm)[
  #place(top + left, dx: 194.75mm, line(end: (0mm, 3mm), stroke: 0.7pt))
  #place(top + left, dx: 62.25mm, dy: 3mm, line(end: (132.5mm, 0mm), stroke: 0.7pt))
  #for x in (62.25mm, 194.75mm) {
    place(top + left, dx: x, dy: 3mm, line(end: (0mm, 4mm), stroke: 0.7pt))
    place(top + left, dx: x, dy: 7mm, line(end: (-1.3mm, -2mm), stroke: 0.7pt))
    place(top + left, dx: x, dy: 7mm, line(end: (1.3mm, -2mm), stroke: 0.7pt))
  }
]
#grid(
  columns: (1fr, 8mm, 1fr),
  align: top,
  stage("6a. Review exports: inline packet and diff", "TOOL · no model · executed", "diff", [Red minus marks the original formula. Green plus marks the selected spoken replacement.], h: 35mm),
  [],
  stage("6b. Clean reading copy", "TOOL · no model · executed", "clean", [Box the selected verbalized formulas within continuous prose. Greek letters and operators become words.], h: 35mm),
)
#v(0.5mm)
#text(size: 9pt)[Figure 1. Actual PDF crops. Reasoning weights are proposed estimates. Tools executed formula selection, prefix extraction, checks and formatting. Semantic grounding and narration are authored examples.]
