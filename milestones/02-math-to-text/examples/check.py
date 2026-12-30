#!/usr/bin/env python3
"""Check the M02 atlas and shared transcript contract. AI author: Codex (OpenAI)."""
import ast
import hashlib
import json
from pathlib import Path

from jsonschema import Draft202012Validator, FormatChecker
from referencing import Registry, Resource


def validate_json(instance, schema, registry=Registry()):
    Draft202012Validator.check_schema(schema)
    Draft202012Validator(schema, registry=registry, format_checker=FormatChecker()).validate(instance)


root = Path(__file__).resolve().parents[3]
# The M02 atlas is authored development material, with source-specific evidence and alternatives.
atlas_dir = root / "milestones/02-math-to-text/examples"
atlas = json.loads((atlas_dir / "examples.json").read_text())
atlas_schema = json.loads((atlas_dir / "examples.schema.json").read_text())
validate_json(atlas, atlas_schema)
atlas_ids = [case["id"] for case in atlas["cases"]]
assert len(atlas_ids) == len(set(atlas_ids)) and atlas_ids
candidate_ids = set()
for case in atlas["cases"]:
    assert len({c["label"] for c in case["candidates"]}) == len(case["candidates"])
    for candidate in case["candidates"]:
        assert candidate["id"].startswith(case["id"] + "-C") and candidate["id"] not in candidate_ids
        candidate_ids.add(candidate["id"])
    source = case["source"]
    if source["kind"] == "image-diagram":
        source_image = source["image"]
        assert hashlib.sha256((atlas_dir / source_image["path"]).read_bytes()).hexdigest() == source_image["sha256"]
    elif source["kind"] == "directed-graph":
        nodes = set(source["nodes"])
        assert all(edge["from"] in nodes and edge["to"] in nodes for edge in source["edges"]), case["id"]
    elif source["kind"] == "function-plot":
        for interval in (source["domain"], source["display_y_range"]):
            assert interval["minimum"] < interval["maximum"], case["id"]
    elif source["kind"] == "schematic":
        assert (atlas_dir / "figures" / f'{case["id"].lower()}.svg').exists(), case["id"]
        for element in source["elements"]:
            if element["kind"] == "ellipse":
                x, y = element["center"]
                rx, ry = element["radii"]
                assert 0 <= x-rx <= x+rx <= 600 and 0 <= y-ry <= y+ry <= 220, case["id"]
            elif element["kind"] == "rectangle":
                x, y = element["position"]
                width, height = element["size"]
                assert x+width <= 600 and y+height <= 220, case["id"]
    elif source["kind"] == "program":
        tree = ast.parse(source["code"])
        functions = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
        assert source["entrypoint"] in functions, case["id"]
assert (atlas_dir / "examples.pdf").read_bytes().startswith(b"%PDF-")
assert all((atlas_dir / "figures" / name).exists() for name in ("diamond.svg", "square-plot.svg"))

# Resolve the shared representation schema locally. JSON Schema validation
# checks data shape; cross-record links and context order need these checks.
result_dir = atlas_dir.parent
result_schema = json.loads((result_dir / "transcript-result.schema.json").read_text())
result_example = json.loads((result_dir / "transcript-result.example.json").read_text())
registry = Registry().with_resource("examples/examples.schema.json", Resource.from_contents(atlas_schema))
validate_json(result_example, result_schema, registry)
for item in result_example["evidence"]:
    if item["kind"] in {"preceding-definition", "preceding-convention", "prior-claim"}:
        assert item["span"]["document_id"] == result_example["source_span"]["document_id"]
        assert item["span"]["order"] < result_example["source_span"]["order"]
print(f"Validated Draft 2020-12 schemas for the corpus, {len(atlas_ids)} M02 example families, {len(candidate_ids)} bilingual candidates and the transcript-result example.")
