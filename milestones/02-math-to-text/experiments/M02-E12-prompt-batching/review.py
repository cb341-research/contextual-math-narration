#!/usr/bin/env python3
"""Assess masked candidates, automatically select a supported reading, and substitute it.
AI author: Codex (OpenAI)."""
import argparse
import json
import re
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from random import Random
from pathlib import Path

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

import run as exp

HERE = exp.HERE
PREFERENCE = ["xml-retrieved","xml-shared","xml-batch","xml-single","flat-batch","xml-mathcat"]
CONDITIONS = ["flat-batch","xml-batch","xml-retrieved","xml-shared","xml-mathcat","xml-single","whole-document","mathcat-only"]


def parse_whole(raw):
    found = {}
    for paragraph in re.split(r"\n\s*\n",raw or ""):
        match = re.match(r"^\s*Equation\s+(one|two|three|four|five|six|[1-6])\s*[.:,]?\s*(.*)",paragraph,re.I|re.S)
        if match:
            n = int(match[1]) if match[1].isdigit() else exp.NUMBERS.index(match[1].lower())
            found[f"F{n}"] = match[2].strip()
    return found


def check_body(body):
    errors = []
    if not body:
        return ["Missing body"]
    if re.search(r"[0-9=+*/<>|\\]|[∀∃∈ℝμδ]",body):
        errors.append("Unexpanded mathematical symbols or digits")
    if re.match(r"^\s*equation\s+(one|two|three|four|five|six)\b",body,re.I):
        errors.append("Model supplied the tool-owned equation cue")
    if re.search(r"\b(look at|on the page|above the equation|below the equation)\b",body,re.I):
        errors.append("Page-relative direction for audio-only output")
    return errors


def candidates(report):
    packets = {p["target"]["id"]:p for p in report["packets"]}
    records = {}
    for g in report["generation"]:
        condition, run = g["condition"], g["run"]
        if condition == "whole-document":
            bodies = parse_whole(run["raw_text"])
            for target in g["target_ids"]:
                body = bodies.get(target)
                errors = check_body(body)
                records[(condition,target)] = {"body":body,"mechanical_status":"valid" if not errors else "invalid",
                                               "errors":errors,"claims":[],"purpose_hypothesis":None}
            continue
        response = run["response"] if run["status"] == "completed" else None
        candidates_by_id = {r["id"]:r for r in (response or {}).get("transcripts",[])}
        duplicate_ids = len(candidates_by_id) != len((response or {}).get("transcripts", []))
        extra_ids = set(candidates_by_id)-set(g["target_ids"])
        for target in g["target_ids"]:
            item = candidates_by_id.get(target)
            if item is None:
                records[(condition,target)] = {"body":None,"mechanical_status":"invalid",
                    "errors":["Missing target or failed model output"],"claims":[],"purpose_hypothesis":None}
                continue
            p = packets[target]
            permitted = {r["id"]:r["text"] for r in p["preceding"] if
                         condition != "xml-retrieved" or r["id"] in p["retrieval"]["scope_index"]}
            errors = check_body(item["body"])
            if duplicate_ids or extra_ids:
                errors.append("Duplicate or unexpected target IDs")
            for claim in item["claims"]:
                if claim["region_id"] not in permitted or not claim["quote"] or claim["quote"] not in permitted.get(claim["region_id"],""):
                    errors.append("Unverifiable preceding quote: "+claim["region_id"])
            if item["purpose_hypothesis"] is not None and item["purpose_evidence"] not in permitted:
                errors.append("Purpose hypothesis lacks preceding source ID")
            status = "withhold" if item["status"] == "withhold" else ("invalid" if errors else "valid")
            records[(condition,target)] = {"body":item["body"],"mechanical_status":status,"errors":errors,
                "claims":item["claims"],"purpose_hypothesis":item["purpose_hypothesis"]}
    for target, body in report["mathcat"].items():
        records[("mathcat-only",target)] = {"body":body,"mechanical_status":"baseline",
            "errors":[],"claims":[],"purpose_hypothesis":None}
    ordered = [(condition,target,records.get((condition,target),{"body":None,"mechanical_status":"invalid",
                "errors":["Missing generation record"],"claims":[],"purpose_hypothesis":None}))
               for condition in CONDITIONS for target in packets]
    Random(20261230).shuffle(ordered)
    return [{"id":f"C{i:02d}","condition":condition,"target":target,**data}
            for i,(condition,target,data) in enumerate(ordered,1)]


