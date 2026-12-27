// AI author: Codex (OpenAI). Guided milestone walkthrough; all data from review.json.
#let r = json("review.json")
#let m = r.metrics
#set document(title: "Milestone 1 — from notation to a contextual reader", author: ("Codex (OpenAI)",))
#let paper = rgb("#f5f5ef")
#let ink = rgb("#102c36")
#let slate = rgb("#4e626b")
#let teal = rgb("#086c62")
#let mint = rgb("#70e0ba")
#let soft = rgb("#dff3eb")
#let blue = rgb("#d9e8f6")
#let amber = rgb("#f4b55b")
#let cream = rgb("#fff0db")
#let red = rgb("#9b303c")
#let rose = rgb("#f8e1e3")
#let border = rgb("#d5dfdc")
#set text(font: "Avenir Next", size: 18pt, fill: ink, lang: "en")
#set par(leading: .42em, spacing: 4pt)
#set block(spacing: 2pt)

#let panel(body, fill: white, inset: 14pt, stroke: none, height: auto) = block(
  width: 100%, height: height, fill: fill, inset: inset, radius: 8pt, stroke: stroke,
  breakable: false, body
)
#let label(body, color: slate) = text(size: 13pt, weight: "bold", fill: color, body)
#let annotation(body, color: slate) = text(size: 12pt, fill: color, body)
#let number(value, color: teal, size: 50pt) = text(size: size, weight: "bold", fill: color, value)
#let arrow(color: teal) = align(center, text(size: 29pt, weight: "bold", fill: color)[→])
#let chip(body, fill: soft, color: teal) = box(fill: fill, radius: 3pt, inset: (x: 8pt, y: 4pt), text(size: 12pt, weight: "bold", fill: color, body))
// Reserve the full mathematical glyph height. Tall vertical bars must clear
// dividers, captions and card borders even when the surrounding text uses
// a compact line height.
#let formula-box(formula, height: 64pt, size: 38pt, color: ink) = block(
  width: 100%, height: height, breakable: false,
  align(center + horizon, text(size: size, fill: color, formula))
)
#let slide(i, body, dark: false) = {
  let s = r.video.at(i)
  let fg = if dark { white } else { ink }
  let subtle = if dark { rgb("#b0d3cb") } else { slate }
  let accent = if dark { mint } else { teal }
  page(
    width: 12in, height: 6.75in,
    margin: (x: 0.52in, top: 0.35in, bottom: 0.44in),
    fill: if dark { ink } else { paper },
    footer: [
      #grid(columns: (1fr, 103pt, auto), gutter: 7pt, align: horizon,
        text(size: 10pt, fill: subtle)[Milestone 1 · Codex (OpenAI), AI author · Dani Bengl, research direction],
        grid(columns: (1fr,) * r.video.len(), gutter: 2pt,
          ..r.video.enumerate().map(((n, _)) => rect(height: 3.5pt, width: 100%, stroke: none,
            fill: if n <= i { accent } else if dark { rgb("#38515a") } else { border }))),
        text(size: 11pt, weight: "bold", fill: subtle)[#(i+1) / #r.video.len()])
    ],
    {
      set text(fill: fg)
      grid(columns: (1fr, auto), align: horizon,
        text(size: 14pt, weight: "bold", fill: accent, upper(s.title)),
        text(size: 12pt, fill: subtle)[27 DEC 2026])
      v(10pt)
      block(width: 100%, below: 14pt)[#text(size: 34pt, weight: "bold", fill: fg, s.headline)]
      v(6pt)
      body
    })
}

// Question: the same written formula has several legitimate readings.
#slide(0, dark: true)[
  #v(8pt)
  #grid(columns: (1.1fr, 46pt, 1fr), gutter: 12pt, align: horizon,
    panel(fill: rgb("#1d4148"), inset: 16pt)[
      #label(color: mint)[VISIBLE FORMULA]
      #v(5pt)
      #formula-box(height: 104pt, size: 59pt, color: white)[$ abs(A) = 3 $]
      #v(8pt)
      #line(length: 100%, stroke: .5pt + rgb("#52726f"))
      #v(9pt)
      #text(size: 15pt, fill: rgb("#d0e1dd"))[Literal reading]
      #linebreak()
      #text(size: 21pt, fill: white)[vertical bar capital A vertical bar equal sign 3]
    ],
    align(center, text(size: 42pt, weight: "bold", fill: mint)[→]),
    [
      #panel(fill: soft)[
        #label(color: teal)[FINITE SET]
        #linebreak()
        #text(size: 25pt, weight: "bold", fill: ink)[3 elements]
      ]
      #v(6pt)
      #panel(fill: blue)[
        #label(color: ink)[SQUARE MATRIX]
        #linebreak()
        #text(size: 25pt, weight: "bold", fill: ink)[determinant = 3]
      ]
      #v(6pt)
      #panel(fill: cream)[
        #label(color: red)[REAL NUMBER]
        #linebreak()
        #text(size: 25pt, weight: "bold", fill: ink)[absolute value = 3]
      ]
    ])
  #v(10pt)
  #text(size: 18pt, fill: mint, weight: "bold")[Question: can the reader use earlier definitions to choose the right meaning?]
]

