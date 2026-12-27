# Zotero import and annotations

🤖 Codex (OpenAI), AI assistant.

The intended destination is `RESEARCH_PROJECTS / Contextual mathematical narration / Literature`. The authorized Zotero plugin helper verified the existing parent using `selected-target --json` (connector ID C61), but the project and literature children were absent. The desktop API returned HTTP 403, including after the user authorized the helper's enable/restart attempt (`enabled: true, restarted: false`). The connector server still returned HTTP 200. The local API is read-only and the connector helper can import to the selected collection. It has no create-collection operation.

The first attempted collection creation via device control was interrupted at the user's request before completion. No collection was created, as verified through the connector. The user then authorized the installed helper. No literature has been imported during these checks.

The project [manifest](zotero-manifest.json) records citation keys separately from actual Zotero item keys. Once Zotero is available, deduplicate by DOI, arXiv identifier and title. Reuse existing items and attach legitimate full texts only where permitted. Use 🤖-marked notes with page-specific evidence from the [literature map](README.md).
