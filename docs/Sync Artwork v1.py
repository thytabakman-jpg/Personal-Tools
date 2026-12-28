#!/usr/bin/env python3
"""Check or refresh organized SVG mirrors without deleting canonical URLs."""
import argparse
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent

def category(path):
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

def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    args = parser.parse_args()
    sources = sorted([*ROOT.joinpath("Drawings").glob("*.svg"), *ROOT.joinpath("Feedback").glob("*.svg")])
    expected = {ROOT / "Artwork" / category(src) / src.name: src for src in sources}
    existing = set((ROOT / "Artwork").rglob("*.svg"))
    extras = existing - set(expected)
    stale = [dst for dst, src in expected.items() if not dst.exists() or dst.read_bytes() != src.read_bytes()]
    if args.write:
        for dst in stale:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(expected[dst], dst)
    print(f"canonical={len(sources)} mirrored={len(existing)} stale={len(stale)} unexpected={len(extras)}")
    for dst in sorted(extras)[:20]:
        print("Unexpected:", dst.relative_to(ROOT))
    for dst in stale[:20]:
        print("Updated:" if args.write else "Stale:", dst.relative_to(ROOT))
    return int(bool(extras or (args.check and stale)))

if __name__ == "__main__":
    sys.exit(main())
