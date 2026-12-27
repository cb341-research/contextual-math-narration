# Local environment (2026-12-27, Europe/Zurich)

🤖 Codex (OpenAI), AI assistant.

- Workspace was an empty initialized Git repository at the requested path. No prior commit.
- Inspected `/Users/cb341/p/math-writeups` read-only: Typst 0.15.0, Make, New Computer Modern, A4 and documented AI contribution. Its recent Git commits use `Co-Authored-By: … <codex@openai.com>`.
- macOS 26.6.2 build 25G83, Darwin arm64 T6000. Hardware memory query restricted by sandbox.
- Python 3.9.6, Typst 0.15.0, Node 25.9.0, npm 11.12.1. macOS `say` available with English and German voices listed.
- Zotero 10.0.11 local connector HTTP 200; local read API HTTP 403 outside sandbox. In sandbox, localhost request failed with EPERM.
- Zotero UI displayed existing RESEARCH_PROJECTS parent and built-in Read Aloud control; user then explicitly requested MCP-only Zotero operation. No Zotero-named MCP tool or configured server exposed by `codex mcp list` in this session. Initial subcollection creation action was interrupted and final state is unverified.
- Agent model identifiers are unavailable in the tool context. Actual assigned prompts are retained separately. No private reasoning is logged.
- No cloud provider receives document content as part of model experiments.

Follow-up: the user authorized the installed helper after the MCP-only clarification. The `enable --restart` helper backed up prefs but returned restarted=false and HTTP 403. `selected-target --json` confirmed the parent collection C61 and absence of the requested project subcollection. No Zotero import or annotation was verified. User requested the Git trailer `Co-Authored-By: GPT-6.2-Sol high <codex@openai.com>`; exact model identity is unavailable, so this label records the requested convention.

After the first Git commit, untracked project artifacts unexpectedly disappeared. No stash, reset or clean command was run. The team restored source artifacts from recorded commands and temporary backups, reran deterministic comparisons and regenerated audio. The current outputs reflect the restored reruns. Full workspace checkpoint archives in /private/tmp were used for recovery; the final repository is authoritative.

Final verification: `make all check` compiled both two-page Typst reports, generated static data and summary figure, validated 22 bilingual cases and 272 common benchmark rows, and syntax-checked browser JavaScript. A stub-DOM Node smoke test exercised case selection, EN/DE switching, actual ClearSpeak output, recorded audio selection and summary groups. PDF pages were rendered by Poppler and visually checked. Both audio files were validated with ffprobe (4.64 and 4.66 seconds). The separate eight-request raw ChatML recovery was recorded without merging malformed outputs. No remote repository/push used.


## Verified Zotero import and PDF highlights (27 December 2026)

After the user enabled the local Zotero API, the official Zotero 10 local write interface was available. The previous HTTP 403 and pending collection status are superseded. The user approved Zotero’s own authorization dialog. `python3 -B scripts/zotero-sync.py --apply` created the exact project hierarchy beneath RESEARCH_PROJECTS, then verified 31 bibliographic entries with stable native citation keys, 31 AI research child notes and 14 public PDF links. `python3 -B scripts/zotero-pdfs.py --attach` downloaded 14 public PDF editions to /private/tmp/narration-zotero-pdfs and registered each as a stored local attachment through Zotero’s three-phase file API. Both downloaded and stored bytes were SHA-256 verified. `python3 -B scripts/zotero-annotate.py --apply` created and verified 40 actual PDF highlights with page-specific 🤖 Codex (OpenAI) comments. Poppler bbox-layout text spans provided the rectangles. The attachment children endpoint omits annotations, so tagged annotation items were reconciled directly instead. A subsequent run of all three scripts verified the same records, files and highlights without duplicate writes. No full PDFs or authorization keys were committed. Exact source URLs, checksums, collection/item keys and highlight positions are in the literature manifests.
