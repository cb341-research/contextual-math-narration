# Literature and related systems

This reading guide connects contextual mathematical narration with formula accessibility, identifier disambiguation, spoken intelligibility, proof informalization and existing document readers.

## Where to start

- **Blind and low-vision mathematical access:** [Reader access and mathematical document reading](reader-access-math.md) distinguishes visual access, Braille, navigation and learner preferences, with linked evidence and current documented tool support.
- **Retrieval and smaller trained models:** [Context retrieval and learning mathematical grounding](context-retrieval-ml.md) maps symbol-definition datasets, scope resolution, premise extraction, lexical and semantic retrieval and training objectives.
- **PDF transport and on-demand transcripts:** [M04-E01](../milestones/04-reader-application/experiments/M04-E01-pdf-injection/README.md) compares formula Alt, ActualText, shadow text and clickable transcript notes using actual PDF-object and extractor checks.

- **Mathematical reading and pedagogy:** [Pedagogy of mathematical reading and explanation](pedagogy.md) maps concrete training materials, textbooks, proof-comprehension research, representation conversion and auditory/visual instruction to the task-oriented M02 research article. The 16 new references include source locators, limitations and local notes.
- **Algebraic structure sense:** [Maffia, Manolino and Miragliotta (2025)](https://doi.org/10.1007/s10649-025-10394-0) study a blind solver using LaTeX, speech and editing to recognize algebraic substructures. [M02-E08](../milestones/02-math-to-text/experiments/M02-E08-mathcat-structure/README.md) executes MathCAT on the four equations from Figure 1 and explores the distinction between reconstruction and requested hints.
- **Meaning and context:** Carlisle et al. describe author intent in MathML; see the [local MathCAT and SRE test](../reproductions/mathml-intent/README.md). MathAlign and intra-document disambiguation research address linking notation to earlier definitions.
- **Figure, graph and table annotation:** [Visual annotation literature](visual-annotation.md) maps semantic-content levels, contextual scientific captioning, controlled table descriptions, chart data representations, reader preferences and PDF embedding guidance to the proposed M02-E07 extension.
- **Formula narration and accessibility:** Read-Aloud Math compares simple and extended transcriptions. Roychowdhury et al. and ClearSpeak evaluation studies examine listener comprehension and speech clarity.
- **Document pipelines:** MathReader and Formula-Speech address formula-to-speech generation. Their distinction between extraction, verbalization and audio is important for this project.
- **Software integration:** Read [Tooling and Zotero](tooling.md) for Speech Rule Engine, Kokoro, native Read Aloud and the existing TTS for Math plugin. See [Reproductions](../reproductions/README.md) for the local experiments and planned replications.

Download the [BibTeX bibliography](../references.bib) containing 91 research, pedagogy, corpus-source, software, model, guidance and dataset records. The [Zotero collection](zotero-status.md) contains 31 previously verified records, 14 stored PDFs and 40 page-positioned AI-marked highlights; 60 additional references, including the reader-access, context-retrieval and PDF transport extensions, have local reading notes and pending Zotero item keys. Expand a verified literature item and open its research note for a high-level reading guide covering the central question, approach, findings, project relevance, limitations and local reproduction status. The [reading-note source](zotero-high-level-notes.json), [import manifest](zotero-manifest.json) and [PDF annotation records](zotero-pdf-annotations.json) preserve the summaries, actual Zotero keys and source geometry.

Use Zotero's tag selector to find references relevant to an experiment, a reproduction study or a research topic. For example, `experiment: E01 — contextual rules` groups work on preceding context, `reproduction: MathAlign` groups the identifier-linking study and its evaluator, and `topic: author intent` groups the relevant MathML research and tooling. The [tag mapping](zotero-tags.json) records all assignments.

The 40 PDF highlights each have a descriptive comment explaining why the passage matters, the research question it addresses, and a concrete experiment or check it informs. Open a stored PDF in Zotero to read the comments alongside the evidence. The [annotation plan](zotero-pdf-annotation-plan.json) records their questions, rationale and project relevance.

## Source map

Full texts were retrieved from publishers or arXiv and inspected at the specified locators. PDF page numbers are one-based. Quantitative results in the table are reported by the respective authors. Project measurements are listed separately in [Reproductions](../reproductions/README.md).

| Work (consulted version) | Citation key | Specific locator | Finding and relevance |
| --- | --- | --- | --- |
| Volbach & Schlippe (2026), [arXiv v1, 17 Oct](https://arxiv.org/pdf/2610.24917v1) | `volbach2026readaloud` | PDF pp. 3–4, §III/Table I, pp. 5–7 §IV/Tables II, III, VI (8 pages, no printed numbers) | 120 formulas in six domains with simple/extended transcription variants. Context includes Wikipedia prose on both sides. Across five tested LLMs, mean BLEU changes from 69.3 to 57.9 for simple and 29.0 to 40.4 for extended (§IV Table VI). §III D acknowledges BLEU cannot directly establish semantic correctness or reconstructibility. |
| Roychowdhury et al. (2025), [arXiv v1](https://arxiv.org/pdf/2506.11086v1), [Interspeech proceedings](https://www.isca-archive.org/interspeech_2025/roychowdhury25_interspeech.pdf) | `roychowdhury2025intelligibility` | PDF pp. 2, 4; printed 2281, 2283; §2.2.2, §3.1, Table 4 | Qwen2.5-7b and GPT-4 generate English pronunciation before TTS. Listeners transcribe and rate audio. Human recordings perform better across most categories. The table shows grouping and matrix-dimension errors introduced in the pronunciation stage. |
| Hyeon et al. (2025), [arXiv v2, 19 Jan](https://arxiv.org/pdf/2501.07088v2) | `hyeon2025mathreader` | PDF pp. 3–4, §III C–E, Algorithm 1, Tables III–IV, 5 PDF pages without printed numbers | MathReader uses Nougat OCR, formula-wise T5-small trained on MathBridge and VITS. Translation operates on isolated formula segments reinserted into text. Paper reports 23.62 s average generation for a PDF page on an H100 setup. |
| Carlisle et al. (2024), [arXiv v2, 23 Feb 2025](https://arxiv.org/pdf/2407.06720v2) | `carlisle2024intent` | Printed/PDF pp. 2–3 §1/Fig. 1, p. 5 §2.1/Fig. 2, pp. 9–10 | MathML intent/arg markup carries author-supplied meaning for ambiguous notation. Existing assistive engines already use semantic and subject-area heuristics; MathCAT builds an intent tree. Downstream speech benefit from symbol-definition extraction is unquantified in the article. |
| Alexeeva et al. (2020), [LREC proceedings](https://aclanthology.org/2020.lrec-1.269.pdf) | `alexeeva2020mathalign` | Printed 2204–2212, PDF 1–9; §6 Table 3 p. 2210 and §6.1 pp. 2210–2211 | MathAlign extracts formula identifiers and aligns them with descriptions in PDF text. Joint-task F1 ranges 0.19–0.27 by matching criterion, vs segmentation-only strict F1 0.62. Coordinate constructions, subscript differences and context-window limits cause failures. Correct author order begins Alexeeva, Sharp, Valenzuela-Escárcega. |
| Joice & Sathya (2025), [publisher](https://arhivzatehnickenauke.com/article/802/pdf) | `joice2025carmen` | Printed 918–927, PDF 1–10; pp. 921–922 Fig. 3 and mathematical description; pp. 923–926 results | CARMEN describes regex recognition, LaTeX2Text normalization and context-sensitive sentence rules. Evaluation uses summary ROUGE. Paper calls arithmetic average a harmonic mean on p. 922. Exact rules, model versions and dataset selection need clarification for independent replication. |
| Li et al. (2026), [IJCAI proceedings](https://ijcai.org/proceedings/2026/0812.pdf) | `li2026formulaspeech` | Printed 7301–7309, PDF 1–9; pp. 7303–7305 §3–5.1/Fig. 2; p. 7306 Tables 1–3 | Formula-Speech adapts a 9B speech model in two training stages for scientific formula speech in EN/ZH. Accuracy and fluency are separate ratings. English Math2k mean human accuracy 1.19/3; training used 64 A100 GPUs. |
| Frankel et al. (2016), [ETS RR-16-23](https://files.eric.ed.gov/fulltext/ED570857.pdf) | `frankel2016clearspeak` | Printed p. 1 = PDF 3; p. 8 (PDF 10) participants; pp. 18–19 (PDF 20–21) discussion and limitations | ClearSpeak, MathSpeak and SimpleSpeak compared for algebra with 16 learners with visual disabilities. First study outcomes favour ClearSpeak; authors note a MathSpeak implementation bug in three of seven expressions. |
| Asakura & Miyao (2024), [LREC-COLING PDF](https://aclanthology.org/2024.lrec-main.1522.pdf) | `asakura2024disambiguation` | Printed 17500–17512, PDF 1–13; §1 pp. 17500–17501 | Intra-document identifier disambiguation modeled as coreference. Position and local formula structure contributed more than surrounding language. Best model reports accuracy 85% and kappa 0.73 given candidate meanings and first occurrence positions (cascade baseline 83%). |

## Adjacent research

- Hattori (publisher spelling; PDF prints Hattrori), Matsuzaki & Fujiwara (2025) — `hattori2025informalization`, [Natural Language Translation of Formal Proofs through Informalization of Proof Steps and Recursive Summarization along Proof Structure](https://aclanthology.org/2025.inlg-main.23.pdf), INLG 376–389, PDF 1–14. §§4.2–4.3 pp. 379–380 use LeanDojo tactic state transitions, premises, AST, templates; §6 p. 384 reports 86% key-point retention. [Source](https://github.com/hattori-matsuzakilab/AutoInformalizationWithTemplate). 🤖 Proof narration can use the actual state trace as evidence while a claim checklist checks omissions.
- Meadows & Freitas (2023) — `meadows2023mathnlp`, [Introduction to Mathematical Language Processing](https://aclanthology.org/2023.tacl-1.66.pdf), TACL 1162–1184, PDF 1–23, Table 1 p. 1165/PDF 4 maps premise selection, identifier-definition extraction and informal theorem proving. 🤖 Useful research terms beyond speech accessibility.
- Stapleton et al. (2020) — `stapleton2020codesumm`, [A Human Study of Comprehension and Code Summarization](https://dijkstra.eecs.umich.edu/kleach/icpc2020-code-summarization.pdf), author-hosted 12-page PDF, pp. 1–2, 9–10. The 45-participant study of Java code comprehension/tasks shows summary overlap weakly tracks comprehension. 🤖 Evaluate code behavior such as duplicate removal and preserved order via task answers.

## Corpus sources

- Dani Bengl — `bengl2026proofs`, *Exploring notations for proofs*, December 2026, [public PDF](https://cb341.dev/math-writeups/exploring-notations-for-proofs.pdf), local Typst source under /Users/cb341/p/math-writeups. Read definitions D1–D7, rules R1–R14 and proof presentation list; author footnote discloses human and AI contributions. Retain object-language implication, metanotation equivalence and derivability distinctions.
- Menny Akka Ginosar — `ginosar2021lineare`, *Lineare Algebra I/II*, Begleitskript 2020/2021, dated 21 Aug 2021, [443-page ETH script](https://metaphor.ethz.ch/x/2025/hs/401-1151-00L/sc/Menny-Akka%20-%20Lineare_Algebra_I.pdf). Printed/PDF pages coincide (cover page 1). §2.3.4 pp. 82–83, Proposition 2.3.40/Definition 2.3.42 direct sums, Proposition 2.3.43 finite-dimensional complements; §3.2 pp. 95–96 Proposition 3.2.1 kernel/image and 3.2.3 injectivity/surjectivity; Satz 3.2.9 pp. 98–99 rank-nullity requires finite-dimensional domain; Definition 3.2.15 p. 101 rank.
- Velleman, *How to Prove It*: local proof source attributes strategy to HTPI. An authorized edition and page locators remain unverified. No book excerpts copied.

## Implications

🤖 Rule-based engines already include some semantic heuristics and structured context. Compare exact formula strings with varied definitions, local context, prior definitions, unknown context and scope changes. Read-Aloud Math uses preceding and following text; our incremental prefix-only conditions differ.

🤖 Small model MathReader does not establish faithful prior-definition resolution. Keep extraction, semantic preservation and synthesis independent. Human listening studies motivate comprehension questions and spoken intelligibility measures. The present review is scoped and has no claim of novelty or independent validation of authors' reported metrics.

## Maintain the bibliography

Use the stable citation keys above in reports and reproduction notes. The [tooling guide](tooling.md) lists the corresponding software/model keys and consulted versions. When adding a reference:

1. Record the primary source, consulted version or revision, DOI or URL, and specific supporting pages or sections.
2. Add its BibTeX record to [references.bib](../references.bib), retaining existing citation keys.
3. Add the same citation key to the [Zotero manifest](zotero-manifest.json). Use a null Zotero item key until the actual item is verified.
4. Add a structured reading summary to [zotero-high-level-notes.json](zotero-high-level-notes.json).
5. Assign relevant experiment, reproduction, topic and resource-kind tags in [zotero-tags.json](zotero-tags.json).
6. Reconcile the new record, note and tags using the [Zotero scripts](../scripts/README.md). Run `make check` to verify bibliography, reading notes, tags and manifest key consistency.

[Back to project overview](../README.md)

🤖 AI author: Codex (OpenAI), 27 December 2026.
