# Codex project brief: Contextual mathematical narration

BE EXPLICIT ABOUT AI DISCLOSURE

## Objective

Build a small exploratory **implementation project**, eventually a Zotero plugin that turns mathematical and technical documents into intelligible spoken discourse. The novelty to explore is not TTS (text to speech), PDF reading, or the literal reading of mathematical symbols. It is **contextual semantic verbalization**: understand what an author is communicating, resolve notation using previous definitions and discourse, and express the same mathematical content in natural spoken English or German.

Treat this as a throwaway prototype and technical exploration first, not a claim of research novelty or a commitment to a publishable paper. Produce tangible, reproducible artifacts; an exploratory writeup is a possible outcome.

## Local environment and workflow

- Create a new project directory under `/Users/cb341/research/contextual-math-narration` (check for conflicts first). Work locally on my Mac in Codex, not in a remote scratch container.
- Inspect `/Users/cb341/p/math-writeups` for my established conventions, tooling, report style, and existing proof examples. Do not alter that repository.
- Read applicable AGENTS.md and existing Git conventions. Initialize a local Git repository, make logically grouped commits, and include the Codex coauthor trailer using the established convention. Do not push or publish unless instructed.
- Use subagents as useful; save their actual task briefs/prompts and externally reportable findings in project metadata. Record dates, model identifiers where available, inputs, parameters, commands, versions and limitations. Do not invent internal reasoning or retrospective prompts.
- Mark AI-authored document annotations explicitly with 🤖. Provide useful annotations explaining evidence, assumptions, decisions, and open questions (not private chain of thought).
- Use simple HTML for demos and glossaries; use Typst and Makefiles for technical reports and reproducibility. Prefer lightweight tooling and minimal dependencies.

## Core distinction

Consider:

```tex
V = \\ker(T) \\oplus \\operatorname{im}(T)
```

A token-level narration is "V equals kernel of T direct sum image of T." A semantic narration might be "The vector space decomposes as the direct sum of the operator's kernel and image." If T is already established as a projection, use that terminology when appropriate, without adding an unstated assumption.

Similarly, `const unique = [...new Set(values)]` should convey what the code does: "Remove duplicate values while preserving their first-occurrence order." Exact syntax is useful only when the argument depends on it.

The output must preserve assumptions, quantifier scopes, theorem conditions, logical dependencies and distinctions such as direct vs. ordinary sums. Semantic abstraction must not silently become lossy summarization. If ambiguous, make ambiguity explicit, retain the relevant notation, or request context. Do not conflate syntax with semantics.

## Questions to investigate first

1. What existing formula verbalization systems actually do: literal, structural, semantic, contextual, extended, or discourse-adaptive narration?
2. How does surrounding text affect symbol resolution? Compare `|A|` as cardinality, absolute value or determinant; compare local and earlier definitions.
3. When does abstracting a formula improve intelligibility without losing proof information? When is a literal or structurally explicit reading necessary?
4. Can equivalent mathematical arguments represented in different notations yield faithful, comparable spoken discourse?
5. Can a small local language model handle the process, or is a stronger LLM required? Compare against deterministic approaches first.
6. Can the approach work in both English and German (Swiss High German for authored prose) without semantic degradation?
7. What is the cost of accepting a PDF versus LaTeX/MathML/HTML input? Distinguish extraction/OCR errors from verbalization errors and speech errors.
8. How much context is enough? Compare no context, neighboring prose, prior definitions, and document-level context; avoid relying on later results when generating narration incrementally.
9. What existing Zotero functionality can be reused? Avoid rebuilding a perfectly adequate player/runtime.

## Literature to investigate (starting points, not exhaustive)

For each relevant paper, retrieve and read the actual paper where accessible; cite specific pages, sections, figures or tables, not just a URL. Record paper version and printed versus PDF page numbering. If an item is inaccessible, mark it as such.

