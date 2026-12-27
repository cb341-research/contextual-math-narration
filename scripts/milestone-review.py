#!/usr/bin/env python3
"""Build the immutable M1 evidence review from its source revision.

AI author: Codex (OpenAI). Recomputes counts from pinned raw evidence,
runs five explicitly exploratory audit probes, and exports JSON and text.
"""
import collections
import hashlib
import json
import statistics
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "reports/milestone-1"
REVISION = "fc01ba8bbeada4e7bcde42e9c90d2543fcd32310"
sources = {}


def source(path):
    raw = subprocess.check_output(["git", "show", f"{REVISION}:{path}"], cwd=ROOT)
    sources[path] = hashlib.sha256(raw).hexdigest()
    return raw


def record(path):
    return json.loads(source(path))


def experiment(identifier, title, scope, observed, limitation, implication, evidence):
    return dict(id=identifier, title=title, scope=scope, observed=observed,
                limitation=limitation, software_implication=implication, evidence=evidence)


def audit_probes():
    core = "core/verbalizer.py"
    assert source(core) == (ROOT / core).read_bytes(), "Audit requires the pinned verbalizer source"
    sys.path.insert(0, str(ROOT))
    from core.verbalizer import contextual

    examples = [
        ("unrelated-determinant", "|A|=3", "latex",
         "The determinant of B is 5.", "The type of A has not been supplied.",
         "The definition refers to B, not A. A remains unresolved.", "unsupported interpretation"),
        ("local-rebinding", "|A|=3", "latex", "In previous chapter A was a finite set.",
         "In this example, A is a square matrix and vertical bars denote its determinant.",
         "The local explicit determinant definition should govern this occurrence.", "conservative missed resolution"),
        ("unrelated-projection", r"V=\ker(T)\oplus\operatorname{im}(T)", "latex",
         "P is a projection. T is a linear automorphism with no projection assumption.",
         "The equality follows under the preceding conditions.",
         "Do not call T a projection; the supplied assertion may itself need a consistency warning.",
         "unsupported interpretation"),
        ("unrelated-vector-space", "U+W=V", "latex", "X is a vector space.", "U, W and V are integers.",
         "Do not reinterpret integer addition as a subspace sum.", "unsupported interpretation"),
        ("shadowed-set", "const unique = [...new Set(values)]", "code",
         "Set is a custom iterable class that preserves duplicates.", "Instantiate it with values.",
         "The built-in Set deduplication assumption is invalid under this binding.", "unsupported interpretation"),
    ]
    results = []
    for identifier, expression, fmt, prior, neighbor, expected, assessment in examples:
        case = {"input": {"text": expression, "format": fmt},
                "context": {"prior": {"en": prior}, "neighboring": {"en": neighbor}}}
        transcript, decision = contextual(case, "en", "prior")
        results.append(dict(id=identifier, input=case, language="en", scope="prior",
                            decision=decision, transcript=transcript, intended_behavior=expected,
                            assessment=assessment))
    return results


