# Zotero library and PDF annotations

🤖 Codex (OpenAI), AI assistant, 27 December 2026.

## Verified destination

```text
My Library
└── RESEARCH_PROJECTS (KQXAE6EM)
    └── Contextual mathematical narration (KVFKCB3Y)
        └── Literature (A8UTC9KZ)
```

Expand the project hierarchy in Zotero and select **Literature**. The umbrella collections organize the project. The bibliographic items are filed in the Literature subcollection.

| Artifact | Verified count |
| --- | ---: |
| Bibliographic records | 31 |
| AI-marked research child notes | 31 |
| Structured high-level reading sections | 31 |
| Project tag assignments (44 distinct labels) | 201 |
| Public full-text URL attachments | 14 |
| Locally stored, hash-verified PDFs | 14 |
| Actual page-positioned AI-marked PDF highlights | 40 |
| Descriptive highlight comments | 40 |

All records and attachments were independently checked through Zotero 10.0.11’s local API. A second reconciliation matched all 31 existing items and verified the same stored PDFs and highlights without writing duplicates. The 14 public PDFs are stored in Zotero’s local data directory. Temporary download copies are outside Git.

The 29 December 2026 [pedagogy literature extension](pedagogy.md) adds 16 bibliography records, local reading notes and intended tags to the repository. Their Zotero item keys are explicitly pending in the [manifest](zotero-manifest.json). The local API read attempt in this session encountered a sandbox permission error; the verified counts above apply to the earlier 31 items. On 30 December 2026, the [visual annotation literature review](visual-annotation.md) added 17 bibliographic records and corresponding local reading notes and tags. These also have null item keys pending import, bringing the local catalogue to 64 records. The M02-E08 [algebraic structure-sense study](https://doi.org/10.1007/s10649-025-10394-0) adds one further local record, reading note and intended tags. The reader-access, context-retrieval/ML and PDF transport literature extensions added 26 further local records. The catalogue now contains 91 records, of which 60 are pending Zotero import.

## High-level reading notes

Expand any of the 31 literature items and open its existing research child note. Each note starts with a 🤖 Codex (OpenAI) reading summary containing the central question, approach, findings, relevance to contextual narration, and limitations and local reproduction status. This covers papers, corpus sources, software, models and datasets. The existing source-specific note follows the summary.

All 31 summaries and the original note text were verified by reading the updated Zotero items through the local API. The [structured note source](zotero-high-level-notes.json) contains the same summaries for repository-based access, and the [manifest](zotero-manifest.json) records their verification status.

## Find literature by tags

Select **Literature** and filter with Zotero's tag selector. Each bibliographic item has tags drawn from four groups.

| Tag prefix | Purpose | Example |
| --- | --- | --- |
| `experiment:` | Relevance to the numbered [experiment register](../docs/experiments/README.md) | `experiment: E01 — contextual rules` |
| `reproduction:` | Relevance to one of the [reproduction studies](../reproductions/README.md) | `reproduction: MathReader` |
| `topic:` | Research concepts and techniques | `topic: symbol disambiguation` |
| `kind:` | Resource type | `kind: research` |

Tags express relevance, encompassing background literature and consulted tools as well as executed components. All 201 assignments across the 31 bibliographic items were read back and verified via the local API. The [tag mapping](zotero-tags.json) lists all assignments. The reproduction status of individual sources is described in their reading notes.

## Stored PDFs and annotations

The source PDF, SHA-256, actual Zotero attachment key and file verification are in [zotero-pdfs.json](zotero-pdfs.json). The [annotation plan](zotero-pdf-annotation-plan.json) records source anchors and comments. [Verified PDF highlights](zotero-pdf-annotations.json) records every actual word rectangle, page index and Zotero annotation key.

| Citation key | PDF pages | Stored attachment key | PDF highlights |
| --- | ---: | --- | ---: |
| `volbach2026readaloud` | 8 | `IEABIIQW` | 3 |
| `roychowdhury2025intelligibility` | 5 | `EB3RAJNC` | 3 |
| `hyeon2025mathreader` | 5 | `5ID88WKH` | 3 |
| `carlisle2024intent` | 12 | `7TTZUTYJ` | 3 |
| `alexeeva2020mathalign` | 9 | `SHL6IG6M` | 2 |
| `joice2025carmen` | 10 | `X3LSUKM9` | 3 |
| `li2026formulaspeech` | 9 | `NIQ7NLCP` | 3 |
| `frankel2016clearspeak` | 45 | `8WCI4QI2` | 3 |
| `asakura2024disambiguation` | 13 | `Z2R9JC39` | 3 |
| `bengl2026proofs` | 16 | `HR8WG2ML` | 3 |
| `ginosar2021lineare` | 443 | `MUJAJN9I` | 4 |
| `hattori2025informalization` | 14 | `WUERCCWT` | 3 |
| `meadows2023mathnlp` | 23 | `NY5AXXIU` | 2 |
| `stapleton2020codesumm` | 12 | `NBRF99SJ` | 2 |

Each annotation is an actual Zotero PDF highlight with a 🤖 Codex (OpenAI) comment and page locator. Open the stored PDF in Zotero and click a highlight in the reader to see its comment. Every comment explains the **research question**, **why the passage is highlighted**, **project relevance and a concrete check**, and **evidence and limitations**. For example, the highlighted aggregate results in Read-Aloud Math identify the question of how context affects simple versus extended narration and motivate a preceding-context experiment with semantic claim checks. The highlight plan links the individual passages to the relevant project experiments.

Poppler word boxes were matched to exact short text spans on the specified actual PDF page. Coordinates were converted to the PDF bottom-left coordinate system, and sort character offsets approximate the reader’s text order. The local item API was used to verify each resulting rectangle, annotation key and descriptive comment.

## Reconciliation and access

- [Bibliography](../references.bib) contains the stable citation keys.
- [Zotero manifest](zotero-manifest.json) records the corresponding actual Zotero item keys, notes, stored attachment keys and highlights.
- [Research annotation sources](zotero-annotations.json) records the cited source versions and public full-text links.

The initial helper returned HTTP 403 while the local API preference was disabled. The user subsequently enabled the setting in Zotero. Its [documented Zotero 10 local write API](https://www.zotero.org/support/dev/web_api/v3/local_api) supports collection and item creation with a native authorization dialog. The [file upload API](https://www.zotero.org/support/dev/web_api/v3/file_upload) was used for the actual stored PDFs. The authorization key remains in process memory only.

To reconcile or regenerate using the documented local API, see [scripts](../scripts/README.md). No original PDF files were added to the repository. The user’s other Zotero records and collections were not modified.

[Back to the literature map](README.md)
