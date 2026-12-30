#!/usr/bin/env python3
"""Controlled prompt formatting, retrieval and batching; actual formula substitution.
AI author: Codex (OpenAI). Uses shared model-call records."""
import argparse
import hashlib
import json
import math
import re
import subprocess
import sys
import tempfile
import time
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from random import Random

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
from core.codex_exec import run_codex, RECORD_SCHEMA
from core.mathcat import MathCAT

NS = {"p": "http://www.w3.org/1999/xhtml"}
MODEL = "gpt-6.2-sol"
NUMBERS = ["zero", "one", "two", "three", "four", "five", "six"]
PROFILE = {"delivery": "audio-only", "visual_access": "none", "familiarity": "first linear algebra course",
           "goal": "understand and reconstruct the mathematical claims in a continuous reading",
           "detail": "concise", "symbol_policy": "speak symbols and numbers as words", "boundary_cue": "tool_generated"}
INSTRUCTION = """Produce one candidate per target equation for insertion into the original continuous prose. For every target, use ONLY its own ordered preceding source regions to ground mathematical meaning. Following text is editorial context only. If multiple targets arrive together, treat each as a fresh independent request: no cross-target grounding, even if another packet contains more or later evidence. A shared region catalogue is addressable only through the supplied per-target permitted IDs. Preserve each necessary binding, type, operation, grouping, scope, quantifier and mathematical claim. Infer possible writer purpose as a hypothesis only. Extract relevant typed statements with exact preceding-region quotations; distinguish source-stated, derived and unresolved claims. Avoid repeating nearby definitions unnecessarily, but do not drop a variable binding or the content of the displayed formula. The tool adds the verified equation reference, so return the spoken body only, with numbers and symbols verbalized. Withhold if meaning cannot be established. Any engine speech included is an untrusted structural baseline; preceding definitions take priority. Return the requested structured response for all targets in their given order. Do not call tools or access files."""
REVIEW = """Review candidate replacements for source mathematical fidelity as continuous insertions, independently of how candidates were generated. The provided predeclared claim list defines the required contents; consider preceding prose for active types and hypotheses, but the replacement must still express the target's asserted relation and symbol bindings. Earlier evidence only grounds meaning; following prose is editorial context. Mark preserved, omitted, distorted or unresolved for every claim ID, explain briefly, and flag invented mathematical assertions. A withheld or missing body cannot pass. A structural speech baseline may use digits and phonetic letter spellings; judge semantic fidelity, not style. Do not conflate a derived statement with source-stated evidence. Return pass only if all required claims are preserved and no mathematical assertion is invented. Candidate IDs are opaque; do not infer a provider. Do not use tools or files."""


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def schema(name):
    s = json.loads((HERE/name).read_text())
    Draft202012Validator.check_schema(s)
    return s


def norm(text):
    text = text.replace("\u00ad ", "").replace("\u00ad", "")
    return re.sub(r"(?<=\w)-\s+(?=\w)", "-", " ".join(text.split()))


def load_source():
    doc = json.loads((HERE/"source.json").read_text())
    Draft202012Validator(schema("source.schema.json")).validate(doc)
    known = set()
    count = 0
    for region in doc["regions"]:
        assert region["id"] not in known
        if region["kind"] == "formula":
            count += 1
            assert region["number"] == count
            assert set(region["required_regions"]) <= known
            assert all(c["id"].startswith(region["id"]+"-") for c in region["claims"])
        known.add(region["id"])
    return doc


