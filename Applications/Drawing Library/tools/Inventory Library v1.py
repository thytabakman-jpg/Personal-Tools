#!/usr/bin/env python3
"""Read-only inventory of Drawing Library paths and literal references.

Usage: python3 "docs/Inventory Library v1.py"
No files are changed. Dynamic URL assembly and external consumers require separate review.
"""
import collections
import json
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[2] / 'docs'
PATH_RE = re.compile(r'(?:Drawings|Feedback)/[^"\'<>\n]+?\.svg')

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
    return "Other (requires catalogue review)"

def inventory(root=ROOT):
    assets = sorted([*root.joinpath("Drawings").glob("*.svg"), *root.joinpath("Feedback").glob("*.svg")])
    catalogues = sorted(root.glob("*Catalogue*.js"))
    consumers = sorted(p for p in root.rglob("*") if p.is_file() and p.suffix.lower() in (".svg", ".js", ".html", ".py", ".json", ".md"))
    counts = collections.Counter(classify(path) for path in assets)
    references = collections.defaultdict(set)
    asset_paths = {p.relative_to(root).as_posix() for p in assets}
    for consumer in consumers:
        if consumer.stat().st_size > 2_000_000:
            continue
        try:
            content = consumer.read_text(encoding="utf-8")
        except (UnicodeError, OSError):
            continue
        for text in (content, urllib.parse.unquote(content)):
            for match in PATH_RE.findall(text):
                if match in asset_paths:
                    references[match].add(consumer.relative_to(root).as_posix())
    return {
        "status": "read-only; literal reference inventory only",
        "asset_count": len(assets),
        "categories": dict(sorted(counts.items())),
        "catalogues": [p.relative_to(root).as_posix() for p in catalogues],
        "static_references": {k: sorted(v) for k, v in sorted(references.items())},
        "unclassified": [p.relative_to(root).as_posix() for p in assets if classify(p).startswith("Other")],
        "limitations": ["Dynamic path generation not resolved", "Study Guide external references not scanned", "No files moved"]
    }

if __name__ == "__main__":
    json.dump(inventory(), sys.stdout, indent=2, ensure_ascii=False)
    print()
