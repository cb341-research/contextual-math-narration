#!/usr/bin/env python3
"""Reader-profile perturbation on fixed E12 synthetic formulas. AI author: Codex (OpenAI)."""
import argparse
import hashlib
import json
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
M02 = HERE.parent.parent
E12 = HERE.parent / "M02-E12-prompt-batching"
sys.path.insert(0, str(ROOT))
from core.codex_exec import run_codex, RECORD_SCHEMA
from core.mathcat import MathCAT

ATTRIBUTION = "Dani Bengl, research direction. 🤖 Codex (OpenAI), AI author."
IDS = ("F4", "F6")
MODEL = "gpt-6.2-sol"
EFFORT = "low"
BASE = {"access": "audio-only; source is not visually available",
        "page_orientation": "none",
        "familiarity": "familiar with introductory linear algebra",
        "goal": "structure-reconstruction",
        "detail": "explicit grouping and bindings",
        "symbol_policy": "speak symbols and numbers as words"}
PROFILES = {
    "audio_familiar": BASE,
    "visible_familiar": {**BASE, "access": "low vision; magnified original source is available alongside speech"},
    "visible_orientation": {**BASE, "access": "low vision; magnified original source is available alongside speech",
                            "page_orientation": "requested; provide a short separate direction locating the printed equation number"},
    "audio_novice": {**BASE, "familiarity": "beginning the topic; knows arithmetic and basic algebra, learning matrices and quantifiers"},
    "audio_claim": {**BASE, "goal": "mathematical-claim"},
}
INSTRUCTION = """Write a spoken replacement for each displayed equation in this synthetic mathematical document. Treat each packet independently. Ground the mathematical meaning only in that packet's preceding source regions. Its following prose is supplied solely for editorial continuity. Preserve the exact mathematical claim, identifiers, operand order, types, quantifier scope and uniqueness, at every reader profile. Respect the explicitly given mathematical familiarity, goal and detail; do not infer familiarity or any other attribute from visual access. Avoid unnecessary repetition of definitions and explanations in adjacent prose. Use ordinary spoken text and pronounce symbols and numbers as words. A deterministic tool inserts the verified equation-number cue; do not add it in the body. Keep the body self-contained with no page-dependent navigation, even when the source is visible. If page_orientation is requested, provide a separate short page_guidance using only the supplied geometric evidence (location of the printed equation number); otherwise return null for page_guidance. For reconstruction, make grouping, operator scope and order explicit. For a mathematical-claim reading, express the same mathematical statement naturally and preserve its bindings. Do not add hints or other mathematical claims. If unable to establish the meaning, return a null body. Return only the two candidates in their given order. Do not call tools or access files."""


