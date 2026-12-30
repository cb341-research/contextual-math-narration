#!/usr/bin/env python3
"""Reconcile project literature tags through the authorized Zotero local API.

AI author: Codex (OpenAI). Preserve existing tags and tag types, and scope all
updates to verified bibliographic items in the project's Literature collection.
"""
import argparse
import json
import runpy
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SYNC = runpy.run_path(str(ROOT / "scripts/zotero/sync.py"))


def tag_pairs(tags):
    return {(tag["tag"], tag.get("type", 0)) for tag in tags}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true", help="Add missing tags and verify the actual Zotero items")
    args = parser.parse_args()
    manifest = json.loads(SYNC["MANIFEST"].read_text())
    tags = json.loads((ROOT / "literature/zotero-tags.json").read_text())["records"]
    records = manifest["records"]
    assert set(tags) == {r["citation_key"] for r in records} == set(SYNC["parse_bibtex"]())
    api = SYNC["LocalAPI"]()
    library = SYNC["LIBRARY"]
    collection = manifest["literature_collection_key"]
    route = f"{library}/collections/{collection}/items/top"
    filed, headers = api.request("GET", route)
    version = headers.get("Last-Modified-Version")
    items = {item["key"]: item for item in filed}
    changes = []
    expected = {}
    for entry in records:
        key = entry["citation_key"]
        item = items[entry["zotero_item_key"]]
        current = item["data"].get("tags", [])
        current_names = {tag["tag"] for tag in current}
        additions = [{"tag": tag} for tag in tags[key] if tag not in current_names]
        expected[key] = tag_pairs(current + additions)
        if additions:
            changes.append({"key": item["key"], "version": item["version"], "tags": current + additions})
    print(f"{len(records)} project items; {len(changes)} require tag additions.", flush=True)
    if not args.apply:
        return
    if changes:
        api.write(library + "/items", changes, version)
    verified = {item["key"]: item for item in api.get(route)}
    for entry in records:
        key = entry["citation_key"]
        actual = tag_pairs(verified[entry["zotero_item_key"]]["data"].get("tags", []))
        assert expected[key] <= actual, f"Tag verification failed: {key}"
        entry["project_tag_status"] = "verified project tags"
        entry["project_tag_count"] = len(tags[key])
    manifest["tag_assignment_count"] = sum(map(len, tags.values()))
    manifest["unique_project_tag_count"] = len({tag for values in tags.values() for tag in values})
    SYNC["save_manifest"](manifest)
    print(f"Verified {manifest['tag_assignment_count']} tag assignments on {len(records)} Zotero references.", flush=True)


if __name__ == "__main__":
    main()