def review_prompt(group, report, doc):
    source = {r["id"]:r for r in doc["regions"] if r["kind"]=="formula"}
    packets = {p["target"]["id"]:p for p in report["packets"]}
    target_ids = list(dict.fromkeys(c["target"] for c in group))
    rubric = []
    for target in target_ids:
        p = packets[target]
        rubric.append({"target":p["target"],"preceding":p["preceding"],"editorial":p["editorial"],
                       "required_claims":source[target]["claims"],"forbidden":source[target]["forbidden"]})
    return exp.REVIEW+"\n\n"+exp.dump({"rubrics":rubric,"candidates":[
        {"candidate_id":c["id"],"target_id":c["target"],"body":c["body"]} for c in group]})


def review_batch(group, report, doc, model):
    record = exp.run_codex(review_prompt(group,report,doc),model=model,effort="high",schema=exp.schema("review.schema.json"))
    return {"candidate_ids":[c["id"] for c in group],"run":record}


def verified_reviews(report, doc):
    """Keep failed/missing semantic reviews withheld rather than trusting partial output."""
    gold = {r["id"]:{c["id"] for c in r["claims"]} for r in doc["regions"] if r["kind"]=="formula"}
    candidate_map = {c["id"]:c for c in report["candidates"]}
    verdicts = {}
    for batch in report["reviews"]:
        run = batch["run"]
        if run["status"] != "completed":
            continue
        rows = run["response"]["reviews"]
        row_ids = [r["candidate_id"] for r in rows]
        if len(row_ids) != len(set(row_ids)) or set(row_ids) != set(batch["candidate_ids"]):
            continue
        for row in rows:
            if row["candidate_id"] not in candidate_map:
                continue
            expected = gold[candidate_map[row["candidate_id"]]["target"]]
            claim_ids = [r["id"] for r in row["claims"]]
            if len(claim_ids) != len(set(claim_ids)) or set(claim_ids) != expected:
                continue
            verdicts[row["candidate_id"]] = row
    return verdicts


def choose(report, doc):
    verdicts = verified_reviews(report,doc)
    candidates_by_key = {(c["condition"],c["target"]):c for c in report["candidates"]}
    selections = []
    for source in doc["regions"]:
        if source["kind"] != "formula":
            continue
        chosen = None
        for condition in PREFERENCE:
            c = candidates_by_key.get((condition,source["id"]))
            if not c or c["mechanical_status"] != "valid":
                continue
            review = verdicts.get(c["id"])
            if review and review["decision"] == "pass" and not review["invented"] and all(x["status"]=="preserved" for x in review["claims"]):
                chosen = c
                break
        if chosen is None:
            selections.append({"target":source["id"],"candidate_id":None,"condition":None,"status":"withheld","body":None})
        else:
            selections.append({"target":source["id"],"candidate_id":chosen["id"],"condition":chosen["condition"],
                               "status":"accepted","body":chosen["body"]})
    return selections


def synthesize(doc,selections):
    selected = {s["target"]:s for s in selections}
    paragraphs = [doc["title"],"AI author: Codex (OpenAI)."]
    for r in doc["regions"]:
        if r["kind"] != "formula":
            paragraphs.append(r["text"])
            continue
        target = selected[r["id"]]
        cue = "Equation "+exp.NUMBERS[r["number"]]+". "
        paragraphs.append(cue+(target["body"] if target["status"]=="accepted" else "A faithful transcript could not be verified for this expression."))
    return "\n\n".join(paragraphs)+"\n"