- Volbach & Schlippe (2026), *How Well Can LLMs Verbalize Mathematical Formulas? A Multi-Domain Evaluation*, arXiv:2610.24917. Read-Aloud Math corpus, simple/extended transcriptions, context experiments. https://arxiv.org/abs/2610.24917
- Roychowdhury et al. (2025), *Intelligibility of Text-to-Speech Systems for Mathematical Expressions*, Interspeech, arXiv:2506.11086. https://arxiv.org/abs/2506.11086
- Hyeon et al. (2025), *MathReader: Text-to-Speech for Mathematical Documents*, ICASSP. DOI: 10.1109/ICASSP49660.2025.10890531. https://arxiv.org/abs/2501.07088 ; https://github.com/AIDASLab/MathReader ; https://hyeonsieun.github.io/MathReader_demo/
- Carlisle et al. (2024), *Author Intent: Eliminating Ambiguity in MathML*, arXiv:2407.06720. https://arxiv.org/abs/2407.06720
- Pyarelal, Morrison & Alexeeva (2020), *MathAlign: Linking Formula Identifiers to their Contextual Natural Language Descriptions*, LREC, pp. 2204–2212. https://consensus.app/papers/pyarelal-morrison-mathalign-linking-formula-identifiers-to-their/w:8e8ed2e0-b0d2-422b-aded-27ac2f827514/
- Joice & Sathya (2025), *Context-Aware Rule-Based Math Expression Normaliser and Verbalizer Using Latex2Text for Enhanced Document Preprocessing*, Archives for Technical Sciences, vol. 34, pp. 918–927. https://consensus.app/papers/joice-sathya-contextaware-rulebased-math-expression-normaliser/w:e61a077f-9916-4e17-a78f-1cc88b175b95/
- Li et al. (2026), *Improving Scientific Formula Verbalization in Large Speech Language Models for Accessible Learning*, IJCAI, pp. 7301–7309; FormulaSpeech. https://github.com/ai4ed/FormulaSpeech
- Look into the ClearSpeak evaluation studies, MathSpeak, rule-based verbalization, code summarization, mathematical discourse and accessibility.

Relevant tooling and baselines:

- Speech Rule Engine: https://speechruleengine.org/
- MathJax live MathSpeak/ClearSpeak converter: https://mathjax.github.io/MathJax-demos-web/speech-generator/convert-with-speech.html
- Kokoro: https://github.com/hexgrad/kokoro/tree/main/kokoro.js ; https://huggingface.co/spaces/webml-community/kokoro-web
- Existing local Kokoro Zotero reader: https://github.com/dcy456/kokoro-reader
- Zotero TTS enhancement: https://github.com/xujialiu/Zotero-TTS
- Zotero plugin documentation: https://www.zotero.org/support/dev/client_coding/plugin_development
- Verify current Zotero built-in Read Aloud capabilities and whether an existing provider or plugin can be adapted.
- Consensus searches were performed in the earlier conversation, but citations, availability, claims and release compatibility must be verified independently before reproducing any results.

## Corpus and inspiration

Use original benchmark examples plus permissible short examples from the following sources. Do not redistribute copyrighted full books or scripts; identify exact editions and page/section provenance, use original derived examples where more appropriate, and separate source material from authored cases.

- My own proof writeup: https://cb341.dev/math-writeups/exploring-notations-for-proofs.pdf — *Exploring notations for proofs* (December 2026). See its explicit definitions/rules and ten presentations of set distributivity (prose, Venn, equivalence chain, sequent, Gentzen, Fitch, tactics, Lean). Compare spoken representations of these equivalent arguments. Also inspect local source repository.
- ETH Linear Algebra I script: https://metaphor.ethz.ch/x/2025/hs/401-1151-00L/sc/Menny-Akka%20-%20Lineare_Algebra_I.pdf — locate relevant definitions, propositions and proofs; verify actual page/section numbers.
- Velleman, *How to Prove It* (HTPI): use legitimate accessible excerpts or my local authorized materials where present; identify edition, chapter and page; do not guess or fetch unauthorized copies.
- Include linear maps, kernel/image, projections, sums/direct sums, quantifiers, implications, nested expressions, contextual ambiguity, proof structure, and technical code snippets.

Create bilingual explicit reference transcripts per case: literal, structural, semantic and contextual variants; include expected claims and hypotheses, symbol definitions, context, source locator, acceptable alternatives, and likely failure modes. Start with around 20 carefully selected cases; prioritize quality over volume. Model outputs are candidates, not unquestioned ground truth.

## Phase 1: reproductions and artifacts