// Controlled comparison with the actual baseline and contextual outputs.
#slide(1)[
  #let s = r.video.at(1)
  #panel(fill: cream, inset: 10pt)[
    #grid(columns: (112pt, 1fr, auto), gutter: 10pt, align: horizon,
      label(color: red)[DEFAULT CLEARSPEAK],
      text(size: 22pt, weight: "bold")[“#s.default_reading”],
      chip(fill: amber, color: ink)[ALL 4 CASES])
  ]
  #v(9pt)
  #grid(columns: (1fr, 28pt, 1.7fr), gutter: 9pt, align: horizon,
    label[CONTEXT CUE], [], label[ACTUAL CONTEXTUAL OUTPUT])
  #v(4pt)
  #for (i, e) in s.examples.enumerate() {
    let unknown = i == 3
    grid(columns: (1fr, 28pt, 1.7fr), gutter: 9pt, align: horizon,
      panel(fill: if unknown { cream } else { white }, inset: 9pt)[
        #text(size: 17pt, weight: "medium", e.context_cue)
      ],
      arrow(color: if unknown { red } else { teal }),
      panel(fill: if unknown { cream } else { soft }, inset: 9pt)[
        #text(size: if unknown { 16pt } else { 20pt }, weight: "bold", e.transcript)
      ])
    v(4pt)
  }
  #annotation[English benchmark, c04–c07. Formula fixed at |A| = 3. Context cues summarize the preceding evidence.]
]

// Show how the strong-looking 132/132 output count decomposes.
#slide(2)[
  #let c = m.benchmark.contextual
  #grid(columns: (1fr, 1.17fr), gutter: 15pt, align: horizon,
    panel(fill: ink, inset: 18pt)[
      #number("67%", color: mint, size: 73pt)
      #linebreak()
      #text(size: 23pt, weight: "bold", fill: white)[#c.fallbacks of #c.attempts attempts fell back]
      #v(7pt)
      #text(size: 15pt, fill: rgb("#d0e1dd"))[Every attempt emitted a transcript. Track how it was produced.]
    ],
    panel(inset: 15pt)[
      #label[TARGETED LEXICAL PROBES · EACH LANGUAGE]
      #v(9pt)
      #for (scope, caption) in (("none","No context"),("neighbor","Neighboring"),("prior","Prior + neighbor")) {
        let p = c.targeted_probes.en.at(scope)
        grid(columns: (100pt, 1fr, 36pt), gutter: 5pt, align: horizon,
          text(size: 14pt, caption),
          block(width: 100%, fill: border, radius: 2pt, height: 13pt)[
            #rect(width: (p.passed / p.total * 100%), height: 13pt, radius: 2pt, stroke: none, fill: teal)
          ],
          text(size: 15pt, weight: "bold")[#p.passed/13])
        v(9pt)
      }
      #annotation[Development corpus. Held-out accuracy remains unknown.]
    ])
  #v(11pt)
  #label[132 CONTEXTUAL ROWS · ALL LANGUAGES AND SCOPES]
  #v(5pt)
  #grid(columns: (54fr, 34fr, 14fr, 30fr), gutter: 0pt, align: center,
    rect(width: 100%, height: 36pt, fill: slate, stroke: none, align(center, text(size: 24pt, weight: "bold", fill: white)[54])),
    rect(width: 100%, height: 36pt, fill: amber, stroke: none, align(center, text(size: 24pt, weight: "bold")[34])),
    rect(width: 100%, height: 36pt, fill: blue, stroke: none, align(center, text(size: 24pt, weight: "bold")[14])),
    rect(width: 100%, height: 36pt, fill: teal, stroke: none, align(center, text(size: 24pt, weight: "bold", fill: white)[30])))
  #grid(columns: (54fr, 34fr, 14fr, 30fr), gutter: 0pt,
    annotation[Literal fallback], annotation[Structural fallback], annotation[Explicit ambiguity], annotation[Other patterns])
  #v(12pt)
  #text(size: 18pt, weight: "bold", fill: teal)[All 60 common proof-group attempts used fallback. Coverage matters.]
]