def metrics(report,doc):
    reviewed = verified_reviews(report,doc)
    total = sum(len(r["claims"]) for r in doc["regions"] if r["kind"]=="formula")
    values = {}
    for condition in CONDITIONS:
        candidates = [c for c in report["candidates"] if c["condition"]==condition]
        counts = {k:0 for k in ("preserved","omitted","distorted","unresolved")}
        pass_count=0
        for c in candidates:
            row=reviewed.get(c["id"])
            if row:
                for claim in row["claims"]:
                    counts[claim["status"]]+=1
                if row["decision"]=="pass" and not row["invented"] and all(x["status"]=="preserved" for x in row["claims"]):
                    pass_count+=1
        values[condition]={"reviewed_targets":sum(c["id"] in reviewed for c in candidates),
                           "total_claims":total,**counts,"pass_targets":pass_count,
                           "mechanically_valid":sum(c["mechanical_status"]=="valid" for c in candidates),
                           "invented_assertions":sum(len(reviewed[c["id"]]["invented"]) for c in candidates if c["id"] in reviewed)}
    return values


def export(report,doc,path):
    selections=report["selection"]
    (path.parent/"clean.txt").write_text(report["clean_text"])
    selected={s["target"]:s for s in selections}
    lines=["# Formula replacement diff","", "🤖 Codex (OpenAI), AI author. Verified formula-body selection; source prose is preserved in clean.txt.",""]
    for r in doc["regions"]:
        if r["kind"]!="formula":
            continue
        s=selected[r["id"]]
        lines.extend([f"## Equation {r['number']}","",f"− Source: `{r['latex']}`","",
                      f"+ {s['body'] or 'Withheld: no candidate passed automatic review.'}","",
                      f"Selection: {s['condition'] or 'withheld'}",""])
    (path.parent/"diff.md").write_text("\n".join(lines))


def mark(report, output_dir=HERE):
    locators=report["extraction"]["formula_locators"]
    with tempfile.TemporaryDirectory(prefix="e12-marker-") as path:
        temp=Path(path)
        marker_input=temp/"locators.json"
        marker_input.write_text(exp.dump({"blocks":[{"id":l["id"],"locator":l} for l in locators]}))
        marker=HERE.parent/"M02-E06-reader-aware-pipeline/mark.swift"
        subprocess.run(["swift","-module-cache-path",path,str(marker),str(marker_input),str(HERE/"source.pdf"),
                        str(output_dir/"highlight.pdf")],check=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results",type=Path,default=HERE/"results.json")
    parser.add_argument("--model",default=exp.MODEL)
    parser.add_argument("--workers",type=int,default=3)
    parser.add_argument("--export",action="store_true")
    args=parser.parse_args()
    doc=exp.load_source()
    report=json.loads(args.results.read_text())
    assert report["extraction"]==exp.extract(doc)
    if args.export:
        assert report["candidates"]==candidates(report)
        assert report["selection"]==choose(report,doc)
        assert report["clean_text"]==synthesize(doc,report["selection"])
        export(report,doc,args.results)
        mark(report,args.results.parent)
        return
    if report["reviews"]:
        raise SystemExit("Recorded reviews already exist; retain them.")
    started=time.perf_counter()
    report["candidates"]=candidates(report)
    args.results.write_text(exp.dump(report))
    groups=[report["candidates"][i:i+12] for i in range(0,len(report["candidates"]),12)]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures={pool.submit(review_batch,group,report,doc,args.model):i for i,group in enumerate(groups)}
        ordered={}
        for f in as_completed(futures):
            record=f.result()
            ordered[futures[f]]=record
            report["reviews"]=[ordered[i] for i in sorted(ordered)]
            args.results.write_text(exp.dump(report))
            print("Review",record["candidate_ids"],record["run"]["status"],record["run"]["latency_seconds"],flush=True)
    report["selection"]=choose(report,doc)
    report["clean_text"]=synthesize(doc,report["selection"])
    report["metrics"]=metrics(report,doc)
    args.results.write_text(exp.dump(report))
    export(report,doc,args.results)
    mark(report,args.results.parent)
    report["review_phase_wall_seconds"]=round(time.perf_counter()-started,3)
    args.results.write_text(exp.dump(report))
    print(exp.dump(report["metrics"]))


if __name__=="__main__":
    main()
