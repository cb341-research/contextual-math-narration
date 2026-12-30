// AI author: Codex (OpenAI). Inline, reader-conditioned formula review copy.
#import "style.typ": academic, title, data, math-body, transcript
#set document(title: "Formula context packets — inline review copy", author: "Codex (OpenAI)")
#show: academic

#let claims(items) = {
  for c in items {
    [#text(size: 9pt, weight: "bold")[#c.claim_id · #c.kind · #c.status] #c.text #text(size: 9pt, style: "italic")[#c.evidence.join(", ")]]
    if c != items.last() { linebreak() }
  }
}
#let field(label, body) = block(above: 0.3em, below: 0.3em)[
  #set par(justify: false)
  *#label.* #body
]
#let speech(profile, content) = block(
  width: 100%, breakable: false, fill: luma(96%), stroke: (left: 0.7pt + black),
  inset: (x: 7pt, y: 5pt), above: 0.45em, below: 0.45em,
)[
  #set par(justify: false)
  *#profile.label.* #content
]

#for (i, b) in data.blocks.enumerate() {
  if i > 0 { pagebreak() }
  title([Formula context packet #b.id], subtitle: [Inspectable packet · source page #b.locator.page, equation (#b.equation_number)])
  v(1mm)
  [*Source prose #b.prose_id.* #b.prose]
  block(above: 0.8em, below: 0.8em, stroke: (top: 0.6pt, bottom: 0.6pt), inset: (y: 5pt))[
    #field("Assumptions", claims(b.assumptions))
    #field("Other context", claims(b.other_context))
    #field("Writer intention (LLM hypothesis)", [#b.writer_intention.text #text(size: 9pt, style: "italic")[Model interpretation of #b.writer_intention.cue cue, #b.writer_intention.evidence.join(", ")]])
    #field("Editorial context", [
      #emph[Before:] “#b.editorial_context.preceding_sentence”
      #linebreak()
      #emph[After:] #if b.editorial_context.following_sentence == none { [End of passage.] } else { [“#b.editorial_context.following_sentence”] }
      #linebreak()
      #text(size: 9pt)[Use the adjacent prose for a natural transition and remove repeated definitions. Ground all mathematical claims in earlier evidence.]
    ])
    #field("Reader parameters", [
      #for p in data.profiles {
        text(size: 9pt)[*#p.id*: mode=#p.delivery_mode, page-cues=#if p.allow_page_cues { [true] } else { [false] }, detail=#p.detail.]
        if p != data.profiles.last() { linebreak() }
      }
      #linebreak()
      #text(size: 9pt)[Common: context=#data.profiles.first().context_mode, language=en, symbols spoken. Audio-only means no visible page. Beginners know counting and addition and want to understand the calculation. The familiar reader knows means and signed differences and wants the relationship.]
    ])
  ]
  block(width: 100%, stroke: 0.9pt + black, fill: luma(97%), inset: 7pt, sticky: true)[
    *Formula #b.id* #h(1fr) #text(size: 9pt)[Source equation (#b.equation_number)]
    #align(center, math-body(b))
  ]
  [*Transcript alternatives · insertions in source prose*]
  for profile in data.profiles {
    speech(profile, transcript(b, profile.id))
  }
}
