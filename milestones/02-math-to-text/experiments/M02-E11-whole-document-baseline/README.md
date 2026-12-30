# M02-E11 — Whole-document monolithic baseline

**Status: executed.** Two complete one-page synthetic source PDFs, one instruction and one actual GPT-6.2-Sol Codex call per document. There is no separate formula selection, classification, grounding, packet construction, realization or semantic verification stage in this baseline.

[Academic baseline report](baseline.pdf) · [Average and difference, exact plain text](average.txt) · [Linear system, exact plain text](linear-system.txt) · [Exact prompts, outputs, page hashes and timings](results.json)

Research direction: Dani Bengl. 🤖 AI author: Codex (OpenAI).

## Research question

How well does a single model call on a whole mathematical PDF perform compared with the isolated formula workflow? The user requested a readable whole-document transformation, with a general instruction to distinguish equations, matrices and other mathematical objects in context.

The two source documents are the exact previously used [beginner source PDF](../M02-E06-reader-aware-pipeline/source.pdf) and [linear-algebra source PDF](../M02-E09-isolated-block/source.pdf). The Codex CLI accepts image attachments; no standalone OpenAI API key was available in the environment. Each PDF was therefore rasterized in full at 180 DPI and all pages appended in order to a single call. No page cropping, OCR text extraction, selected equation or extra context packet was supplied. This is a whole-document visual-input baseline. Native PDF-file input would be a separate, untested condition.

## Prompt

The exact shared instruction is stored verbatim in each [record](results.json). It asks for a continuous plain-text reading script, preserving the document's title, authorship, prose, mathematical statements, assumptions and order; all inline and displayed mathematics should be verbalized. Numbered references should be retained as concise cues (e.g. “Equation one.” or “Matrix three.” if actually labelled), with context-specific descriptions where helpful. Inferred explanations or source labels should not be invented.

The prompt supplies the general transcription policy, audio-only reader mode and instructions concerning contextual interpretation. It contains no example-specific mathematics or answers for either document. The model returns ordinary plain text rather than a constrained structured output. Both calls used requested model `gpt-6.2-sol`, low effort, the authenticated Codex CLI 0.180.0, an ephemeral read-only session in a separate temporary folder, and disabled web search. Only the original synthetic page images and the shared instruction were supplied.

## Measured result

| Source | Pages | Render (s) | Model call (s) | Input tokens | Cached input | Output tokens |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Average and difference | 1 | 0.316 | 9.942 | 17,366 | 12,800 | 194 |
| Linear system | 1 | 0.288 | 7.943 | 17,366 | 9,216 | 124 |

Both outputs preserved the original author credit and prose. The outputs are saved exactly as model-written plain text. They verbalize every numbered equation and the inline matrix, vector and inverse notation, while retaining equation numbers as spoken cues.

The timings include CLI startup, server processing and final response writing. Rendering is measured separately. The two calls ran concurrently and cache hits differ. The input token counts include the Codex runtime and page-image input. These are descriptive individual observations rather than estimates of typical latency.

## Initial author comparison

**Beginner source.** The whole-document output uses “Mu equals the sum of two, four and six, divided by three, which equals four.” and “Delta equals six minus mu, which equals two.” The symbolic names and calculations survive. The [E06 reader-aware fixture](../M02-E06-reader-aware-pipeline/clean.txt) used a more conceptual explanation of the shared total and Cleo's deviation. The baseline preserves the subtitle which was omitted from E06's clean export.

**Linear-system source.** The whole-document output verbalizes the real field, an invertible two-by-two matrix, the two column vectors in K squared, the system equation, and the inverse product. Its second equation becomes “Equation two. x equals A inverse times b.” The source already says it is the unique solution and establishes the left multiplication by the inverse. The [E09 isolated-request candidate](../M02-E09-isolated-block/pipeline.pdf) explicitly states uniqueness and the order of the inverse product in its replacement body; it may be more self-contained if read independently. For continuous reading, the shorter baseline avoids repeating those claims.

The full-document baseline is a consequential comparator. On these two short, clean synthetic documents, one direct call produces coherent output without explicit context packets. E09's selected grounding and realization calls took 23.695 and 7.762 seconds separately (31.457 seconds as an arithmetic sum), whereas the E11 whole linear-system call took 7.943 seconds, excluding rendering. These are unmatched timing conditions with different inputs, cache states and task scope, so they do not establish an architecture-level latency ranking.

The observation is an exploratory author review; no independent fidelity evaluator or learner study was run. Future comparisons should use the same complete source documents, reader profiles, claim checklist, model effort and repeated timing conditions. Larger mathematical documents with references, redefinitions, diagrams, proof dependencies and challenging layouts are necessary to examine scope errors, omitted content and hallucination. Measure both overall transcript quality and the diagnostic value of the isolated pipeline.

## Reproduction

Rebuild the readable text exports and academic report from recorded results without remote calls:

```sh
make m02-whole-document
```

For a fresh replicate with an authenticated Codex CLI:

```sh
python3 milestones/02-math-to-text/experiments/M02-E11-whole-document-baseline/run.py \
  --model gpt-6.2-sol --output /tmp/m02-e11-replicate.json
```

The [runner](run.py) rasterizes every page, checks page count, records the full source and page-image SHA-256 hashes, uses the exact prompt, and records the final unmodified response plus CLI wall-clock and token usage. Existing output files are preserved. The [result schema](results.schema.json) and `make check` validate source bytes, regenerated full-page images and exact text exports. No private documents were used.

[Experiment register](../README.md) · [Milestone overview](../../README.md)
