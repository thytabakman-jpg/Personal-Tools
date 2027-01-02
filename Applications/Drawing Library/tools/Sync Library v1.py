#!/usr/bin/env python3
"""Synchronize legacy canonical files to organized public mirrors.

Canonical source is the established docs/ path. Organized runtime/catalogue
files are deployed copies; never edit them independently. Preserves legacy URLs.
Usage:
  python3 "docs/Sync Library v1.py" --check --root /path/to/staged/site
  python3 "docs/Sync Library v1.py" --write --root /path/to/staged/site
"""
import argparse
import pathlib
import os
import shutil
import sys

ROOT = pathlib.Path(os.environ.get('DRAWING_LIBRARY_DOCS_ROOT', str(pathlib.Path(__file__).resolve().parents[3] / 'docs'))).resolve()
MIRRORS = {
    "Library App v1.js": "App/Library App v1.js",
    "Library Sidebar v1.js": "App/Library Sidebar v1.js",
    "Library Identity Registry v1.js": "App/Library Identity Registry v1.js",
    "Library Styles v1.css": "App/Library Styles v1.css",
    "Library Catalogue v1.js": "Catalogues/Library Catalogue v1.js",
    "People Catalogue v1.js": "Catalogues/People Catalogue v1.js",
    "Feedback Catalogue v1.js": "Catalogues/Feedback Catalogue v1.js",
    "Blank Feedback Catalogue v1.js": "Catalogues/Blank Feedback Catalogue v1.js",
    "Question Card Map v1.json": "Mappings/Question Card Map v1.json",
    "Card Links v1.py": "Scripts/Card Links v1.py",
    "Check Library v1.py": "Scripts/Check Library v1.py",
    "Check Artwork Mirror v1.py": "Scripts/Check Artwork Mirror v1.py",
    "Inventory Library v1.py": "Scripts/Inventory Library v1.py",
    "Sync Artwork v1.py": "Scripts/Sync Artwork v1.py",
    "Sync Library v1.py": "Scripts/Sync Library v1.py",
    "Audit Dependencies v1.py": "Scripts/Audit Dependencies v1.py",
    "Prepare Library v1.py": "Scripts/Prepare Library v1.py",
    "Exposure Therapy Workshop v1.2.html": "Workshops/Exposure Therapy Workshop v1.2.html",
    "Composition Templates/Reuse Example v1.svg": "Templates/Composition/Reuse Example v1.svg",
    "Feedback Templates/Stop Sign Template v1.svg": "Templates/Feedback/Stop Sign Template v1.svg",
}

def sync(write):
    stale = []
    for original, organized in MIRRORS.items():
        src, dst = ROOT / original, ROOT / organized
        if not src.is_file():
            raise FileNotFoundError(f"Missing canonical source: {src}")
        if not dst.is_file() or src.read_bytes() != dst.read_bytes():
            stale.append((src, dst))
    if write:
        for src, dst in stale:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
    print(f"canonical={len(MIRRORS)} stale={len(stale)} mode={'write' if write else 'check'}")
    for src, dst in stale:
        print(f"{'SYNCED' if write else 'STALE'} {src.relative_to(ROOT)} -> {dst.relative_to(ROOT)}")
    return int(bool(stale) and not write)

def main():
    global ROOT
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check", action="store_true")
    mode.add_argument("--write", action="store_true")
    parser.add_argument("--root", type=pathlib.Path, help="isolated site staging directory")
    args = parser.parse_args()
    if args.write and (args.root is None or args.root.resolve() == ROOT):
        parser.error("--write requires an isolated staging --root; use Build Library Site.py")
    if args.root:
        ROOT = args.root.resolve()
    return sync(args.write)

if __name__ == "__main__":
    sys.exit(main())
