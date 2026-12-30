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
  stage("2. Locate and collect context", "TOOL · no model · executed", "selected", [Poppler extracts formula bounds, prefix and adjacent prose. PDFKit marks the formulas.]),
  arrow,
  stage("3. Ground the context packet", "LLM · low–high · authored illustration", "packet", [
    Extract typed claims with exact quotes. Low for direct definitions, high for dependencies and intent hypotheses.
    #strong[READER PARAMETERS · no model.] Delivery mode, knowledge, goal.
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
  process("4. Generate an in-place reading", "LLM · low–medium · authored illustration", [Low for resolved expressions, medium for adaptation, high for proofs. Use surrounding prose to avoid repetitive definitions and improve continuity.]),
  arrow,
  process("5. Automated verification gate", "TOOL · no model + LLM · high", [Tool validates quotes, scope, arithmetic and text. Separate model checks semantics and fit, then passes, retries or withholds. No manual gate.]),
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
#text(size: 9pt)[Figure 1. Actual PDF crops. Tools executed selection, prefix extraction and fixture checks. Semantic runner preflight passes. No local model is installed, so the semantic examples are authored. Reasoning weights are proposed.]
