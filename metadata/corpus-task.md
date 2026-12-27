# Corpus agent task and findings

AI author: Codex (OpenAI), 2026-12-27.

## Assigned task brief (verbatim)

> Own corpus/ and create ~20 carefully authored bilingual cases per brief /Users/cb341/Downloads/contextual-math-narration-codex-brief.md. Inspect local proof repo read-only; provenance and clear source distinction. Include literal, structural, semantic, contextual en/de references, claims/hypotheses, prior vs neighboring context, definitions, acceptable alternatives, failure modes. Coordinate schema immediately with benchmark agent and root. Use JSON, clear schema/readme, visible AI attribution. Save exact task brief and externally reportable findings in metadata/corpus-task.md. No git commits.

Agent path: `/root/corpus`. The runtime did not expose an exact model identifier to this agent. No external model inference was used for corpus construction. The source contexts and references are assistant-authored.

## Inputs and commands

- `cat /Users/cb341/p/math-writeups/README.md`
- `cat /Users/cb341/p/math-writeups/exploring-notations-for-proofs/exploring-notations-for-proofs.typ`
- `cat /Users/cb341/p/math-writeups/exploring-notations-for-proofs/SetDistributivity.lean`
- `git -C /Users/cb341/p/math-writeups rev-parse HEAD` → `aa5ff50a489d9345ddc236f1093e8a6a0689c437`
- `git -C /Users/cb341/p/math-writeups status --short` → empty
- `pdfinfo /Users/cb341/p/math-writeups/exploring-notations-for-proofs/exploring-notations-for-proofs.pdf` → 16 pages, cover page 1, author metadata Dani Bengl and Codex GPT-6.1 Sol, Creator Typst 0.15.0
- `pdftotext -layout /Users/cb341/p/math-writeups/exploring-notations-for-proofs/exploring-notations-for-proofs.pdf -` → inspected corresponding pages 4–13 to confirm proof-representation locators
- `nl -ba /Users/cb341/p/math-writeups/exploring-notations-for-proofs/SetDistributivity.lean` → source excerpt lines 21–30
- Literature agent reported verified locators for the ETH lecture notes (2020/2021 version dated 21 Aug 2021), pp. 82–83 and 98–99. Used for derived original cases c02–c03; see literature investigation for direct retrieval.

## Findings and decisions

🤖 The set-distributivity proof supports an instructive matched comparison: a shared forward inclusion can be presented through case analysis, symbolic substitution, goal-state sequences, spatial proofs and proof-producing code. Actual visual layout is not encoded in plain strings. For the Venn/hybrid and Gentzen cases, a manual description or serialization is explicitly identified as the input.

🤖 Four cases reuse exactly `|A|=3`. Different prefixes license three readings, and one supplies insufficient context. This permits direct testing of context utilization without differences in the mathematical input.

🤖 Candidate references are not listener ratings or independent human validation. No human validation has been undertaken. A data schema and corpus README describe the scope of comparisons, leakage controls and input translations.

## Validation and environment

Python 3.9.6 and Poppler's pdftotext 26.02.0 were available. A standard-library Python check verified sequential unique IDs c01–c22, both language keys and four nonempty reference strings per language per case, bilingual proposition-list fields, and identical source input in the four vertical-bar cases. The source repository's subsequent `git status --short` remained empty. A machine-readable JSON Schema is included.

The installed Python `jsonschema` package also successfully validated the complete corpus against `corpus/cases.schema.json`.
