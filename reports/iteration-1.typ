#set document(title: "Contextual mathematical narration — first iteration", author: ("Codex (OpenAI)",))
#set page(paper: "a4", margin: (x: 25mm, y: 23mm), footer: context align(center, [#counter(page).display("1") · AI author: Codex (OpenAI)]))
#set text(font: "New Computer Modern", size: 11pt, lang: "en")
#set par(justify: true, leading: .65em)
#set heading(numbering: "1.")
#let data = json("summary.json")
#align(center)[
  #text(size: 21pt, weight: "bold")[Contextual mathematical narration]
  #v(2pt)
  #text(size: 13pt)[First exploratory iteration]
  #v(8pt)
  Codex (OpenAI), AI author #footnote[The implementation, benchmark references, experiment notes and report were drafted by Codex from the project brief by Dani Bengl. The source proof work retains Dani Bengl's original authorship and existing AI disclosure. Human evaluation of the new transcripts is pending.]
  #v(3pt)
  27 December 2026
]
*Abstract.* An exploratory implementation compares context-free and context-sensitive mathematical narration on bilingual examples. The investigation separates extraction, explicit transcripts and speech synthesis and identifies a path for Zotero integration.

= Experimental separation

For a projection $T$, the identity $V = ker(T) ⊕ im(T)$ expresses decomposition of the vector space into the kernel and image as a direct sum. Choosing the term projection requires the preceding definition of $T$. A bare occurrence of vertical bars can denote cardinality, absolute value, or determinant. When context is insufficient the reading must retain notation or mark ambiguity. The literal baseline says “vertical bar capital A vertical bar equal sign 3”, preserving the visible notation independently of meaning.

#align(center)[#box(stroke: .5pt, inset: 7pt)[Extraction → Context window → Verbalizer → Transcript → Speech]]
🤖 Each stage is independently inspectable. Incremental context excludes later passages.

= Runnable comparison

There are #data.case_count bilingual cases and #data.run_count recorded common-benchmark attempts. Each case has candidate literal, structural, semantic and contextual readings, source locations and expected claims. Raw outputs and wall-clock timings are available in the benchmark.

#image("../benchmarks/word-count.svg", width: 100%)
#text(size: 9pt)[Word count measures transcript length. Coverage, targeted claim checks and independent human evaluation must be considered separately.]

= Observations and decision

- MathJax and Speech Rule Engine produce actual structural baselines. ClearSpeak can interpret the image operator as imaginary part. German readings also require independent validation.
- The local Qwen3 4B pilot returned eight truncated responses. A separate eight-request raw ChatML recovery produced no clean single-transcript responses. This exposes a configuration/interface issue. See the experiment notes for details.
- The narrow context-sensitive baseline uses syntax patterns and prior cues, enabling controlled comparisons of overloaded symbols. In the targeted lexical probes, each language achieved 10/13 with no context, 12/13 with neighboring context and 13/13 with prior plus neighboring context. These probes were designed for the corpus and cannot establish general semantic accuracy.
- The competing Zotero TTS for Math v0.2.13 lexical tier transcribed 5 of 11 English probes, deferred 6, and deferred all 11 German probes. The full plugin remains untested.
- Paired presentations of set distributivity provide a proof-level comparison grounded in the original definitions and inference rules. The AI claim review documents missing B and C membership in the German ClearSpeak c17 output.
- In the original born-digital Typst PDF fixture, all three Poppler text extraction modes preserve the direct-sum and quantifier glyphs, while losing explicit nested-fraction boundaries.
- Two local speech recordings of the English and German c01 reference last about 4.64 and 4.66 seconds. Whole-file synthesis elapsed time is recorded in the audio manifest. Initial audible playback latency remains unmeasured.

= Literature and design

MathML author intent distinguishes visual ambiguity from semantic annotation (Carlisle et al., 2024, PDF pp. 2–3, §1 and Fig. 1). MathAlign links mathematical identifiers with natural-language descriptions (Alexeeva et al., 2020, p. 2210, §6 Table 3). MathReader addresses extraction and speech for mathematical documents (Hyeon et al., 2025, arXiv v2 PDF pp. 3–4, §III C–E). Read-Aloud Math distinguishes simple and extended transcriptions (Volbach and Schlippe, 2026, arXiv v1 PDF pp. 3–4, §III Table I). See the literature map for specific pages and source versions.

Investigate and adapt the existing TTS for Math implementation before building an independent reader UI. Its pinned source includes notation glossaries, lexical and model stages, local Ollama and native-reader integration. Confirm whether extraction and hooks operate on the installed Zotero version. Test proof-step fidelity, prefix-only context, model identity and language controls. Assess German speech separately because stock Kokoro voice coverage is limited.

🤖 Independent claim checking, listener assessment and complete Zotero integration tests are pending. The experiment supports a transcript-first prototype.

= Reproduction

Run `make check`, `make benchmark`, `make demo` and `make report`. The interactive local demo exposes preceding context, source text, reference candidates and actual outputs. Audio samples and browser voices are identified by provider.