1. Create one directory per meaningfully relevant paper/system, with README, exact source/version and setup, reproduction objective, runnable demo, pinned dependency versions or lockfiles, benchmark inputs and actual outputs, and limitations.
2. Distinguish full reproduction, partial replication, conceptual reimplementation and planned/not run. Never fabricate successful runs, timings, model outputs, paper results, compatibility or page references. Timebox unavailable or prohibitively expensive setups.
3. Compare approaches on common inputs and both languages. Separate extraction, verbalization and speech synthesis. Evaluate claim preservation, intelligibility, context utilization, word count, initial playback latency, total generation time, and resource use where feasible. Record hardware and configuration. Avoid reporting text-similarity metrics as semantic accuracy.
4. Produce simple reproducible diagrams and benchmark visualizations, including meaningful comparisons and clearly labeled units. Avoid arbitrary radar scores masquerading as data; subjective ratings must be labeled and rubric-defined.
5. Produce interactive static HTML demos (visual style inspiration: https://cb341-slop.github.io/proof-font/). Show source/context, alternative explicit transcripts, approach selection and optional playback. Make clear whether audio is pregenerated, browser-native, Kokoro, or another provider. Prioritize working examples over fancy UI.
6. Create short Typst PDF notes documenting each experiment, linked findings, assumptions and AI-marked annotations. Use Makefiles to build, test, run demos and regenerate reports. Keep generated artifacts identifiable and reproducible.
7. Maintain simple HTML glossaries; global terminology plus paper/experiment-specific glossaries where useful.

## Phase 2: minimal Zotero plugin

Do not start with a global application, browser extension, custom PDF renderer or model training. First validate the core idea. Then:

- Read selected text / current paragraph and relevant preceding context from Zotero; investigate what mathematical structure is actually available in PDF text.
- Extract concepts, definitions and symbol meanings; produce an explicit contextual spoken transcript using a swappable verbalizer.
- Inspect transcript before/alongside playback; preserve mathematical meaning, avoid hallucinations and provide fallback for uncertain input.
- Synthesize paragraph chunks locally with Kokoro, prefetch next chunk, cache by content/context/model/voice/configuration, support play/pause/stop. Reuse existing Zotero tooling where its license and APIs permit.
- Use a provider interface for deterministic MathSpeak/ClearSpeak, small local models and optional stronger LLMs. No mandatory cloud dependency; no unauthorized ChatGPT session automation or token extraction.
- Never send document text to a cloud provider without clear user approval; use local processing wherever feasible. English and German support should be evaluated separately; confirm Kokoro voice/language coverage and use a suitable alternative provider for unsupported German if necessary.
- A native app or browser extension might follow later, using a reusable core. Firefox built-in PDF viewer restricts content scripts; ordinary web pages offer DOM/MathML advantages.

## Zotero and provenance

I created a Zotero collection named `RESEARCH_PROJECTS`. You are authorized to create a new project collection beneath it and subcollections for literature. Confirm the exact existing parent before writing. Import genuinely relevant bibliographic records, deduplicate, link appropriate legitimate full texts where allowed, and create explicit annotations with 🤖 labeling. Do not edit unrelated collections or records. Track Zotero item keys and citation keys separately in a manifest and synchronize a project `references.bib`; use page-specific citations in findings. Record unavailable documents and failed imports.

## Suggested layout (adapt to local conventions)

```
contextual-math-narration/
  README.md
  AGENTS.md
  Makefile
  .gitignore
  docs/                  # questions, protocol, decisions, glossaries
  literature/            # per-paper notes and Zotero/BibTeX provenance
  corpus/                # schemas, bilingual cases, expected claims
  reproductions/         # each relevant paper/method: README + runnable demo
  benchmarks/            # runner, config, raw outputs, metrics, figures
  demos/                 # simple interactive HTML
  reports/               # Typst sources, PDFs
  core/                  # extraction/context/verbalizer abstractions
  zotero-plugin/         # prototype only after exploration
  metadata/              # prompts, agent tasks, environment, version logs
```

## Definition of done for the first iteration

- Local Git repo, meaningful commits and project README with setup and commands.
- Literature map with page/section-grounded citations, Zotero records and explicit uncertainty.
- At least a small bilingual corpus and real comparison of runnable baselines, plus clear failures.
- Interactive local demo(s) and short compiled Typst report(s), with actual audio when feasible and provider accurately identified.
- A decision on whether and how to proceed to Zotero integration, supported by findings rather than excitement alone.

The previous chat's remote environment could not access my Mac or Zotero; no local repository or Zotero changes were verified. Start by checking access locally. Two remote research agents were paused before deliverables were completed; do not assume their output exists.

Work autonomously within this brief, ask when blocked or when material decisions require my input, and flag diminishing returns. Aim for genuine artifacts, not endless planning.

---

Provenance: user-supplied project brief, archived unchanged above by Codex (OpenAI), AI assistant.
