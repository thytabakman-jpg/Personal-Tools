#!/usr/bin/env python3
"""Validate byte-for-byte Drawing Library artwork mirror integrity.

Run: python3 "docs/Check Artwork Mirror v1.py"
This test is read-only and fails on missing, changed, or extra mirrored SVGs.
"""
from pathlib import Path
import hashlib
import os
import sys

ROOT = Path(os.environ.get('DRAWING_LIBRARY_DOCS_ROOT', str(Path(__file__).resolve().parents[3] / 'docs'))).resolve()
ORIGINALS = (ROOT / "Drawings", ROOT / "Feedback")
MIRROR = ROOT / "Artwork"

def category(path):
    n = path.name.lower()
    if path.parent.name == "Feedback":
        return "Feedback"
    if n.startswith("people - "):
        return "People"
    if "combined-people" in n:
        return "Combined People"
    if "all-answers" in n:
        return "All Answers"
    if "etymology" in n:
        return "Etymology"
    return "Other"

def main():
    expected = {}
    for directory in ORIGINALS:
        for original in directory.glob("*.svg"):
            destination = MIRROR / category(original) / original.name
            if destination in expected:
                print(f"COLLISION: {destination}", file=sys.stderr)
                return 1
            expected[destination] = original
    actual = set(MIRROR.rglob("*.svg"))
    missing = set(expected) - actual
    extra = actual - set(expected)
    changed = [str(dest) for dest, src in expected.items()
               if dest in actual and hashlib.sha256(src.read_bytes()).digest() != hashlib.sha256(dest.read_bytes()).digest()]
    print(f"Canonical: {len(expected)}; mirrored: {len(actual)}; missing: {len(missing)}; extra: {len(extra)}; changed: {len(changed)}")
    for kind, paths in (("MISSING", missing), ("EXTRA", extra), ("CHANGED", changed)):
        for path in sorted(map(str, paths))[:20]:
            print(f"{kind}: {path}", file=sys.stderr)
    return int(bool(missing or extra or changed))

if __name__ == "__main__":
    sys.exit(main())