// A specific observed false link, with a concrete corrective behavior.
#slide(3)[
  #let p = r.adversarial_probes.find(p => p.id == "unrelated-determinant")
  #grid(columns: (1fr, 42pt, 1fr), gutter: 12pt, align: horizon,
    [
      #panel(fill: white, inset: 13pt)[
        #label[EARLIER TEXT]
        #v(5pt)
        #text(size: 23pt)[The determinant of #text(fill: red, weight: "bold")[B] is 5.]
      ]
      #v(8pt)
      #panel(fill: white, inset: 13pt)[
        #label[SELECTED FORMULA]
      #v(2pt)
      #formula-box(height: 63pt, size: 36pt, color: teal)[$ abs(A) = 3 $]
      #v(7pt)
        #annotation[The type of A has not been supplied.]
      ]
    ],
    align(center, text(size: 35pt, weight: "bold", fill: red)[→]),
    [
      #panel(fill: rose, inset: 15pt)[
        #chip(fill: red, color: white)[ACTUAL WRONG READING]
        #v(8pt)
        #text(size: 29pt, weight: "bold", fill: red)[#p.transcript]
      ]
      #v(8pt)
      #panel(fill: soft, inset: 15pt)[
        #label(color: teal)[DESIRED BEHAVIOR]
        #v(4pt)
        #text(size: 22pt, weight: "bold")[A remains unresolved.]
      ]
    ])
  #v(9pt)
  #grid(columns: (80pt, 1fr), gutter: 12pt, align: horizon,
    number("4/5", color: red, size: 34pt),
    text(size: 18pt)[New targeted audit probes introduced unsupported interpretations. A fifth conservatively missed a local rebinding.])
  #v(5pt)
  #annotation[Exploratory English audit · prior scope · five deliberately selected failure probes.]
]

// The exact extraction result provides a visible structural counterexample.
#slide(4)[
  #let s = r.video.at(4)
  #grid(columns: (1fr, 42pt, 1fr), gutter: 12pt, align: horizon,
    panel(inset: 16pt)[
      #label(color: teal)[AUTHORED PDF / MATH SOURCE]
      #v(8pt)
      #align(center, text(size: 32pt)[$ f(x,y,z) = frac(1 + frac(x,y), z) $])
      #v(10pt)
      #text(size: 16pt)[An inner fraction sits in the outer numerator.]
    ],
    align(center, text(size: 32pt, fill: red, weight: "bold")[→]),
    panel(fill: rose, inset: 16pt)[
      #label(color: red)[ACTUAL PLAIN-TEXT EXTRACTION]
      #v(12pt)
      #text(size: 25pt, font: "STIX Two Math")[#("𝑓" + s.source_excerpt)]
      #v(10pt)
      #text(size: 16pt, fill: red)[Explicit fraction separators disappear.]
    ])
  #v(12pt)
  #grid(columns: (1fr, 1fr, 1fr), gutter: 8pt,
    ..("Plain","Layout","Raw").map(mode => panel(fill: cream, inset: 11pt)[
      #label[#upper(mode)]
      #linebreak()
      #text(size: 17pt, weight: "bold", fill: red)[Grouping lost]
    ]))
  #v(8pt)
  #text(size: 20pt, weight: "bold", fill: teal)[Keep a structured source or flag the loss before speaking.]
  #linebreak()
  #annotation[One local authored PDF fixture · Poppler 26.02.0 · 3 extraction modes.]
]