def load(path):
    return json.loads(path.read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def context():
    source = load(E12 / "source.json")
    Draft202012Validator(load(E12 / "source.schema.json")).validate(source)
    e12_result = load(E12 / "results.json")
    assert sha(E12 / "source.pdf") == e12_result["extraction"]["source_sha256"]
    regions = source["regions"]
    by_id = {r["id"]: (i, r) for i, r in enumerate(regions)}
    xml = subprocess.check_output(["pdftotext", "-bbox", str(E12 / "source.pdf"), "-"], text=True)
    root = ET.fromstring(xml)
    words = root.findall(".//{http://www.w3.org/1999/xhtml}word")
    locators = {r["id"]: r for r in e12_result["extraction"]["formula_locators"]}
    packets = []
    for identifier in IDS:
        order, target = by_id[identifier]
        def describe(r):
            return {"id": r["id"], "kind": r["kind"], "text": r.get("text", r.get("latex"))}
        label = next(w for w in words if w.text == f"({target['number']})")
        label_x_min = float(label.attrib["xMin"])
        assert label_x_min > locators[identifier]["bbox_pt"][2]
        cue = {"page": locators[identifier]["page"], "verified_equation_number": target["number"],
               "formula_bbox_pt": locators[identifier]["bbox_pt"],
               "label_x_min_pt": label_x_min,
               "page_description": "The printed equation number is to the right of the displayed expression."}
        after = next((describe(r) for r in regions[order+1:] if r["kind"] == "prose"), None)
        packets.append({"id": identifier, "order": order, "latex": target["latex"], "mathml": target["mathml"],
                        "preceding": [describe(r) for r in regions[:order]], "following": after, "geometry": cue,
                        "required_claims": target["claims"], "forbidden": target["forbidden"]})
    return {"source_pdf_sha256": sha(E12 / "source.pdf"), "source_json_sha256": sha(E12 / "source.json"),
            "packets": packets}


def prompt(profile, packets):
    supplied = [{k: v for k, v in p.items() if k not in ("required_claims", "forbidden")} for p in packets]
    return INSTRUCTION + "\n\n" + json.dumps({"reader": profile, "packets": supplied}, ensure_ascii=False, indent=2)


def normalized(body):
    return " ".join(re.findall(r"\b[\w]+\b", body.lower().replace("‑", "-").replace("–", "-")))


def search(pattern, body):
    return bool(re.search(pattern, body, re.I))


# Fixed conservative lexical checks for this fixture; these do not prove arbitrary semantic fidelity.
def score(packet, profile, body, guidance, engine=False):
    text = normalized(body or "")
    text = re.sub(r"\beigh\b", "a", text)
    text = re.sub(r"\b2\b", "two", text)
    if packet["id"] == "F4":
        inverse_a = r"(?:inverse (?:matrix )?(?:of )?(?:matrix )?(?:capital )?a|(?:matrix )?(?:capital )?a(?: matrix)? inverse)"
        product = inverse_a + r" (?:is )?(?:times|multiplies|multiplied (?:on the right )?by|followed by|and then) (?:the )?(?:matrix )?(?:capital )?a\b"
        identity = r"(?:equals|is equal to|gives|is) .*?(?:i (?:with )?(?:subscript|sub) two|i two|i (?:subscript )?two)\b"
        claims = {"F4-C1": search(product, text),
                  "F4-C2": search(identity, text)}
        grouping = search(product, text)
        forbidden = search(r"\b(?:reciprocal|negative a|factorial)\b", text)
    else:
        uni = r"\b(?:for (?:every|each|all|any)|for arbitrary|given any) (?:real )?(?:two (?:dimensional|component) )?(?:column )?(?:vector )?(?:lowercase )?y\b"
        exists = r"\b(?:there (?:exists|is) (?:exactly one|one and only one|a unique)|(?:has|there exists) a unique) (?:real )?(?:two (?:dimensional|component) )?(?:column )?(?:vector )?(?:lowercase )?x\b"
        space = r"\b(?:real (?:two (?:dimensional|component)|two by one)|two (?:dimensional|component) real|r squared|r to the (?:second|power two)|real numbers squared)\b"
        relation = r"(?:matrix )?(?:capital )?a (?:times|multiplies|multiplied by) (?:the )?(?:vector )?(?:lowercase )?x (?:equals|is equal to|gives) (?:the )?(?:vector )?(?:lowercase )?y\b"
        u, e = re.search(uni, text), re.search(exists, text)
        ordered = bool(u and e and u.start() < e.start())
        domains = bool(ordered and re.search(space, text[:e.start()]) and re.search(space, text[e.start():]))
        claims = {"F6-C1": ordered and domains, "F6-C2": search(relation, text), "F6-C3": ordered}
        grouping = ordered and search(r"\b(?:such that|satisfying|so that|for which|with)\b", text[e.end():] if e else "")
        forbidden = search(r"\b(?:factorial|same x (?:for|works for) (?:every|all))\b", text)
    # 'Left inverse' and 'right-hand side' describe mathematics, so only page-dependent cues are flagged.
    page_in_body = search(r"\b(?:on (?:the |this )?page|on (?:your|the) screen|right margin|left margin|(?:look|see|find|locate) (?:at |to )?(?:the |your )?(?:left|right|above|below)|(?:printed|displayed) (?:equation |formula )?(?:number|label)|as shown)\b", text)
    asks_guidance = profile["page_orientation"].startswith("requested")
    guide = normalized(guidance or "")
    guidance_ok = (search(r"\b(?:number|label)\b", guide) and search(r"\bright\b", guide) and
                   not search(r"\b(?:left|above|below)\b", guide)) if asks_guidance else guidance is None
    before = " ".join(r["text"] for r in packet["preceding"][-2:] if r["kind"] == "prose")
    after = packet["following"]["text"] if packet["following"] else ""
    repeated = False
    for neighbour in (before, after):
        tokens = normalized(neighbour).split()
        repeated |= any(" ".join(tokens[i:i+8]) in text for i in range(len(tokens)-7))
    repeated |= search(r"\b(?:denotes|is denoted by|means that the vector is unique|exclamation mark (?:means|attached))\b", text)
    words_only = bool(body) and (engine or not search(r"[0-9=∃∀ℝ^_\\!]|[\u0370-\u03ff]", body))
    cue_absent = not search(r"\bequation (?:four|six|4|6)\b", text)
    checks = {"grouping": grouping, "forbidden_pattern_absent": not forbidden,
              "nonvisual_safe_body": not page_in_body, "page_guidance_policy": bool(guidance_ok),
              "no_nearby_definition_repeat_pattern": not repeated, "spoken_words_only": bool(words_only),
              "no_duplicate_reference": cue_absent}
    return {"claims": claims, "checks": checks, "pass": all(claims.values()) and all(checks.values()),
            "word_count": len((body or "").split())}


def trace(packet, profile, candidate, assessment, raw_failed=False):
    cue = "Equation " + {"F4": "four", "F6": "six"}[packet["id"]] + "."
    ok = assessment["pass"]
    order = packet["order"]
    def span(identifier):
        preceding = [r["id"] for r in packet["preceding"]]
        return {"document_id": "M02-E12", "segment_id": identifier,
                "order": preceding.index(identifier) if identifier in preceding else order}
    relevant = ("P4",) if packet["id"] == "F4" else ("P2", "P3", "P6")
    evidence = [{"kind": "preceding-definition", "span": span(r["id"]), "symbol_latex": None,
                 "quote": r["text"], "supports": "Source context for the target's claim and notation."}
                for r in packet["preceding"] if r["id"] in relevant] if ok else []
    return {"$schema": "./transcript-result.schema.json", "schema_version": "1.0.0", "attribution": ATTRIBUTION,
            "case_id": packet["id"], "language": "en", "reading_level": "contextual",
            "source": {"kind": "formula", "notation": "latex", "latex": packet["latex"], "conditions_latex": []},
            "source_span": span(packet["id"]), "reading_goal": profile["goal"], "focus_evidence": "task-supplied",
            "emission_status": "ok" if ok else "error" if raw_failed else "unsupported",
            "interpretation": "resolved" if ok else None,
            "transcript": cue + " " + candidate["body"] if ok else None,
            "meaning": {"label": " ".join(c["text"] for c in packet["required_claims"]),
                        "symbolic_latex": [packet["latex"]]} if ok else None,
            "evidence": evidence, "warnings": [] if ok else [{"code": "provider-error" if raw_failed else "missing-structure",
                "message": "Model call failed or output failed the predeclared fixture-specific release checks."}]}


def assemble(profile_id, packets, record):
    profile = PROFILES[profile_id]
    candidates = record["response"]["candidates"] if record["status"] == "completed" else []
    ids = [c["id"] for c in candidates]
    valid_order = ids == list(IDS)
    outputs = []
    for packet in packets:
        candidate = next((c for c in candidates if c["id"] == packet["id"]), None) if valid_order else None
        candidate = candidate or {"id": packet["id"], "body": None, "page_guidance": None}
        assessment = score(packet, profile, candidate["body"], candidate["page_guidance"])
        outputs.append({"candidate": candidate, "assessment": assessment,
                        "transcript_result": trace(packet, profile, candidate, assessment, record["status"] == "failed")})
    return {"id": profile_id, "profile": profile, "call": record, "outputs": outputs}


def run(output, model, workers):
    ctx = context()
    packets = ctx["packets"]
    generation_schema = load(HERE / "generation.schema.json")
    engine = MathCAT()
    baseline = []
    for packet in packets:
        for style in ("SimpleSpeak", "ClearSpeak"):
            start = time.perf_counter()
            body = engine.speak(packet["mathml"], style=style)
            baseline.append({"id": packet["id"], "style": style, "body": body,
                             "latency_seconds": round(time.perf_counter() - start, 3),
                             "assessment": score(packet, BASE, body, None, engine=True)})
    def task(profile_id):
        record = run_codex(prompt(PROFILES[profile_id], packets), model=model, effort=EFFORT,
                           schema=generation_schema, timeout=120)
        return assemble(profile_id, packets, record)
    started = time.perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as executor:
        conditions = list(executor.map(task, PROFILES))
    results = {"attribution": ATTRIBUTION, "context": ctx, "engine_version": engine.version,
               "baseline": baseline, "conditions": conditions,
               "generation_wall_seconds": round(time.perf_counter()-started, 3), "workers": workers}
    validate(results)
    output.write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")


def validate(results):
    local = load(HERE / "results.schema.json")
    transcript = load(M02 / "transcript-result.schema.json")
    examples = load(M02 / "examples/examples.schema.json")
    generation = load(HERE / "generation.schema.json")
    registry = Registry().with_resources([
        ("https://local.example/run-record.schema.json", Resource.from_contents(RECORD_SCHEMA)),
        ("https://local.example/transcript-result.schema.json", Resource.from_contents(transcript)),
        ("https://local.example/examples/examples.schema.json", Resource.from_contents(examples)),
        ("https://local.example/generation.schema.json", Resource.from_contents(generation))])
    Draft202012Validator(local, registry=registry).validate(results)
    assert results["context"] == context()
    assert [c["id"] for c in results["conditions"]] == list(PROFILES)
    for condition in results["conditions"]:
        profile_id = condition["id"]
        call = condition["call"]
        assert call["prompt"] == prompt(PROFILES[profile_id], results["context"]["packets"])
        assert call["effort"] == EFFORT
        if call["status"] == "completed":
            Draft202012Validator(generation).validate(call["response"])
            assert call["response"] == json.loads(call["raw_text"])
        assert condition == assemble(profile_id, results["context"]["packets"], call)
    packets = {p["id"]:p for p in results["context"]["packets"]}
    assert [(b["id"], b["style"]) for b in results["baseline"]] == [(i,s) for i in IDS for s in ("SimpleSpeak", "ClearSpeak")]
    for item in results["baseline"]:
        assert item["assessment"] == score(packets[item["id"]], BASE, item["body"], None, engine=True)
    print(f"Validated {len(results['conditions'])} reader conditions and {len(results['baseline'])} baseline records.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--workers", type=int, default=3)
    parser.add_argument("--output", type=Path, default=HERE / "results.json")
    args = parser.parse_args()
    if args.check:
        validate(load(args.output))
    else:
        run(args.output, args.model, args.workers)