def build():
    corpus = record("corpus/cases.json")["cases"]
    bench = record("benchmarks/results.json")
    rows = bench["results"]
    statuses = collections.Counter(row["status"] for row in rows)
    contextual = [row for row in rows if row["method"] == "contextual"]
    decisions = collections.Counter(row["decision"] for row in contextual)
    prior = [row for row in contextual if row["scope"] == "prior"]
    proof_ids = {f"c{i:02d}" for i in range(13, 23)}
    proof_contextual = [row for row in contextual if row["case_id"] in proof_ids]
    fallback = lambda row: row["decision"].endswith("-fallback")
    language_probes = {
        lang: {r["scope"]: {"passed": r["probe_pass"], "total": r["probe_total"]}
               for r in bench["summary"] if r["method"] == "contextual" and r["language"] == lang}
        for lang in ("en", "de")
    }
    raw = record("benchmarks/ollama-raw-results.json")["results"]
    ollama = [r for r in rows if r["method"] == "ollama-qwen3-4b"]
    sre = [r for r in rows if r["method"].startswith("sre-")]
    literal = [r for r in rows if r["method"] == "literal"]
    readaloud = record("reproductions/read-aloud-math/output.json")
    align = record("reproductions/mathalign/output.json")
    carmen = record("reproductions/carmen/output.json")
    mathreader = record("reproductions/mathreader/results.json")
    formula = record("reproductions/formula-speech/results.json")
    proof = record("reproductions/proof-informalization/output.json")
    clarity = record("reproductions/clearspeak-evaluation/stimuli.json")
    listening = record("reproductions/roychowdhury-listening/stimuli.json")
    MathCAT = record("reproductions/mathml-intent/mathcat-results.json")
    intent_sre = record("reproductions/mathml-intent/sre-results.json")
    pdf = record("reproductions/pdf-extraction/extraction-results.json")
    plugin = record("reproductions/tts-for-math/output.json")
    audio = record("demos/audio/manifest.json")
    for sample in audio["samples"]:
        source("demos/" + sample["path"])
    zotero = record("literature/zotero-manifest.json")
    source("benchmarks/claim-review.md")
    source("literature/tooling.md")
    source("literature/zotero-pdf-annotations.json")
    source("literature/zotero-pdfs.json")
    source("literature/zotero-status.md")
    source("references.bib")
    source("docs/experiments/README.md")
    source("reproductions/README.md")
    probes = audit_probes()

    bars = [
        {"case_id": r["case_id"], "language": r["language"], "transcript": r["transcript"],
         "decision": r["decision"]}
        for r in prior if r["case_id"] in {"c04", "c05", "c06", "c07"}
    ]
    mathreader_calls = [call for r in mathreader["results"] for call in r["model_calls"]]
    WER = {p["probe"]: p["wer"] for p in formula["metric_edge_cases"]}
    paired_durations = collections.defaultdict(dict)
    for clip in clarity["clips"]:
        paired_durations[(clip["case_id"], clip["language"])][clip["method"]] = clip["duration_seconds"]
    # Explicit method labels are retained in the stimulus data.
    shorter = sum(
        next(v for k, v in pair.items() if "clear" in k.lower()) <
        next(v for k, v in pair.items() if "math" in k.lower())
        for pair in paired_durations.values()
    )
    metrics = {
        "corpus": {"cases": len(corpus), "candidate_transcripts": sum(
            len(c["references"][lang]) for c in corpus for lang in ("en", "de")),
            "related_proof_cases": len(proof_ids), "languages": ["en", "de"]},
        "benchmark": {"attempts": len(rows), "emitted": statuses["ok"],
                      "unsupported": statuses["unsupported"], "errors": statuses["error"],
                      "literal": {"emitted": sum(r["status"] == "ok" for r in literal), "attempts": len(literal)},
                      "contextual": {"emitted": len(contextual), "attempts": len(contextual),
                                     "fallbacks": sum(fallback(r) for r in contextual),
                                     "decisions": dict(decisions), "explicit_bar_ambiguity": decisions["bar-ambiguous"],
                                     "prior_attempts": len(prior), "prior_fallbacks": sum(fallback(r) for r in prior),
                                     "proof_attempts": len(proof_contextual),
                                     "proof_fallbacks": sum(fallback(r) for r in proof_contextual),
                                     "targeted_probes": language_probes},
                      "sre": {"emitted": sum(r["status"] == "ok" for r in sre), "attempts": len(sre)},
                      "bar_examples": bars},
        "local_model": {"initial_attempts": len(ollama), "initial_accepted": sum(r["status"] == "ok" for r in ollama),
                        "recovery_attempts": len(raw), "recovery_accepted": sum(r["status"] == "ok" for r in raw)},
        "extraction": {"pdf_modes": len(pdf["outputs"]), "fraction_boundaries_retained": sum(
            r["explicit_fraction_separator_present"] for r in pdf["outputs"])},
        "existing_plugin": {lang: dict(collections.Counter(
            r["status"] for r in plugin["results"] if r["language"] == lang)) for lang in ("en", "de")},
        "read_aloud": {"formulas": readaloud["formulas"], "scores": readaloud["overall"]["comparisons"],
                       "matching_approx_bleu": readaloud["overall"]["exact_within_1e-5"],
                       "mean_absolute_bleu_difference": readaloud["overall"]["mean_absolute_difference"],
                       "exported_means": {k: v["exported_mean"] for k, v in readaloud["conditions"].items()}},
        "mathalign": {"fixtures": align["fixture_count"], "gold_links": align["scope_results"]["none"]["gold_count"],
                      "strict_joint_f1": {k: v["metrics"]["strict_joint"]["f1"] for k, v in align["scope_results"].items()}},
        "carmen": {"attempts": len(carmen["cases"]), "counts": carmen["counts"]},
        "mathreader": {"translations": len(mathreader_calls), "cases": len({r["case_id"] for r in mathreader["results"]}),
                       "median_formula_cpu_ms": statistics.median(call["elapsed_ms"] for call in mathreader_calls)},
        "formula_speech": {"demux_probes": len(formula["demux_results"]),
                           "token_order_preserved": sum(r["token_order_preserved"] for r in formula["demux_results"]),
                           "word_boundaries_preserved": sum(r["word_boundaries_preserved"] for r in formula["demux_results"]),
                           "metric_comparisons": len(formula["transcript_metric_results"]), "wer_examples": WER},
        "intent": {"mathcat_outputs": len(MathCAT["results"]), "sre_outputs": len(intent_sre["results"])},
        "proof": {"observed_states": len(proof["steps"]), "scope_passed": proof["scope_probes_passed"],
                  "scope_total": proof["scope_probes_total"], "exit_code": proof["exit_code"]},
        "listening": {"clearspeak_clips": len(clarity["clips"]), "voice_clips": len(listening["clips"]),
                      "clear_shorter_pairs": shorter, "style_pairs": len(paired_durations),
                      "participant_count": clarity["human_participants"] + listening["human_participants"]},
        "local_audio": {"samples": audio["samples"]},
        "zotero": {"records": len(zotero["records"]), "high_level_notes": zotero["high_level_note_count"],
                   "stored_pdfs": sum(r.get("stored_pdf_status") == "verified local stored PDF" for r in zotero["records"]),
                   "descriptive_highlights": zotero["pdf_descriptive_annotation_count"],
                   "tag_assignments": zotero["tag_assignment_count"], "unique_tags": zotero["unique_project_tag_count"]},
        "adversarial_audit": {"probes": len(probes),
                              "unsupported_interpretations": sum(r["assessment"] == "unsupported interpretation" for r in probes),
                              "conservative_missed_resolutions": sum(r["assessment"] == "conservative missed resolution" for r in probes)},
    }

    experiments = [
        experiment("E01", "Preceding context", "Development-corpus exploratory comparison",
                   "10/13 → 12/13 → 13/13 targeted lexical probes per language (none, neighboring, prior); 88/132 contextual rows use fallbacks.",
                   "Rules and tests shared the authored corpus; lexical matches do not establish meaning. Five new audit probes reveal symbol-linking failures.",
                   "Scope and bind definitions to identifiers; log fallback, explicit uncertainty and evidence span.",
                   ["benchmarks/results.json", "benchmarks/claim-review.md"]),
        experiment("E02", "Literal and structural reading", "Actual SRE/MathJax plus literal baseline",
                   "44/44 literal outputs; SRE 48/88 outputs with 40 unsupported inputs. Identical bars default to absolute value; im(T) and German c17 errors.",
                   "Standalone LaTeX harness excludes prose/code; successful output is not a fidelity score.",
                   "Keep literal and structural fallbacks; validate intent and localized rendering before speaking.",
                   ["benchmarks/results.json", "benchmarks/sre-results.json", "benchmarks/claim-review.md"]),
        experiment("E03", "PDF extraction", "One authored PDF, three Poppler modes",
                   "Direct-sum and quantifier glyphs survive all three modes; explicit nested-fraction boundaries survive none.",
                   "Single synthetic page; actual Zotero reading order, math structure and prefix selection untested.",
                   "Retain source representation, coordinates and loss flag; defer when extraction is inadequate.",
                   ["reproductions/pdf-extraction/extraction-results.json"]),
        experiment("E04", "Existing TTS for Math plugin", "Pinned lexical component",
                   "5/11 English transcribed, 6 deferred; 0/11 German transcribed, 11 deferred.",
                   "Vision stage, native reader hooks, installed plugin compatibility and cache behavior untested.",
                   "Investigate reuse of the MIT plugin and existing playback UI; replace or extend the resolver only if feasible.",
                   ["reproductions/tts-for-math/output.json", "literature/tooling.md"]),
        experiment("E05", "Local Qwen3 pilot", "Actual local chat-template requests",
                   "0/8 accepted transcripts, with invalid or truncated responses.",
                   "Output contract/integration failure; model semantic ability remains unknown.",
                   "Fix minimal bounded response contract before semantic benchmarking.",
                   ["benchmarks/ollama-results.json"]),
        experiment("E06", "Raw ChatML recovery", "Actual local raw-template attempts",
                   "0/8 additional accepted transcripts.",
                   "No usable model baseline; changing template alone did not recover the interface.",
                   "Require reliable structured output on simple controls; retain deterministic fallback.",
                   ["benchmarks/ollama-raw-results.json"]),
        experiment("E07", "Local speech", "Actual macOS say synthesis",
                   "Two local reference samples, EN and DE, about 4.64 and 4.66 seconds.",
                   "Sample creation proves local audio, not first-audible latency or comprehension.",
                   "Use verified local provider for the first wedge; audition Kokoro separately.",
                   ["demos/audio/manifest.json"]),
        experiment("R01", "Read-Aloud Math", "Released-score reaggregation; approximate independent BLEU",
                   "2,400 scores; all four exported means reproduced; 2,107 within 1e-5 under approximate independent scoring. Simple 69.308→57.853, extended 29.013→40.351.",
                   "Surrounding context includes future prose; BLEU is lexical; no original LLM runs.",
                   "Compare earlier-only windows and judge mathematical claims independently.",
                   ["reproductions/read-aloud-math/output.json", "literature/README.md"]),
        experiment("R02", "MathAlign", "Actual historical scorer on new authored fixture",
                   "Seven fixtures, eleven links; joint strict F1 0.182→0.545 from no to prior context. Lenient match can accept nonlinear vs linear.",
                   "Original dataset and extraction pipeline unavailable; small fixture.",
                   "Use identifier/span grounding and exact meaning checks; lexical overlap is supplementary.",
                   ["reproductions/mathalign/output.json"]),
        experiment("R03", "CARMEN", "Conceptual pipeline with pinned pylatexenc 2.10",
                   "7/15→12/15 transcribed per language with prior context; two deferrals per condition, kernel and nested grouping losses.",
                   "Original rule implementation unavailable; transcribed count does not measure correctness.",
                   "Introduce explicit extraction/normalization loss detection and source-preserving deferral.",
                   ["reproductions/carmen/output.json"]),
        experiment("R04", "MathReader", "Actual upstream T5 component, local CPU",
                   "13 translations across nine cases; median about 220 ms per formula call; all eight bar inputs read absolute value.",
                   "Isolated English formula translation; OCR and original VITS unrun.",
                   "Candidate structural baseline after source extraction, not a context resolver.",
                   ["reproductions/mathreader/results.json"]),
        experiment("R05", "Formula-Speech", "Actual token demux and metric functions",
                   "20/20 token streams preserve order, 0/20 word boundaries; 100 transcript comparisons. Missing bars can score WER 0; faithful paraphrase 0.875.",
                   "Synthetic token streams; full model inference, training and ASR unrun.",
                   "Keep text/audio stages inspectable and use claim checks alongside lexical metrics.",
                   ["reproductions/formula-speech/results.json"]),
        experiment("R06", "MathML author intent", "Actual MathCAT and SRE preference probes",
                   "34 outputs; MathCAT respects supplied bar intents; SRE ClearSpeak explicit preferences work; German cardinality contains English.",
                   "Intent is provided by the experiment, not inferred. Localization gaps remain.",
                   "Use explicit meaning as a typed interface to speech; inspect localized transcript.",
                   ["reproductions/mathml-intent/mathcat-results.json", "reproductions/mathml-intent/sre-results.json"]),
        experiment("R07", "Formal proof states", "Actual Lean proof tracing; authored narration templates",
                   "19 observed tactic states; 12/12 scope probes; successful Lean exit.",
                   "One source proof, hand-authored templates; all 60 common proof-group contextual rows fall back.",
                   "Use structured goals, premises and branch state for proof narration; test an unseen theorem.",
                   ["reproductions/proof-informalization/output.json", "benchmarks/results.json"]),
        experiment("R08", "Listening-study preparation", "Actual 12 style clips + 8 fixed-transcript voice clips",
                   "20 verified audio files; all six paired ClearSpeak clips shorter; zero human participants.",
                   "No listener comprehension, preference or accessibility conclusion.",
                   "Counterbalance style and voice; test reconstruction before ratings; record replays and first-audible latency.",
                   ["reproductions/clearspeak-evaluation/stimuli.json", "reproductions/roychowdhury-listening/stimuli.json"]),
    ]
    unknowns = [
        ("Grounded interpretation", "Can a resolver link a term to the right symbol through redefinitions, negations, distractors and scopes?",
         "Independently authored, held-out bilingual symbol/claim fixtures with correct abstention and forbidden additions."),
        ("Extraction and reader access", "What source/position information and earlier prose can an installed Zotero reader deliver reliably?",
         "Paired source and synthetic/authorized PDFs, actual selection and prefix instrumentation; compare structures and reading order."),
        ("Generalization and proof", "Do semantic transcripts preserve hypotheses, quantifiers, local assumptions and equivalent proof presentations?",
         "Blind claim-unit review on new expressions and an unseen second Lean theorem; isolate fallback coverage."),
        ("German and local models", "Can a localized backend and a bounded local model emit usable faithful transcripts on unseen content?",
         "Separate EN/DE scoring; oracle intent control; output-contract smoke tests before model quality measures."),
        ("Human comprehension", "Does contextual speech actually make expressions easier to reconstruct, and which style or voice helps?",
         "Counterbalanced listening pilot, reconstruction before ratings; report participant count, error types and uncertainty."),
        ("Playback and privacy", "Can the reader produce audio quickly enough, respect context invalidation and cancel cleanly without egress?",
         "Measure cold start, extraction, transcript, first-audible and total audio latency separately; context-key cache and stop tests."),
    ]
    next_steps = [
        {"id":"M2.1","priority":"P0","title":"Scoped interpretation and held-out evaluation",
         "work":"Freeze 12–24 independently authored case groups (including identical notation with unrelated or changed definitions), with both languages, gold evidence spans and forbidden additions. Compare literal, structural, oracle intent and automatic resolver; assign independent claim reviewer.",
         "exit_checks":"Every attempted row logged with P/O/D/U claim assessments, output status and fallback. Explicitly unresolved inputs get literal/structural fallback with warning. Zero invented high-severity claims in the reviewed selected fixture is a proposed integration gate; report coverage and failures, not a general safety guarantee.",
         "evidence_refs":["E01","E02","R02","R06","R07","Audit A1–A5"]},
        {"id":"M2.2","priority":"P0","title":"Local Zotero transcript-first spike",
         "work":"Use an isolated developer profile and one small synthetic PDF with LaTeX/MathML sidecar, plus two authorized technical passages. Inspect pinned MIT TTS for Math integration before selecting reader hooks. Capture selection, location, earlier-only context and source loss; show editable transcript and uncertainty. Use actual local macOS speech first.",
         "exit_checks":"Selection and prefix provenance reproducibly correct; no future-text leakage; lost structure is flagged; both languages produce valid local audio; explicit play/pause/stop and cancellation; no document egress; cache identity changes with context/provider/voice. Record a blocker precisely if reader hook fails.",
         "evidence_refs":["E03","E04","E07","R03","R06"]},
        {"id":"M2.3","priority":"P1","title":"Listener and playback pilot",
         "work":"Use the held-out, verified transcripts, existing 20 clips and counterbalanced new context-dependent pairs. Ask for reconstruction before giving diagnostic hints; separate voice/style from text quality; measure first audible, total audio time and replay events.",
         "exit_checks":"Record actual participant count and responses, language, controls, claim rubric and uncertain/missing results; no preference conclusion before data. Report cold and warm timing distributions, prefetch behavior and cancellation separately.",
         "evidence_refs":["E07","R05","R08"]},
        {"id":"M2.4","priority":"P2","title":"Model and proof extensions",
         "work":"After transcript contract is stable, repair the local-model provider on simple known-good requests. Test a second unseen Lean theorem with goal/state-derived narration. Evaluate Kokoro EN and suitable DE provider under the same transcript contract.",
         "exit_checks":"Successful bounded transcript interface, measured accuracy/abstention on held-out cases; logical dependencies verified in new proof; language/provider audio capability and license recorded.",
         "evidence_refs":["E05","E06","R04","R07"]},
    ]
    insights = [
        ("Context must be symbol-linked.", "Prior prose improved narrow probes, but unrelated definitions can trigger false meanings; local rebinding can be missed. Build a scoped definition index with evidence spans and explicit unknowns."),
        ("Coverage is not correctness.", "88/132 contextual outputs are fallbacks (67% rounded). The 60 proof-group outputs all fall back. Log distinct resolved, unresolved, fallback, unsupported and invalid statuses."),
        ("Existing speech engines have useful intent interfaces.", "MathCAT consumes supplied MathML intent and SRE accepts ClearSpeak preferences. Treat them as renderers after grounded resolution. Maintain inspectable localized speech."),
        ("Extraction is a scientific and product boundary.", "PDF text and normalization flatten nested structures. Preserve source or coordinate-linked spans, recover structure when verified, and surface uncertainty before speaking."),
        ("Metrics must capture meaning and listening.", "BLEU responds to wording and WER can erase bars. Preserve claim checks and independent reconstruction; audio generation and clip duration alone do not measure comprehension."),
        ("A real proof trace is valuable structure.", "Lean scope checks supply reliable premises and goals for one theorem. Document inference dependencies rather than narrating tactic tokens by default."),
    ]

    video = [
        {"title":"Milestone 1 | Contextual mathematical narration",
         "headline":"A supported direction: a small transcript-first reader experiment",
         "bullets":["22 bilingual cases · 272 common attempts", "13 reproduction directories investigated · 31 Zotero records",
                    "Decision: test a narrow integration alongside held-out semantic evaluation"],
         "narration":["This milestone review was authored by Codex, OpenAI, with research direction from Dani Bengl.",
                      "Milestone one establishes a useful research direction: an inspectable, context-aware mathematical transcript, followed by local speech.",
                      "We have twenty-two bilingual cases, two hundred and seventy-two recorded attempts, and a populated literature library. The next decision is a focused prototype with independent validation."]},
        {"title":"One expression, four readings",
         "headline":"|A| = 3",
         "bullets":[next(r["transcript"] for r in bars if r["case_id"] == cid and r["language"] == "en")
                    for cid in ("c04","c05","c06","c07")],
         "narration":["These actual contextual outputs show how identical bars can mean cardinality, determinant, or absolute value. The missing-context case explicitly retains ambiguity.",
                      "The literal baseline reads vertical bar, capital A, vertical bar, equal sign, three. The controlled comparison demonstrates why earlier definitions can matter."]},
        {"title":"Coverage is different from semantic quality",
         "headline":"88 of 132 contextual outputs are fallbacks",
         "bullets":["54 literal fallbacks · 34 structural fallbacks · 44 pattern responses",
                    "Targeted probes: 10/13 none → 12/13 neighboring → 13/13 prior (each language)",
                    "All 60 proof-group attempts fell back · no generalization estimate"],
         "narration":["There is an important coverage gap. Eighty-eight of one hundred thirty-two contextual attempts used literal or structural fallback.",
                      "The targeted lexical probes improved with prior context, but these were development examples, and all sixty proof-group attempts fell back. We still need independent semantic evaluation."]},
        {"title":"Evidence from real components",
         "headline":"Useful modules, distinct failure modes",
         "bullets":["34 actual author-intent and preference outputs", "19 Lean states · 12/12 local-scope probes",
                    "PDF fraction grouping lost in 3/3 modes · WER can miss removed bars"],
         "narration":["Math CAT and Speech Rule Engine can render supplied intentions or preferences. A real Lean trace gives nineteen proof states with twelve successful scope checks.",
                      "PDF extraction loses grouping in the test fixture, and a word error metric can miss removed vertical bars. Preserve structure and check meaning at each stage."]},
        {"title":"What is unresolved",
         "headline":"Four of five new audit probes add unsupported interpretations",
         "bullets":["Unrelated determinant of B → determinant of A", "Unrelated projection cue → calls T a projection",
                    "Scoped rebinding → conservative missed resolution", "0/16 accepted local-model transcripts · 0 listening participants"],
         "narration":["Five new adversarial probes expose limitations in the current context rules. One mentions a determinant of B, but the reader incorrectly chooses determinant for A. Another introduces an unsupported projection assumption.",
                      "A rebinding example correctly signals uncertainty but misses the current definition. Local-model integration and human understanding are also unvalidated."]},
        {"title":"First software wedge",
         "headline":"Selection → evidence → transcript → local speech",
         "bullets":["Zotero selection + preceding spans → structure and scoped definitions",
                    "Resolver emits meaning, evidence, uncertainty and editable transcript",
                    "Local provider → playback, cancellation and context-aware cache"],
         "narration":["Use an isolated Zotero developer profile and investigate the existing T T S for Math plugin. Start from a selected paragraph and verified earlier spans.",
                      "Make an editable transcript with evidence and explicit uncertainty. Reuse established speech components where they fit, then verify local playback, cancellation and cache invalidation."]},
        {"title":"Real local audio | Corpus case c01",
         "headline":"A projection's kernel and image",
         "bullets":["Reference candidate, not a model-output claim", "English voice Daniel · German voice Anna", "macOS say · actual recorded project samples"],
         "narration":["These two short recorded reference readings demonstrate the existing local synthesis path, first English, then German."],
         "audio_examples":[{"path":"demos/"+sample["path"], "transcript":sample["transcript"],
                            "language":sample["language"], "voice":sample["voice"]} for sample in audio["samples"]]},
        {"title":"Next milestone | Evidence before expansion",
         "headline":"Two P0 tasks: grounded semantics and reader feasibility",
         "bullets":["Held-out bilingual tests with scope, distractors, negation and abstention", "Isolated Zotero transcript-first selection and playback spike",
                    "Then controlled listening and end-to-end latency", "Artifacts: Typst PDF · TXT · JSON · MP4"],
         "narration":["The next milestone has two parallel priorities: held-out bilingual semantic tests and a small reader feasibility spike. Exit checks cover evidence spans, explicit fallback, source-loss warnings, and local playback.",
                      "We will then measure listener reconstruction and actual playback latency. The full milestone review and machine-readable evidence are in the repository."]},
    ]
    return {
        "attribution":"Codex (OpenAI), AI author and reviewer; research direction and original proof: Dani Bengl",
        "title":"Milestone 1 review — contextual mathematical narration",
        "date":"2026-12-27", "source_revision":REVISION,
        "decision":"Proceed with a bounded transcript-first Zotero feasibility spike in parallel with held-out semantic validation. Continue evaluation before expanding to a full reader.",
        "scope":"Review of committed experimental artifacts plus five explicitly exploratory English audit probes. Data integrity checks and actual component executions are distinct from independent semantic, comprehension and usability evidence.",
        "metrics":metrics, "experiments":experiments, "adversarial_probes":probes,
        "insights":[{"title":t,"analysis":a} for t,a in insights],
        "unknowns":[{"area":a,"question":q,"next_evidence":n} for a,q,n in unknowns],
        "architecture":[
            {"stage":"Reader adapter","input":"Selection, location, earlier text / authored source","output":"Source span + ordered prefix + structure-loss status"},
            {"stage":"Definition registry","input":"Prior text and structured math","output":"Symbol-specific definitions, scope, provenance, alternatives"},
            {"stage":"Resolver + renderer","input":"Expression, registry, language, style","output":"Meaning/unknown, evidence, explicit transcript and fallback"},
            {"stage":"Transcript review","input":"Candidate plus claim/uncertainty flags","output":"User-approved or edited speech text"},
            {"stage":"Local speech + player","input":"Text, voice/rate, provider configuration","output":"Local audio, play/pause/stop, prefetch, cache and timing"},
        ],
        "cache_identity":["document revision and selected source span","ordered context and scope","resolver and renderer versions/settings",
                          "transcript text and locale","speech provider/model, voice and rate"],
        "next_milestone":next_steps, "video":video,
        "evidence_files":[{"path":path,"sha256":digest} for path,digest in sorted(sources.items())],
    }