// Distinct verified components, and the boundary of their evidence.
#slide(5)[
  #grid(columns: (1fr, 1fr, 1fr), gutter: 12pt,
    panel(inset: 15pt, height: 251pt)[
      #label(color: teal)[MATH ENGINES]
      #v(7pt)
      #number(str(m.intent.mathcat_outputs + m.intent.sre_outputs), size: 52pt)
      #linebreak()
      #text(size: 22pt, weight: "bold")[Intent / preference outputs]
      #v(13pt)
      #chip[Supplied intent]
      #align(center, text(size: 23pt, fill: teal)[↓])
      #chip[Rendered math speech]
      #v(10pt)
      #annotation[MathCAT and SRE. Automatic meaning inference still needs testing.]
    ],
    panel(inset: 15pt, height: 251pt)[
      #label(color: teal)[FORMAL PROOFS]
      #v(7pt)
      #number(str(m.proof.observed_states), size: 52pt)
      #linebreak()
      #text(size: 22pt, weight: "bold")[Actual Lean proof states]
      #v(13pt)
      #grid(columns: (1fr,) * 6, gutter: 4pt, ..range(12).map(i => rect(height: 13pt, fill: teal, stroke: none, radius: 2pt)))
      #v(6pt)
      #text(size: 18pt, weight: "bold")[12/12 scope checks]
      #v(10pt)
      #annotation[One source proof. A second unseen proof is needed.]
    ],
    panel(inset: 15pt, height: 251pt)[
      #label(color: teal)[LOCAL AUDIO]
      #v(7pt)
      #number(str(m.listening.clearspeak_clips + m.listening.voice_clips), size: 52pt)
      #linebreak()
      #text(size: 22pt, weight: "bold")[Verified listening clips]
      #v(13pt)
      #chip[12 style clips]
      #v(6pt)
      #chip[8 voice clips]
      #v(10pt)
      #annotation[Playable materials. Human participant count: 0.]
    ])
  #v(10pt)
  #text(size: 19pt, weight: "bold", fill: teal)[Reuse the components as separate, testable stages.]
  #linebreak()
  #annotation[Actual local executions. The full-model and complete listening experiments remain pending.]
]

// Existing audio recordings accompany this slide in the narrated video.
#slide(6)[
  #let s = r.video.at(6)
  #panel(fill: ink, inset: 12pt)[
    #grid(columns: (1fr, auto), gutter: 8pt, align: horizon,
      text(size: 33pt, fill: white)[$ V = ker(T) plus.o op("im")(T) $],
      text(size: 17pt, fill: mint, weight: "bold")[Given: T is a projection])
  ]
  #v(10pt)
  #grid(columns: (1fr, 1fr), gutter: 12pt,
    ..s.audio_examples.map(e => panel(inset: 18pt)[
      #grid(columns: (1fr, auto), align: horizon,
        label(color: teal)[#upper(e.language) · #e.voice],
        chip[#str(calc.round(e.duration_seconds, digits: 2)) s])
      #v(9pt)
      #text(size: 24pt, weight: "medium")[“#e.transcript”]
      #v(14pt)
      #line(length: 100%, stroke: 1pt + border)
      #v(6pt)
      #annotation[Recorded reference audio · macOS say]
    ]))
  #v(12pt)
  #text(size: 18pt, weight: "bold", fill: teal)[A verified local speech path for English and German.]
  #linebreak()
  #annotation[Authored reference transcripts, corpus c01. Listener comprehension remains unmeasured.]
]