def extract(doc):
    """Locate numbered displays with PDF geometry; verify prose against authored source.
    Formula LaTeX and MathML are supplied by the known source, not reconstructed from PDF."""
    xml = subprocess.check_output(["pdftotext", "-bbox-layout", str(HERE/"source.pdf"), "-"], text=True)
    pages = ET.fromstring(xml).findall(".//p:page", NS)
    found = {}
    prose_blocks = []
    for page_number, page in enumerate(pages, 1):
        blocks = []
        for node in page.findall(".//p:block", NS):
            bounds = [float(node.attrib[k]) for k in ("xMin","yMin","xMax","yMax")]
            text = " ".join(w.text or "" for w in node.findall(".//p:word", NS))
            blocks.append({"bbox_pt": bounds, "text": norm(text), "page": page_number,
                           "page_height_pt": float(page.attrib["height"])})
        labels = [b for b in blocks if re.fullmatch(r"\([1-9][0-9]*\)",b["text"])]
        used = set()
        for label in labels:
            number = int(label["text"][1:-1])
            y = (label["bbox_pt"][1]+label["bbox_pt"][3])/2
            matches = [b for b in blocks if b is not label and
                       b["bbox_pt"][2] < label["bbox_pt"][0]-2 and
                       abs((b["bbox_pt"][1]+b["bbox_pt"][3])/2-y) <= 12]
            assert matches and number not in found
            matches.sort(key=lambda b: b["bbox_pt"][0])
            coords = [min(b["bbox_pt"][0] for b in matches), min(b["bbox_pt"][1] for b in matches),
                      max(b["bbox_pt"][2] for b in matches), max(b["bbox_pt"][3] for b in matches)]
            found[number] = {"id": f"F{number}", "page": page_number,
                             "page_height_pt": float(page.attrib["height"]),
                             "bbox_pt": coords, "pdf_text": " ".join(b["text"] for b in matches)}
            used.update(id(b) for b in matches+[label])
        for block in blocks:
            if id(block) in used or block["text"].isdigit() or block["text"] in (doc["title"], "AI author: Codex (OpenAI)"):
                continue
            prose_blocks.append(block)
    observed = norm(" ".join(b["text"] for b in sorted(prose_blocks,key=lambda b:(b["page"],b["bbox_pt"][1]))))
    expected = norm(" ".join(r["text"] for r in doc["regions"] if r["kind"] != "formula"))
    assert observed == expected, (observed, expected)
    assert set(found) == {r["number"] for r in doc["regions"] if r["kind"] == "formula"}
    return {"source_sha256": digest(HERE/"source.pdf"), "pages": len(pages),
            "prose_verified": True, "formula_locators": list(found[k] for k in sorted(found)),
            "structure_provenance": "authored structured source; formula bounds and visible prose verified from PDF"}


def text_region(region):
    return {"id":region["id"],"kind":region["kind"],"scope":region["scope"],
            "text": region["text"] if region["kind"] != "formula" else region["latex"]}


def tokens(text):
    stop = set("the a an to and of in by from is as this that for with on are be it gives following".split())
    return [x for x in re.findall(r"[a-zA-Z0-9]+",text.lower()) if x not in stop]


def bm25(regions, query, k=3):
    """Small standard BM25 retrieval over actual ordered source regions."""
    tokenized = [tokens(r["text"]) for r in regions]
    n = len(regions)
    if not n:
        return []
    average = sum(map(len,tokenized))/n or 1
    counts = Counter(t for words in tokenized for t in set(words))
    scores = []
    for region, words in zip(regions,tokenized):
        freq = Counter(words)
        score = 0
        for token in set(tokens(query)):
            f = freq[token]
            if f:
                idf = math.log(1+(n-counts[token]+0.5)/(counts[token]+0.5))
                score += idf*(f*2.2)/(f+1.2*(0.25+0.75*len(words)/average))
        scores.append((score,region))
    return [r["id"] for _,r in sorted(scores,key=lambda pair:pair[0],reverse=True)[:k]]


def retrieval(prefix, target, before):
    query = target["latex"] + " " + before["text"]
    ranked = bm25(prefix, query)
    # Recency is compulsory; otherwise lexical retrieval alone can lose the
    # immediate antecedent. Scope labels come from the authored source.
    vanilla = set(ranked + [before["id"]])
    current = [r for r in prefix if r["scope"] == target["scope"]]
    selected = {before["id"]}
    declarations = re.compile(r"\b(?:denote[s]?|denoted|let|from now on|invertible|quantifier)\b",re.I)
    selected.update(r["id"] for r in current if r["kind"] == "prose" and declarations.search(r["text"]))
    selected.update(r["id"] for r in current if r["kind"] == "heading")
    selected.update(bm25(current, query, 2))
    for match in re.finditer(r"\bequation (one|two|three|four|five|six)\b", before["text"],re.I):
        selected.add("F"+str(NUMBERS.index(match[1].lower())))
    earlier_formulas = [r["id"] for r in current if r["kind"] == "formula"]
    if earlier_formulas:
        selected.add(earlier_formulas[-1])
    return {"bm25": [r["id"] for r in prefix if r["id"] in vanilla],
            "scope_index": [r["id"] for r in prefix if r["id"] in selected]}


