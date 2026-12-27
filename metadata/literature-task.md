# Literature task provenance

🤖 AI author: Codex (OpenAI). Agent /root/literature, 2026-12-27; model identifier unavailable.

## Exact assigned task

> Own literature investigation and literature/ directory plus references.bib. Read the user's brief at /Users/cb341/Downloads/contextual-math-narration-codex-brief.md. Use web to independently verify actual papers, page/section, source versions, Zotero tooling docs, SRE/Kokoro coverage, proof sources as relevant. Document limitations, per-system scope/status and citations. Do not invent claims. Coordinate bibliographic keys with Zotero agent via message. Focus on honest and useful scoped first iteration. Save factual findings, sources, commands and exact task prompt in metadata/literature-task.md. Include visible AI disclosure. No git commits. Send summary when done.

## Evidence and operations

- Retrieved arXiv PDFs 2610.24917, 2506.11086, 2501.07088, 2407.06720; searched MathAlign, CARMEN, Formula-Speech, ClearSpeak by title and opened publisher PDFs; IJCAI alternate host recovered PDF. Inspected Asakura/Miyao, Hattori, Meadows/Freitas ACL texts, and author-hosted Stapleton study.
- Verified Zotero releases/privacy/plugin docs, SRE README/locale and Kokoro model/voices/German PR. Identified Pavel Ievlev's competing implementation; web/raw initially failed but public GitHub connector recovered pinned v0.2.13 tree, README, manifest and code files.
- Local commands: `sed -n '1,180p' /Users/cb341/p/math-writeups/exploring-notations-for-proofs/exploring-notations-for-proofs.typ`; `/usr/libexec/PlistBuddy -c 'Print CFBundleShortVersionString' /Applications/Zotero.app/Contents/Info.plist` gave 10.0.11; `command -v pdftotext` gave /opt/local/bin/pdftotext. ETH script publisher-hosted edition inspected.
- Lexical test: `node reproductions/tts-for-math/demo.cjs > reproductions/tts-for-math/output.json` and `git hash-object` verified source/license. No model calls or Zotero changes by this agent.
- Findings in literature/README.md and literature/tooling.md. Upstream claims distinguished from own runs; exact URLs/locators are inside notes.