def plain_text(review):
    m = review["metrics"]
    lines = [review["title"], review["date"], review["attribution"], "Evidence revision: " + review["source_revision"],
             "", "DECISION", review["decision"], review["scope"], "", "KEY COUNTS",
             f"Corpus: {m['corpus']['cases']} cases; {m['corpus']['candidate_transcripts']} authored candidate transcripts.",
             f"Common benchmark: {m['benchmark']['attempts']} attempts; {m['benchmark']['emitted']} emitted; {m['benchmark']['unsupported']} unsupported; {m['benchmark']['errors']} errors.",
             f"Contextual: {m['benchmark']['contextual']['fallbacks']}/{m['benchmark']['contextual']['attempts']} fallbacks; {m['benchmark']['contextual']['proof_fallbacks']}/{m['benchmark']['contextual']['proof_attempts']} proof-group fallbacks.",
             f"Human participants: {m['listening']['participant_count']}; local model accepted: {m['local_model']['initial_accepted'] + m['local_model']['recovery_accepted']}/{m['local_model']['initial_attempts'] + m['local_model']['recovery_attempts']}.",
             "", "EXPERIMENT REVIEW"]
    for row in review["experiments"]:
        lines.extend(["", f"{row['id']}  {row['title']}  [{row['scope']}]", f"Observed: {row['observed']}",
                      f"Limit: {row['limitation']}", f"Software implication: {row['software_implication']}",
                      "Evidence: " + ", ".join(row["evidence"])])
    lines.extend(["", "FIVE EXPLORATORY AUDIT PROBES (English, prior context)"])
    for probe in review["adversarial_probes"]:
        lines.extend(["", probe["id"], f"Source: {probe['input']['input']['text']}",
                      f"Earlier text: {probe['input']['context']['prior']['en']}",
                      f"Local text: {probe['input']['context']['neighboring']['en']}",
                      f"Actual ({probe['decision']}): {probe['transcript']}",
                      f"Desired behavior: {probe['intended_behavior']}", f"Assessment: {probe['assessment']}"])
    lines.extend(["", "WHAT WE KNOW AND SOFTWARE INSIGHTS"])
    for insight in review["insights"]:
        lines.extend([insight["title"], insight["analysis"], ""])
    lines.append("OPEN QUESTIONS")
    for item in review["unknowns"]:
        lines.extend([item["area"], item["question"], "Next evidence: " + item["next_evidence"], ""])
    lines.append("PROPOSED ARCHITECTURE")
    for stage in review["architecture"]:
        lines.extend([stage["stage"], "  Input: " + stage["input"], "  Output: " + stage["output"]])
    lines.extend(["Cache identity: " + "; ".join(review["cache_identity"]), "", "NEXT MILESTONE (proposed, not executed)"])
    for task in review["next_milestone"]:
        lines.extend(["", f"{task['id']}  {task['priority']}  {task['title']}", task["work"],
                      "Exit checks: " + task["exit_checks"], "Motivating evidence: " + ", ".join(task["evidence_refs"])])
    lines.extend(["", "EVIDENCE FILES (SHA-256 at evidence revision)"])
    for file in review["evidence_files"]:
        lines.append(f"{file['sha256']}  {file['path']}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    review = build()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "review.json").write_text(json.dumps(review, ensure_ascii=False, indent=2) + "\n")
    (OUT / "review.txt").write_text(plain_text(review))
    print(f"Built {len(review['experiments'])} evidence entries and {len(review['adversarial_probes'])} exploratory audit probes.")
