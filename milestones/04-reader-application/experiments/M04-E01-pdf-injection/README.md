# M04-E01 — Formula replacement and selectable transcripts in PDF

🤖 AI author: Codex (OpenAI). Research direction: Dani Bengl, 30 December 2026.

**Status:** executed local PDF-object, rendering, extraction and PDFKit hit-testing experiment. Actual screen reader speech, Braille output, keyboard navigation and Zotero playback remain untested. This is a downstream transport experiment; mathematical fidelity is evaluated in M02–M03.

**Try it:** [Open the contextual formula notes](click-to-reveal-contextual.pdf) or the [literal reading baseline](click-to-reveal.pdf) in a PDF viewer that supports markup comments. Select a highlighted formula, or double-click its highlight where the viewer requires that gesture, to inspect the attached transcript. The closed-page rendering retains the original formulas; the actual viewer popup gesture has not been tested here. Document-native editing and synchronization should operate on a separate derived copy rather than the original attachment.

## 1. Question

Can a generated formula transcript be attached to an existing PDF without changing its visible mathematical notation, and can a reader choose between ordinary reading, a spoken formula, and detailed mathematical navigation?

A narrated equation is useful for uninterrupted reading, especially while following a displayed formula. Blind readers may additionally need structural navigation of a complex expression, Braille notation, selection, copying or revision. Low-vision readers may need magnification, highlighting or synchronization with the source. The annotation and semantic math representation should therefore remain available as independently selectable layers.

## 2. How the PDF and the reader communicate

A PDF stores visible objects and their positioning separately from document structure. Tagged PDF connects those objects to a hierarchy of meaningful elements. A screen reader normally receives accessible content and relationships through the viewing application's platform accessibility interface; the viewer may use the tag tree, infer geometric reading order, interpret annotations or build a separate text layer. [W3C PDF3](https://www.w3.org/WAI/WCAG21/Techniques/pdf/PDF3), which describes logical reading order and keyboard order, requires testing the accessible reading order rather than inferring it solely from the rendered page.

| Mechanism | Meaning and expected use | Practical distinction |
| --- | --- | --- |
| `/Formula` structure element and marked-content IDs (MCIDs) | Identifies displayed and inline mathematics within the logical reading order. | The tag identifies the formula, even if raw extraction cannot reconstruct it. |
| `/Alt` on Formula | Alternative description, including spoken math for a consumer without a structural math renderer. | Correctly tagged semantic alternative; ordinary text extractors may still see mathematical glyphs. |
| `/ActualText` on a Span structure element or marked-content Span | Replacement for extractable actual text, including glyph sequences with misleading Unicode or layout. | A deliberately linear reading can be a useful replacement experiment. It changes text consumption and potentially copy, search and reading order. Explanations are better represented separately as alternative descriptions or notes. |
| MathML in PDF 2.0 | Structured math as namespace-specific structure elements or an associated MathML file on the Formula tag. | A capable PDF viewer and assistive technology can expose subexpression navigation, speech and Braille. Preserve original MathML when available. |
| `/Artifact` | Marks content that is not relevant to the logical document, such as decorative marks or printing furniture. | A meaningful formula is real content. Suppressing it as an artifact without a semantically equivalent replacement loses access to the expression. |
| Text render mode `3` (invisible text) | Adds searchable/selectable characters without painting glyphs. | Valid in careful OCR workflows. Appending generated prose over already-extractable glyphs can create duplicate, mixed or displaced text. |
| `/Highlight`, `/Contents`, `/Popup` and tag-tree `OBJR` | An interactive markup annotation at a formula's coordinates, with a note containing the transcript and a relationship to the marked content. | This supplementary note may be focusable or activated via click, keyboard or the viewer's comments interface. Overriding continuous reading requires a reader-specific adapter. |

