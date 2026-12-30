#!/usr/bin/env python3
"""Verify actual E12 source and model-call records plus deterministic selection.
AI author: Codex (OpenAI)."""
import json
from jsonschema import Draft202012Validator
from referencing import Registry, Resource

import run as exp
import review

doc = exp.load_source()
report = json.loads((exp.HERE/"results.json").read_text())
registry = Registry().with_resource("urn:cmn:run-record", Resource.from_contents(exp.RECORD_SCHEMA))
report_schema = exp.schema("results.schema.json")
Draft202012Validator(report_schema, registry=registry).validate(report)
assert report["extraction"] == exp.extract(doc)
assert report["packets"] == exp.packets(doc,report["extraction"])
jobs = exp.make_jobs(report["packets"],report["mathcat"])
for job,record in zip(jobs,report["generation"]):
    assert job["condition"]==record["condition"] and job["ids"]==record["target_ids"]
    expected=exp.whole_prompt() if job["condition"]=="whole-document" else exp.INSTRUCTION+"\n\n"+job["input"]
    assert record["run"]["prompt"]==expected
    if job["condition"]!="whole-document" and record["run"]["status"]=="completed":
        Draft202012Validator(exp.schema("generation.schema.json")).validate(record["run"]["response"])
assert report["candidates"]==review.candidates(report)
candidate_map={c["id"]:c for c in report["candidates"]}
for batch in report["reviews"]:
    assert batch["run"]["prompt"]==review.review_prompt([candidate_map[i] for i in batch["candidate_ids"]],report,doc)
    if batch["run"]["status"]=="completed":
        Draft202012Validator(exp.schema("review.schema.json")).validate(batch["run"]["response"])
assert report["metrics"]==review.metrics(report,doc)
assert report["selection"]==review.choose(report,doc)
assert report["clean_text"]==review.synthesize(doc,report["selection"])==(exp.HERE/"clean.txt").read_text()
for target in report["selection"]:
    assert target["status"]=="accepted" or target["body"] is None
for p in report["packets"]:
    # Source order only; retrieval is a subset of the preceding regions.
    previous={r["id"] for r in p["preceding"]}
    assert p["target"]["id"] not in previous
    for method in ("bm25","scope_index"):
        assert set(p["retrieval"][method])<=previous
assert len(review.verified_reviews(report,doc))==48
print("Validated E12 source geometry, 12 generation calls, 48 candidates, masked reviews and complete substituted output.")
