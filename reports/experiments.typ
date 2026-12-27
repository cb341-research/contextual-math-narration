#set document(title: "Experiment notes — contextual mathematical narration", author: ("Codex (OpenAI)",))
#set page(paper: "a4", margin: (x: 25mm, y: 24mm), footer: context align(center, [#counter(page).display("1") · AI author: Codex (OpenAI)]))
#set text(font: "New Computer Modern", size: 11pt, lang: "en")
#set par(justify: true, leading: .65em)
#set heading(numbering: "1.")
#align(center)[
  #text(size: 19pt, weight: "bold")[Experiment notes]
  #v(3pt)
  Contextual mathematical narration · 27 December 2026
  #v(2pt)
  Codex (OpenAI), AI author
]
These notes accompany the benchmark and recorded artifacts. The project brief and original proof material are by Dani Bengl. All new candidate transcriptions and experimental interpretation are AI-authored.

= Formula extraction and structural speech

The common input harness wraps MathJax 3.2.2 and Speech Rule Engine 4.1.6 (MathSpeak and ClearSpeak, default styles). The corpus contains 12 LaTeX cases and 10 other inputs. The harness produced 48 structural transcripts and marked 40 out-of-format attempts unsupported. Both MathML conversion and speech-generation time are recorded. In c01, the image operator is rendered as an imaginary part by English ClearSpeak. German structural results must be reviewed independently.

For comparison, a literal token reader and small contextual pattern provider process all 22 cases in both languages. The literal reader names glyphs explicitly, including letter case and the equality sign. For the four identical barred expressions it produces “vertical bar capital A vertical bar equal sign 3” in English and the corresponding German reading. The rule provider's 13 lexical probes per language yield 10, 12 and 13 passes with no, neighboring and prior-plus-neighboring context, respectively. The cases were available during rule development. No held-out generalization estimate is possible.

🤖 A plausible improvement is to map resolved mathematical meanings to existing ClearSpeak preferences. Its absolute-value style includes cardinality and determinant variants. The configured baseline uses default rules.

= PDF text extraction

An authored Typst fixture contains direct sum, quantifier and nested fraction expressions. Poppler 26.02.0 extraction via plain, layout and raw modes retained the first two glyph sets. All three flattened the nested fraction without explicit grouping separators. Typst emits mathematical alphabetic Unicode for italic names.

#let extraction = json("../reproductions/pdf-extraction/extraction-results.json")
#table(columns: (1fr, 1fr, 1fr, 1fr), table.header([Mode], [Elapsed (ms)], [Direct sum], [Fraction separator]),
  ..extraction.outputs.map(o => (o.mode, str(calc.round(o.elapsed_ms, digits: 2)), if o.direct_sum_glyph_present [Yes] else [No], if o.explicit_fraction_separator_present [Yes] else [No])).flatten())
🤖 Layout loss is distinct from a verbalizer error. The experiment covers a single born-digital page and excludes OCR and multi-column reading order.

= Local model integration

Ollama 0.40.14 serves installed Qwen3 4B Q4_K_M via local loopback. The initial recovered eight-request test uses identical vertical-bar expressions, English/German, no context or prior-plus-neighboring context, fixed seed 42, temperature zero and 120 output tokens. All eight public responses reached the length cap. Median end-to-end request time was 3.69 seconds. First response text arrived at a median 195 milliseconds. The installed template opens a thinking block even when the user-level prompt and API request discourage it.

A separate raw ChatML recovery trial closes an empty thinking block, prefills a transcript label and uses the same eight input conditions. Five requests reach the output cap. Three terminate normally but include duplicated speech or formatting commentary. None meets the single-transcript interface. Median request time is 3.87 s and median first response text is 207 ms. The recovery outputs and exact prompts are preserved separately.

🤖 A response that ends at the token cap or contains planning prose is marked failed. The test exposes a template/configuration issue. It does not establish the model's mathematical capability after the configuration is corrected.

= Existing plugin lexical tier

TTS for Math v0.2.13 (Pavel Ievlev, MIT) is an overlapping implementation. The local smoke test invokes its pinned pure lexical stage on eleven inputs in each language. Five English cases transcribe, six defer to vision and all German cases defer. Both interpretations of the prime symbol yield the same English text. The plugin's full reader, vision, speech and cloud pathways remain untested.

= Local synthesis

#let samples = json("../demos/audio/manifest.json").samples
#table(columns: (1fr, 1fr, 1fr, 1fr), table.header([Language], [Voice], [Generation (ms)], [Duration (s)]),
  ..samples.map(s => (s.language, s.voice, str(calc.round(s.generation_ms, digits: 1)), str(calc.round(s.duration_seconds, digits: 2)))).flatten())
macOS `say` at 175 words/min, Daniel (en-GB), Anna (de-DE). The source transcript is the contextual reference for the projection case, with Swiss High German orthography for German text. Native audio files are verified using ffprobe. Browser playback uses voices reporting local service. Intelligibility ratings and first-audible latency are unmeasured.

= Reproduction and open questions

Read the corresponding experiment README for exact commands, pins, raw outputs and limitations. The next study should independently review all hypotheses and claims, include held-out examples with scope changes, compare successful local models under matched conditions, and measure reconstructibility after listening. Test Zotero adaptation on an isolated development profile, reusing existing reader functionality where appropriate.