def packets(doc, located):
    by_id = {r["id"]:r for r in located["formula_locators"]}
    regs = doc["regions"]
    result = []
    for index,target in enumerate(regs):
        if target["kind"] != "formula":
            continue
        prefix = [text_region(r) for r in regs[:index]]
        before = next(r for r in reversed(prefix) if r["kind"] == "prose")
        after = next((text_region(r) for r in regs[index+1:] if r["kind"] == "prose"), None)
        ids = retrieval(prefix,target,before)
        result.append({"target": {"id":target["id"],"scope":target["scope"],"source_label":f"Equation {target['number']}",
                                  "latex":target["latex"],"pdf_text":by_id[target["id"]]["pdf_text"]},
                       "preceding":prefix,"editorial":{"before":before,"after":after},
                       "reader":PROFILE,"retrieval":ids})
    return result


def xml_encode(name, value):
    def insert(parent, key, item):
        child = ET.SubElement(parent, key)
        if isinstance(item, dict):
            for k,v in item.items():
                insert(child,k,v)
        elif isinstance(item,list):
            for v in item:
                insert(child,"item",v)
        elif item is None:
            child.set("missing","true")
        else:
            child.text = str(item)
    root = ET.Element(name)
    for key,item in value.items():
        insert(root,key,item)
    return ET.tostring(root,encoding="unicode")


def flat_encode(items):
    sections = []
    for p in items:
        t = p["target"]
        lines = [f"Target {t['id']}, source label {t['source_label']}, scope {t['scope']}.",
                 f"Author-source formula: {t['latex']}. PDF extraction: {t['pdf_text']}.",
                 "The preceding source text, in order:"]
        lines += [f"{r['id']} ({r['kind']}, scope {r['scope']}): {r['text']}" for r in p["preceding"]]
        lines += ["Neighboring prose for editorial fit only:",
                  "Before: "+dump(p["editorial"]["before"]).strip(),
                  "After: "+dump(p["editorial"]["after"]).strip(),
                  "Reader preference: "+", ".join(k+"="+v for k,v in p["reader"].items())]
        sections.append("\n".join(lines))
    return "\n\n".join(sections)


def stripped(p, retrieved=False, speech=None):
    value = {k:v for k,v in p.items() if k != "retrieval"}
    if retrieved:
        value["preceding"] = [r for r in p["preceding"] if r["id"] in p["retrieval"]["scope_index"]]
    if speech is not None:
        value["engine_speech"] = speech
    return value


def shared_xml(items):
    catalog = {}
    refs = []
    for p in items:
        for region in p["preceding"]:
            catalog[region["id"]] = region
        refs.append({**{k:v for k,v in p.items() if k not in ("preceding","reader")},
                     "permitted_preceding_ids":[r["id"] for r in p["preceding"]]})
    return xml_encode("batch", {"region_catalog":list(catalog.values()),"reader":PROFILE,"targets":refs})


def whole_prompt():
    return """The attached rendered pages are the complete original synthetic mathematical document in order. Read the entire document in a single response. Produce continuous plain text for an audio-only learner in a first linear algebra course. Preserve title, authorship, prose, symbol bindings, conditions, quantifiers, mathematical types and all displayed relations in source order. Replace each numbered mathematical display with its own paragraph starting with its verified reference (Equation one., Equation two., etc.). Speak every mathematical symbol and number in words. Use earlier context for meaning and adjacent prose for editorial fit, without inventing explanations or duplicating definitions. Preserve subsection and paragraph order. Return only the complete readable plain text. Do not use tools."""


