# Project instructions

- Keep HTML demos lightweight, with a favicon and visible credits.
- Write reader-oriented READMEs for each major section and reproduction. Include Mermaid diagrams, screenshots or figures where they communicate evidence or structure, and regenerate figures from source data where practical.
- Use [the milestone index](milestones/README.md) for the current research direction. Give new experiments milestone-specific IDs, retain the evidence and original scope of prior milestones, and link reusable code and datasets from the relevant milestone record.
- For every newly authored structured JSON artifact, include a companion JSON Schema (Draft 2020-12) and validate the actual instance. Specify required fields, enums, discriminated object types, identifier patterns, units and bounds as appropriate. Give free-text and symbolic fields precise semantics, and distinguish missing, unresolved and failed values explicitly.
- Maintain the project BibTeX bibliography and Zotero citation-key manifest together.
- Use Make and Typst for reproducible research documents and Make with LaTeX Beamer for presentations. Run `make check` before committing.
- Use restrained academic formatting for PDFs: serif body text, black text on white paper, conventional headings, equations, captions and tables, and grayscale figures with legible labels and line styles. Avoid decorative colour panels, badges and presentation-style layouts in research documents. Preserve the original appearance of supplied evidence where it matters.
- For single-column academic PDFs, use A4 with 40 mm side margins, 30 mm top and 35 mm bottom margins; New Computer Modern and its Math companion; black text in 14 pt headings, 11 pt body and 9 pt captions/code/footers; 0.65 em leading; explicit math mode for mathematical symbols in prose; numbered captions and continuously flowing examples. Organize research write-ups like an academic article with title, abstract, numbered sections, displayed equations, full paragraphs and cited references. When presenting a diagnostic catalogue, use a 32 mm / 4 mm / 94 mm reading grid with whitespace between unbroken rows and rules only at its boundaries. Consolidate attribution, provenance and evaluation status in the front matter. A required venue template takes precedence.
- Present mathematical transcription comparisons in source order. Place the formula or passage directly before its transcript, then any alternative readings and interpretation. Give verbatim spoken text a light grayscale highlight or thin left rule and a clear source/reading label, using readable serif text. Keep transcripts intact where practical.
- In academic documents, identify cited authors and years explicitly in prose where relevant. Make in-text citations and bibliography DOI, publisher or open-access links clickable in the generated PDF, while retaining restrained black-and-white typography.
- Use LaTeX Beamer for academic presentations with a restrained theme, conventional slide titles, readable equations and figures, concise content, and minimal navigation. Prefer black text on white backgrounds and grayscale graphics. Retain the editable `.tex` source and a reproducible local PDF build.
- Document source versions, exact prompts, parameters and actual results. Flag unavailable evidence and unrun methods.
- Keep extraction, verbalization and synthesis independently inspectable. Preserve hypotheses, quantifier scope and mathematical distinctions. Use preceding context only.
- The active research question concerns mathematical document-to-text and transcript fidelity. Text-to-speech and Zotero playback are downstream reader-application work in M04.
- Keep document processing local by default. Obtain explicit approval before sending document content to cloud services.
- Use Swiss High German for authored German prose.
- Credit Codex (OpenAI) visibly in each generated artifact. Mark AI-authored annotations with 🤖 and preserve all human authorship.
- Make frequent, logically grouped local commits with `Co-Authored-By: GPT-6.2-Sol high <codex@openai.com>`. No push without explicit authorization.

Drafted by Codex (OpenAI), AI assistant, from Dani Bengl's project brief.