// Proposed interface as a deliberately labeled concept, distinct from the actual Zotero UI.
#slide(7)[
  #grid(columns: (1fr, 45pt, 1.08fr), gutter: 11pt, align: horizon,
    panel(fill: white, stroke: .7pt + border, inset: 13pt)[
      #grid(columns: (1fr, auto), align: horizon,
        label[DOCUMENT], chip(fill: blue, color: ink)[EARLIER TEXT])
      #v(7pt)
      #block(width: 100%, fill: blue, inset: 11pt, radius: 5pt)[
        #text(size: 18pt, weight: "bold")[A is a finite set.]
        #linebreak()
        #text(size: 15pt)[Bars denote cardinality in this section.]
      ]
      #v(13pt)
      #label[SELECTION]
      #v(5pt)
      #block(width: 100%, fill: soft, stroke: 1.6pt + teal, inset: 8pt, radius: 5pt, breakable: false)[
        #formula-box(height: 58pt, size: 35pt)[$ abs(A) = 3 $]
      ]
    ],
    align(center)[
      #text(size: 14pt, weight: "bold", fill: teal)[resolve]
      #linebreak()
      #text(size: 31pt, weight: "bold", fill: teal)[→]
    ],
    panel(fill: ink, inset: 14pt)[
      #grid(columns: (1fr, auto), gutter: 6pt, align: horizon,
        label(color: mint)[TRANSCRIPT], chip[RESOLVED])
      #v(8pt)
      #panel(fill: white, inset: 11pt)[
        #text(size: 25pt, weight: "bold")[The cardinality of A is 3.]
      ]
      #v(8pt)
      #text(size: 14pt, fill: mint, weight: "bold")[Evidence: finite-set definition]
      #v(8pt)
      #grid(columns: (1fr, 1fr), gutter: 6pt,
        panel(fill: rgb("#31505b"), inset: 8pt)[#align(center, text(size: 15pt, weight: "bold", fill: white)[Edit])],
        panel(fill: mint, inset: 8pt)[#align(center, text(size: 15pt, weight: "bold", fill: ink)[Play locally])])
      #v(4pt)
      #text(size: 13pt, fill: rgb("#d0e1dd"))[Fallback: literal speech + uncertainty]
    ])
  #v(12pt)
  #text(size: 18pt, weight: "bold", fill: teal)[Selection → scoped evidence → editable transcript → local playback]
  #linebreak()
  #annotation[Concept sketch for an isolated Zotero integration spike. Actual reader selection and playback are still to be verified.]
]

// Explicit decision: two workstreams, one bounded milestone.
#slide(8, dark: true)[
  #v(4pt)
  #grid(columns: (1fr, 1fr), gutter: 15pt,
    panel(fill: soft, inset: 17pt, height: 194pt)[
      #label(color: teal)[01 · GROUND THE MEANING]
      #v(9pt)
      #text(size: 32pt, weight: "bold", fill: ink)[12–24 unseen case groups]
      #v(9pt)
      #text(size: 20pt, fill: ink)[Bilingual claim checks]
      #linebreak()
      #text(size: 20pt, fill: ink)[Correct evidence or explicit uncertainty]
    ],
    panel(fill: blue, inset: 17pt, height: 194pt)[
      #label(color: ink)[02 · MAKE THE READER WORK]
      #v(9pt)
      #text(size: 32pt, weight: "bold", fill: ink)[One selection-to-audio path]
      #v(9pt)
      #text(size: 20pt, fill: ink)[Earlier-only context · editable text]
      #linebreak()
      #text(size: 20pt, fill: ink)[Local play, pause and stop]
    ])
  #v(12pt)
  #grid(columns: (1fr, 1fr), gutter: 12pt,
    panel(fill: rgb("#1d4148"), inset: 13pt)[
      #number("0/16", color: mint, size: 31pt)
      #linebreak()
      #text(size: 16pt, fill: white)[Accepted local-model transcripts]
    ],
    panel(fill: rgb("#1d4148"), inset: 13pt)[
      #number("0", color: mint, size: 31pt)
      #linebreak()
      #text(size: 16pt, fill: white)[Human listening participants]
    ])
  #v(10pt)
  #text(size: 18pt, weight: "bold", fill: mint)[Then test comprehension and first-audible latency.]
]