def prepare():
    doc = load_source()
    located = extract(doc)
    pkts = packets(doc,located)
    engine = MathCAT()
    raw = {}
    for region in doc["regions"]:
        if region["kind"] == "formula":
            raw[region["id"]] = engine.speak(region["mathml"], style="SimpleSpeak")
    retrieval_scores = {}
    for method in ("bm25","scope_index"):
        hits = total = 0
        per = []
        for p in pkts:
            region = next(r for r in doc["regions"] if r["id"] == p["target"]["id"])
            required = set(region["required_regions"])
            selected = set(p["retrieval"][method])
            hit = len(required & selected)
            hits += hit
            total += len(required)
            per.append({"id":region["id"],"hits":hit,"required":len(required),"selected":len(selected)})
        retrieval_scores[method] = {"hits":hits,"required":total,"per_target":per}
    return doc, located, pkts, raw, retrieval_scores


def make_jobs(pkts, raw):
    all_items = [stripped(p) for p in pkts]
    ids = [p["target"]["id"] for p in pkts]
    jobs = [
        {"condition":"flat-batch","ids":ids,"input":flat_encode(all_items)},
        {"condition":"xml-batch","ids":ids,"input":xml_encode("batch", {"targets":all_items})},
        {"condition":"xml-retrieved","ids":ids,"input":xml_encode("batch", {"targets":[stripped(p,True) for p in pkts]})},
        {"condition":"xml-shared","ids":ids,"input":shared_xml(all_items)},
        {"condition":"xml-mathcat","ids":ids,"input":xml_encode("batch", {"targets":[stripped(p,speech=raw[p["target"]["id"]]) for p in pkts]})}
    ]
    jobs += [{"condition":"xml-single","ids":[p["target"]["id"]],"input":xml_encode("batch",{"targets":[stripped(p)]})}
             for p in pkts]
    jobs.append({"condition":"whole-document","ids":ids,"input":None})
    return jobs


def invoke(job, model):
    start = time.perf_counter()
    if job["condition"] == "whole-document":
        with tempfile.TemporaryDirectory(prefix="e12-pages-") as temp:
            prefix = Path(temp)/"page"
            subprocess.run(["pdftoppm","-r","180","-png",str(HERE/"source.pdf"),str(prefix)],check=True)
            images = sorted(Path(temp).glob("page-*.png"),key=lambda p:int(p.stem.rsplit("-",1)[1]))
            record = run_codex(whole_prompt(),model=model,effort="low",images=images)
            hashes = [digest(p) for p in images]
    else:
        record = run_codex(INSTRUCTION+"\n\n"+job["input"],model=model,effort="low",schema=schema("generation.schema.json"))
        hashes = []
    return {"condition":job["condition"],"target_ids":job["ids"],"image_hashes":hashes,
            "elapsed_seconds":round(time.perf_counter()-start,3),"run":record}


def generate(path, model, workers):
    if path.exists():
        raise SystemExit("Use a fresh --output directory to preserve prior runs.")
    doc, located, pkts, raw, scores = prepare()
    result = {"attribution":"🤖 Codex (OpenAI), AI author; synthetic source and prewritten rubric",
              "extraction":located,"packets":pkts,"retrieval_scores":scores,"mathcat":raw,
              "generation":[],"candidates":[],"reviews":[],"selection":[],"clean_text":None,
              "generation_phase_wall_seconds":None,"review_phase_wall_seconds":None,"pipeline_wall_seconds":None}
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(dump(result))
    jobs = make_jobs(pkts,raw)
    started = time.perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures = {pool.submit(invoke,job,model):i for i,job in enumerate(jobs)}
        ordered = {}
        for f in as_completed(futures):
            record = f.result()
            ordered[futures[f]] = record
            result["generation"] = [ordered[i] for i in sorted(ordered)]
            path.write_text(dump(result))
            print(record["condition"],record["target_ids"],record["run"]["status"],record["run"]["latency_seconds"],flush=True)
    result["generation_phase_wall_seconds"] = round(time.perf_counter()-started,3)
    path.write_text(dump(result))
    print("Generation phase total wall seconds:", result["generation_phase_wall_seconds"])

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=HERE/"results.json")
    parser.add_argument("--model", default=MODEL)
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--prepare", action="store_true")
    args = parser.parse_args()
    if args.prepare:
        _, located, pkts, raw, scores = prepare()
        print(dump({"extraction":located,"retrieval":scores,"mathcat":raw}))
        return
    generate(args.output,args.model,args.workers)


if __name__ == "__main__":
    main()