The definitions of `/Alt`, `/ActualText`, artifact, marked content, logical order and annotation object reference are documented in the [PDF Association accessibility glossary](https://pdfa.org/glossary-of-accessibility-terminology-in-pdf). For PDF 1.7 the guide recommends a Span for ActualText when replacing the semantic role of an enclosing element would be undesirable. The [PDF Association Tagged PDF Best Practice Guide: Syntax, v1.0.1 (2023), §4.2.13, p. 44 and §§5.5.2–5.5.3, pp. 61–64](https://pdfa.org/wp-content/uploads/2023/07/Tagged-PDF-Best-Practice-Guide.pdf) distinguishes markup annotations, alternative descriptions and replacement text. It also explains why reading order, copy behavior and the enclosing tag's semantics need separate verification. The [W3C PDF techniques](https://www.w3.org/WAI/WCAG22/Techniques/#pdf) describe reading-order, alternative-description and artifact checks. These are technical guidance, not evidence that a particular viewer honors every property.

### Accessible mathematics and prior work

- Ahmetovic et al. (2018) — `ahmetovic2018axessibility`. [Axessibility: a LaTeX Package for Mathematical Formulae Accessibility in PDF Documents](https://doi.org/10.1145/3234695.3241029), [author-hosted full text](https://air.unimi.it/bitstream/2434/698077/2/ahmetovic2018axessibility.pdf), ASSETS 2018, pp. 352–354. The package inserts the original LaTeX expressions in ActualText and supplies screen-reader dictionaries for JAWS and NVDA. Four blind participants with different LaTeX familiarity used the system and gave positive feedback. The authors describe limitations with user macros, tagging and characters such as underscores. This is direct precedent for embedding alternate math representations; the study did not evaluate contextual, task-conditioned natural-language descriptions.
- Mittelbach, Fischer, Carlisle and Wright (2025) — `mittelbach2025mathmlpdf`. [MathML and other XML Technologies for Accessible PDF from LaTeX](https://doi.org/10.1145/3704268.3748669), [full text](https://www.latex-project.org/publications/2025-FMi-DPC-UFi-JAW-DocEng2025-MathML-and-other-XML.pdf), DocEng 2025, §§1–3. They distinguish associated MathML files from in-tree MathML structure elements, and show why aligning source layout, content streams and semantic subexpressions is challenging. Structured tagging can support finer alignment than attaching one MathML document to a whole formula. It is an authoring and representation paper, not a comparative reader-comprehension trial.
- [PDF Association, Best Practice Guide: Math in PDF (2026)](https://pdfa.org/resource/best-practice-guide-math-in-pdf/), [guide pp. 4–5](https://pdfa.org/download-area/publications/BPG-Math-in-PDF.pdf#page=5) — `pdfa2026mathpdf`. The PDF 2.0 / PDF/UA-2 mechanisms preserve structured MathML; an additional alternative description can support processors with no MathML consumption. The guide recommends prioritizing navigable MathML by default where supported. We should retain structural representation even when offering a task-adapted spoken transcript.
- [PDF Association, Accessible math in PDF – finally! (4 March 2026)](https://pdfa.org/accessible-math-in-pdf-finally/) — `pdfa2026accessiblemath`. Reports support for the two MathML mechanisms in Foxit and Firefox, in-tree MathML support in Adobe Reader, NVDA 2025 with a math add-in such as MathCAT, and JAWS support with Firefox. These reports concern particular configurations, and subsequent versions may change. [University of Washington guidance](https://www.washington.edu/accesstech/math/) highlights limited cross-platform coverage, including no known Mac solution for MathML within PDF at its consultation date. Keep a structured HTML/MathML companion and test the exact viewer plus assistive technology.

The research contribution here is contextual choice and fidelity of a natural-language alternative. These publishing and assistive-technology systems already offer richer structural navigation and are important baselines.

## 3. Executed local proof of concept

**Input.** The unchanged [M02-E06 source PDF](../../../02-math-to-text/experiments/M02-E06-reader-aware-pipeline/source.pdf) (Typst 0.15.0, PDF 1.7, one page, tagged) already contains two display Formula structure elements. Each formula has a consecutive sequence of MCIDs identifying its visible glyphs and printed number. The five derived files explicitly preserve the source PDF 1.7 version header (the PDF writer otherwise defaults to 1.3). Formula locations are taken from E06's verified packet. The two spoken replacements are taken exactly from the preserved [E11 whole-document transcription](../../../02-math-to-text/experiments/M02-E11-whole-document-baseline/average.txt), retaining the bindings mu equals four and delta equals two.

**Conditions.** Five alternative PDFs are generated from the same immutable source. Existing document layout, links, source formulas and author credit are kept. The annotation is a separate optional interaction. The shadow variant is a deliberately faulty negative control.

**Actual results.** Poppler 26.02.0 and pypdf 7.4.1 were used on macOS 26.6.2 (arm64). All five variants have underlying raster images identical to the source at 100 DPI with annotations suppressed. pypdf verifies the original two Formula tags, the expected exact alternative or replacement strings, and the new annotation-object relationships.

| Variant | Added PDF objects | `pdftotext -raw` | Additional observed behavior |
| --- | --- | --- | --- |
| [Formula alternative](formula-alt.pdf) | `/Alt` on each original Formula | Original symbolic glyphs, neither transcript | `pdfinfo -struct-text` displays both exact spoken alternatives on the two Formula entries. Tag exposure rather than plain text replacement. |
| [Marked-content ActualText](span-actualtext.pdf) | Outer Span with ActualText wraps each original contiguous formula MCID range and printed equation number | Each exact replacement occurs once, in source position; original glyph sequences and numeric labels in those formula ranges are absent | Default `pdftotext` moves both replacements above the title and reverses their order. `-layout` likewise places replacements outside the original text measure, demonstrating that geometric extraction of long replacement text can fail. `-struct-text` still lists the underlying glyphs. |
| [Tag-level Span ActualText](tag-span-actualtext.pdf) | Span structure child of each Formula owns existing glyph MCIDs and carries ActualText; page ParentTree remapped | Original symbolic glyphs, neither transcript | `-struct-text` lists both nested Span tags and the original symbols, rather than announcing the replacement values. pypdf verifies both exact ActualText properties and the ParentTree mappings. |
| [Click-to-reveal](click-to-reveal.pdf) | Two low-opacity gray highlight annotations over formula boxes, each with `/Contents`, `/Popup`, `/Annot` parent around the Formula and the annotation OBJR; page `/Tabs /S` | Original symbolic glyphs, neither transcript | `-struct-text` lists both Formula and Annot elements with object references. Swift PDFKit reports that the centre of each formula box hits the Highlight and returns the exact E11 spoken note. Rendered page inspected at 120 DPI, with visible gray highlights that leave formula glyphs legible. UI popup and AT focus traversal remain unrun. |
| [Shadow text, negative control](shadow-negative.pdf) | Invisible text (`Tr 3`) appended near each formula without replacing existing glyphs or tags | Original symbols plus two duplicated replacement strings appended after the footer | Default geometric extraction interleaves old formula glyphs with the new prose at the same coordinates. The page still appears unchanged. This is concrete evidence against relying on unstructured shadow overlays for already-extractable mathematics. |

**Second PDF consumer.** Standalone Mozilla PDF.js 5.6.205 was also executed under Node 25.9.0 on every variant. Its `page.getTextContent()` returns the original mathematical glyphs for both ActualText variants, unlike Poppler raw extraction for marked-content ActualText. The library's `getStructTree()` exposes the Formula Alt values and the child Span ActualText values as node `alt` descriptions. Its annotation API returns both Highlights and both Popups with the exact note body and author. The shadow variant's plain text includes the original content and both duplicate replacements appended at the end. This demonstrates consumer-specific behavior of text extraction versus logical structure. A PDF.js API result is separate from the actual accessibility-tree presentation in Firefox or Zotero's modified reader. [probe-pdfjs.mjs](probe-pdfjs.mjs) records the executable assertions.

The project typography check passes for the Formula Alt, tag-level Span ActualText, and click-to-reveal PDFs. It flags the marked-content ActualText variant because Poppler reports the replacement for equation two at xMin=0 and xMax=1 points, outside the source text measure; it also flags the negative control's deliberately unembedded invisible Helvetica font. Direct rendered-page comparison still passes for each of these experimental variants. These failures are useful evidence about extracted text geometry and hidden content.

In particular, a layout-aware extractor and a tag-aware consumer can respond differently to the same replacement even when rendering is pixel-identical. The successful raw-mode substitution is useful for a controlled clean-reading pipeline, but it is not evidence that a screen reader, PDF text-to-speech system or search index reads it in that order. No triggered PDF JavaScript, external links or network transfer has been added.

### Contextual reading variant

The original E11 notes are predominantly symbolic verbalizations, maintaining symbol bindings and operations. The [contextual popup derivative](click-to-reveal-contextual.pdf) provides independently understandable readings grounded in the same lesson. The authored notes identify the average as books per friend and the difference as Cleo's excess over the average, while retaining the variables, operands, operation and result. These are manually authored comparison readings by Codex (OpenAI); no new model experiment was performed. The same annotation transport and highlight geometry are used. At 120 DPI the closed-page raster is byte-identical to the original highlighted PDF, and both notes have been verified in the PDF object dictionaries. The contextual text is intended for an optional standalone note, where some repetition of the surrounding paragraph may aid interpretation.

Build this derivative alone using the generation command below with `--contextual`.

### Reproduce

Run from the repository root, with Python 3.10+ and the pinned pypdf package for generation, Python 3.9+ and Poppler for the automated check. Swift is optional for the local PDFKit probe on macOS.

```sh
uv run --with pypdf==7.4.1 python milestones/04-reader-application/experiments/M04-E01-pdf-injection/run.py
python3 milestones/04-reader-application/experiments/M04-E01-pdf-injection/run.py --check
uv run --with pypdf==7.4.1 python milestones/04-reader-application/experiments/M04-E01-pdf-injection/run.py --check-objects
p=milestones/04-reader-application/experiments/M04-E01-pdf-injection
swift -module-cache-path /tmp/m04-e01-swift-cache "$p/probe.swift" "$p/click-to-reveal.pdf"
```

The actual run used locally cached pypdf 7.4.1 with Python 3.14.10 and built all five PDFs with no package download. The source hash is checked against both E06 and E11 evidence; replacement text is read directly from E11 to preserve the exact model response. [run.py](run.py) documents the complete object manipulations and extraction checks. [probe.swift](probe.swift) tests the PDFKit annotation hit targets. The generated files constitute the experimental evidence. Optional second-consumer check (Node with pdfjs-dist 5.6.205 available, or pass the absolute path to its legacy build):

```sh
node "$p/probe-pdfjs.mjs" /path/to/pdfjs-dist/legacy/build/pdf.mjs
```

## 4. Integration alternatives

**Reader-managed narration (preferred for a controllable continuous listening mode).** Keep an immutable PDF and an inspectable sidecar keyed by its source hash, page, verified object reference, exact rectangle and selected reader profile. Convert ordinary paragraphs and formula blocks to an ordered queue. At a verified equation block the reader skips symbol-by-symbol narration and queues the approved replacement body once. The visible reading surface and its highlights remain tied to the original formula. If the user enters mathematical navigation mode, expose canonical MathML or source notation and the original body. If a source locator is ambiguous, use the explicit uncertainty/fallback policy rather than dropping mathematics. This is a proposed application adapter around the validated M02 output contract.

**Portable accessible PDF derivative.** For tagged PDF, preserve the existing structure tree and MathML; add formula-level Alt as an additional descriptor. If the intended consumer requires actual text replacement, test a narrowly scoped Span against both reading order and extractors, record exactly which formula and source number it covers, and retain original form as a separate export. Do not overwrite MathML or assign derived explanations as literal ActualText. For untagged input, recovering object order, structure and MathML is a distinct PDF remediation task. Our tagged synthetic example cannot validate arbitrary scanned, untagged or multi-column inputs. PDF/UA conformance checking, keyboard and screen-reader testing are separate requirements.

**Interactive review derivative.** Add a local comment with the transcript to the precise formula region to make it inspectable on demand. A visible highlight makes the hit target discoverable for a visual reader, while an annotation tag and document-structure tab order can support a keyboard reader where implemented. The annotation body can carry the same text as the clean transcript; the annotation's author and subject metadata identify the AI contribution. This transport may duplicate formula content if a viewer automatically reads comments, so it needs testing and an annotation-reading preference.

For Zotero, preserve these boundaries. The [Zotero 10 announcement, Smarter Read Aloud](https://www.zotero.org/blog/zotero-10/) says its custom document analysis skips tables, figures and equations during ordinary playback. Adding alternate PDF text or an annotation alone therefore cannot be assumed to change the Read Aloud queue. [Zotero annotation documentation](https://www.zotero.org/support/kb/annotations_in_database) describes built-in annotations stored separately in the database, imported embedded annotations, and explicit portable export. The project's [existing TTS for Math reproduction](../../../../reproductions/tts-for-math/README.md) is a sensible existing adapter to inspect for inserting validated formula speech when the native analysis skips a formula. Test in an isolated development profile; no library or live playback was accessed in this experiment.

## 5. Proposed compatibility test

Test each exact file and a structured MathML HTML or PDF 2.0 oracle with representative configurations. Keep screen-reader versions, math add-in versions, viewer versions, magnification, speech-language and selected reader mode explicit.

| Profile or configuration | What to test |
| --- | --- |
| NVDA + MathCAT in Firefox/Foxit on Windows | Formula tag announcement and uninterrupted reading without duplicates or skipped claims; structural navigation in the MathML oracle. |
| JAWS in Firefox and Acrobat on Windows | Ordinary reading, accessible formula names or replacements, individual note focus and closure from keyboard. |
| VoiceOver + Preview on macOS | Tagged alternative and ActualText exposure; highlight activation, popup body and return to reading position. PDFKit hit-testing alone does not answer these questions. |
| Low-vision visual following | Text zoom, original equation visibility, cue synchronization, discoverability of the optional note, no overlap or lost place. |
| Zotero 10/11 isolated local profile | Whether Read Aloud still skips each formula in these variants; whether imported notes are discoverable; replacement queue integration and exactly-once replay. |
| Search and copying | Formula notation vs replacement text access, source references, visual/text order, no duplicated hidden content. |

Measure occurrence counts and order of required claims in captured spoken or Braille output, skipped/duplicated cues, independent subexpression reconstruction and navigation, and effort to inspect/close a transcript. Store screen-reader logs separately from PDF object verification. A real-reader test should preserve user-selected mathematical detail and ability to inspect the source.
