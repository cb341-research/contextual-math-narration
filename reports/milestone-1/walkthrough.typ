// Codex (OpenAI), AI author. Visual source for the local narrated MP4.
#let r = json("review.json")
#set document(title: "Milestone 1 walkthrough", author: ("Codex (OpenAI)",))
#let ink = rgb("#132d3a")
#let teal = rgb("#176d70")
#let gray = rgb("#526875")
#let pale = rgb("#eaf2f1")
#let gold = rgb("#e1ad5b")
#set page(width: 12in, height: 6.75in, margin: (x: 0.57in, top: 0.44in, bottom: 0.6in),
  fill: white,
  footer: context grid(columns: (1fr, auto), text(size: 11pt, fill: gray)[Codex (OpenAI) · AI-authored walkthrough · Project direction: Dani Bengl], text(size: 11pt, fill: gray)[#counter(page).display("1 / 1", both: true)]))
#set text(font: "Arial", size: 19pt, fill: ink, lang: "en")
#set par(leading: .55em)
#let box(body) = block(width: 100%, inset: 13pt, fill: pale, radius: 4pt, body)
#let section(title) = block(width: 100%)[#text(size: 14pt, weight: "bold", fill: teal, title)]
#let bullet-row(b) = grid(columns: (18pt, 1fr), gutter: 6pt, align: horizon,
    rect(width: 7pt, height: 7pt, fill: teal, stroke: none),
    text(size: 20pt, b))
#for (i, s) in r.video.enumerate() {
  section(s.title)
  v(10pt)
  block(width: 100%)[#text(size: if i == 1 { 48pt } else { 35pt }, weight: "bold", s.headline)]
  v(9pt)
  if i == 1 {
    for (index, reading) in s.bullets.enumerate() {
      block(width: 100%, inset: 8pt, fill: pale, radius: 3pt)[
        #grid(columns: (90pt, 1fr), gutter: 8pt, align: horizon,
          text(size: 15pt, weight: "bold", fill: teal, ("Finite set", "Matrix", "Real number", "Unknown").at(index)),
          text(size: 19pt, reading))
      ]
      v(3pt)
    }
    text(size: 13pt, fill: gray)[Actual English prior-context benchmark outputs · c04–c07]
  } else if i == 2 {
    grid(columns: (54fr, 34fr, 44fr), gutter: 0pt,
         rect(width: 100%, height: 36pt, stroke: none, fill: gray, align(center, text(size: 23pt, fill: white, weight: "bold")[54])),
         rect(width: 100%, height: 36pt, stroke: none, fill: gold, align(center, text(size: 23pt, weight: "bold")[34])),
         rect(width: 100%, height: 36pt, stroke: none, fill: teal, align(center, text(size: 23pt, fill: white, weight: "bold")[44])))
    grid(columns: (54fr, 34fr, 44fr), gutter: 0pt,
         text(size: 14pt)[Literal fallback], text(size: 14pt)[Structural fallback], text(size: 14pt)[Other pattern responses])
    v(11pt)
    for b in s.bullets.slice(1) { bullet-row(b); v(8pt) }
    text(size: 12pt, fill: gray)[Counts from common benchmark results. The 44 include 14 explicit ambiguity responses.]
  } else if i == 5 {
    for (index, b) in s.bullets.enumerate() {
      block(width: 100%, inset: 9pt, fill: pale, radius: 4pt)[#text(size: 17pt, weight: "bold", b)]
      if index < s.bullets.len() - 1 { align(center, text(size: 14pt, fill: teal)[↓]) }
    }
    text(size: 13pt, fill: gray)[Proposed flow · actual reader adapters and playback remain to be tested.]
  } else if i == 6 {
    for example in s.audio_examples {
      box[#text(size: 14pt, fill: teal, weight: "bold")[#upper(example.language) · #example.voice · recorded reference audio]
        #v(3pt)
        #text(size: 22pt)[#example.transcript]]
      v(7pt)
    }
    text(size: 13pt, fill: gray)[Actual project reference clips · macOS say · not model predictions]
  } else {
    for b in s.bullets {
      bullet-row(b)
      v(9pt)
    }
    if i == 0 {
      v(4pt)
      box[#text(size: 18pt, weight: "bold", fill: teal)[What we know · what remains open · software decision]]
    }
  }
  if i < r.video.len() - 1 { pagebreak() }
}
