#!/usr/bin/env python3
"""Check or refresh organized SVG mirrors without deleting canonical URLs."""
import argparse
import pathlib
import os
import shutil
import sys

TEXT_EXTENSIONS = {'.md', '.js', '.json', '.html', '.css', '.py', '.yml', '.yaml', '.svg', '.txt'}

def unreferenced_extra(root, extra):
    """Conservative proof: no canonical text references the mirror path or basename."""
    rel = extra.relative_to(root).as_posix()
    tokens = (rel, rel.replace(' ', '%20'), extra.name, extra.name.replace(' ', '%20'))
    for file in root.rglob('*'):
        if not file.is_file() or file == extra or 'Artwork' in file.relative_to(root).parts:
            continue
        if file.suffix.lower() not in TEXT_EXTENSIONS:
            continue
        try:
            content = file.read_text(encoding='utf-8')
        except (UnicodeError, OSError):
            return False
        if any(token in content for token in tokens):
            return False
    return True

ROOT = pathlib.Path(os.environ.get('DRAWING_LIBRARY_DOCS_ROOT', str(pathlib.Path(__file__).resolve().parents[3] / 'docs'))).resolve()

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
    sources = sorted([*ROOT.joinpath("Drawings").glob("*.svg"), *ROOT.joinpath("Feedback").glob("*.svg")])
    expected = {ROOT / "Artwork" / category(src) / src.name: src for src in sources}
    existing = set((ROOT / "Artwork").rglob("*.svg"))
    extras = existing - set(expected)
    stale = [dst for dst, src in expected.items() if not dst.exists() or dst.read_bytes() != src.read_bytes()]
    removed = []
    retained = []
    if args.write:
        for extra in sorted(extras):
            if unreferenced_extra(ROOT, extra):
                extra.unlink()
                removed.append(extra)
            else:
                retained.append(extra)
        for dst in stale:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(expected[dst], dst)
    print(f"canonical={len(sources)} mirrored={len(existing)} stale={len(stale)} unexpected={len(extras)} removed={len(removed)} retained={len(retained)}")
    for dst in removed:
        print("Removed unreferenced mirror:", dst.relative_to(ROOT))
    for dst in (retained if args.write else sorted(extras))[:20]:
        print("Unexpected:", dst.relative_to(ROOT))
    for dst in stale[:20]:
        print("Updated:" if args.write else "Stale:", dst.relative_to(ROOT))
    return int(bool(retained or (args.check and (extras or stale))))

if __name__ == "__main__":
    sys.exit(main())
