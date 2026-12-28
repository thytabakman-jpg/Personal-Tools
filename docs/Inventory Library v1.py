#!/usr/bin/env python3
"""Read-only Drawing Library path and dependency inventory.

Run from any checkout: python3 "docs/Inventory Library v1.py"
Writes a JSON report to stdout. Does not move or edit files.
"""
import collections
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent
CATEGORIES = ("People", "All Answers", "Combined People", "Etymology", "Feedback", "Other")

def classify(path):
    name = path.name.lower()
    if path.parent.name == "Feedback":
        return "Feedback"
    if name.startswith("people - "):
        return "People"
    if "combined-people" in name:
        return "Combined People"
    if "all-answers" in name:
        return "All Answers"
    if "etymology" in name:
        return "Etymology"
    return "Other"

def inventory():
    assets = sorted([*ROOT.joinpath("Drawings").glob("*.svg"), *ROOT.joinpath("Feedback").glob("*.svg")])
    catalogues = sorted(ROOT.glob("*Catalogue*.js"))
    consumers = sorted(p for p in ROOT.rglob("*") if p.is_file() and p.suffix.lower() in (".svg", ".js", ".html", ".py", ".json", ".md"))
    counts = collections.Counter()
    refs = collections.defaultdict(list)
    for path in assets:
        counts[classify(path)] += 1
    for consumer in consumers:
        if consumer.stat().st_size > 2_000_000:
            continue
        try:
            content = consumer.read_text(encoding="utf-8")
        except (UnicodeError, OSError):
            continue
        for target in set(re.findall(r'(?:Drawings|Feedback)/[^"\'<>\\\s]+?\\.svg', content)):
            refs[target].append(consumer.relative_to(ROOT).as_posix())
    return {
        "status": "read-only pre-migration inventory; not a verified complete dynamic dependency graph",
        "asset_count": len(assets),
        "categories": dict(sorted(counts.items())),
        "catalogues": [p.relative_to(ROOT).as_posix() for p in catalogues],
        "static_reference_occurrences": {k: sorted(v) for k, v in sorted(refs.items())},
        "uncategorized": [p.relative_to(ROOT).as_posix() for p in assets if classify(p) == "Other"],
        "limitations": ["Dynamic paths and encoded URLs require separate analysis", "External Study Guide references are not scanned", "No files are moved"]
    }

if __name__ == "__main__":
    json.dump(inventory(), sys.stdout, indent=2, ensure_ascii=False)
    print()
