// AI author: Codex (OpenAI). Source and model outputs preserved in the result record.
#import "/docs/templates/academic-article.typ": academic-article, article-title
#show: academic-article.with(title: "Whole-document transcription baseline")
#let r = json("results.json")
#let labels = (average: "Average and difference", "linear-system": "Linear system")
#article-title([Whole-document transcription baseline],
  subtitle: [M02-E11 · Single-call document-to-text],
  credits: [Research direction: Dani Bengl · AI author: Codex (OpenAI) #linebreak() 30 December 2026])

Each original synthetic PDF is rendered in full at 180 DPI and passed to the
model in one call. A shared prompt requests readable continuous text, formula
verbalization and context-sensitive source cues. No alternate context packet
or output schema is supplied. Native PDF-file input remains untested.

= Measured calls

#table(
  columns: (1fr, 20mm, 22mm, 21mm), align: (left, right, right, right),
  stroke: none, inset: (x: 2pt, y: 4pt),
  table.hline(stroke: 0.5pt),
  [*Source*], [*Time (s)*], [*Input tok.*], [*Out. tok.*],
  table.hline(stroke: 0.35pt),
  ..r.results.map(c => (labels.at(c.id), str(c.latency_seconds), str(c.usage.input_tokens), str(c.usage.output_tokens))).flatten(),
  table.hline(stroke: 0.5pt),
)
One page per document; GPT-6.2-Sol, low effort. Times include CLI startup and service time. Page rendering is excluded. Concurrent calls, different cache hits, single observations.

= Actual full-document outputs

Verbatim model responses. Shading identifies equation replacements.

#let transcript(c) = {
  heading(level: 2, numbering: none, labels.at(c.id))
  block(width: 100%, below: 0.65em)[#text(size: 9pt)[#link(c.source)[Original PDF] · #link(c.id + ".txt")[Exact plain-text response]]]
  for paragraph in c.raw_text.trim().split("\n\n") {
    if paragraph.starts-with("Equation ") {
      block(width: 100%, breakable: false, stroke: (left: 0.5pt + black),
        fill: luma(96%), inset: (x: 6pt, y: 4pt))[
        #set par(justify: false)
        #paragraph
      ]
    } else {
      paragraph
      parbreak()
    }
  }
}
#for c in r.results { transcript(c) }

= Preliminary comparison

The beginner baseline preserves both Greek quantity names, the arithmetic
operations, the surrounding prose and the original subtitle. The
#link("../M02-E06-reader-aware-pipeline/clean.txt")[reader-aware E06 copy]
uses a more conceptual interpretation of the same calculations.

The linear-algebra baseline renders the field, matrix type, invertibility,
vector types and both equations. Its second equation is short because the
source already states the purpose and derivation. The
#link("../M02-E09-isolated-block/pipeline.pdf")[E09 isolated request]
produced a more self-contained solution sentence specifying product order
and uniqueness. The whole-document E11 call for the same source took
7.943 seconds. The E09 separate grounding and selected realization took
23.695 and 7.762 seconds, respectively. The timing conditions differ in
input, cache and task scope; the sum is only descriptive.

These two short, clean documents provide a strong baseline for the next
experiment. The comparison should hold the complete document and reader
profile fixed and test longer passages, ambiguous definitions, proof
dependencies and complex displays, with repeated timings and
independent claim-based evaluation.

#link("README.md")[Experiment record and reproduction] ·
#link("results.json")[Exact prompt, page provenance and actual output]
