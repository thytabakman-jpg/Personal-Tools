#!/usr/bin/env python3
"""One-command Drawing Library preparation and regression validation.

Run from any working directory:
  python3 "docs/Prepare Library v1.py" --write
  python3 "docs/Prepare Library v1.py" --check

--write refreshes organized mirrors from canonical docs sources, then validates.
--check never modifies files. Neither mode stages, commits, pushes or deploys.
"""
import argparse
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parent

def run(*args):
    print("+", " ".join(args), flush=True)
    subprocess.run(args, cwd=REPO, check=True)

def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--write", action="store_true")
    modes.add_argument("--check", action="store_true")
    args = parser.parse_args()
    try:
        if args.write:
            run(sys.executable, str(ROOT / "Sync Library v1.py"), "--write")
            run(sys.executable, str(ROOT / "Sync Artwork v1.py"), "--write")
        run(sys.executable, str(ROOT / "Sync Library v1.py"), "--check")
        run(sys.executable, str(ROOT / "Sync Artwork v1.py"), "--check")
        run(sys.executable, str(ROOT / "Check Library v1.py"))
        for path in [
            "Library App v1.js", "Library Catalogue v1.js",
            "People Catalogue v1.js", "Feedback Catalogue v1.js",
            "Blank Feedback Catalogue v1.js",
        ]:
            run("node", "--check", str(ROOT / path))
        print("PASS: support mirrors, artwork mirrors, catalogue references and JS syntax")
        return 0
    except (subprocess.CalledProcessError, FileNotFoundError) as error:
        print("FAIL:", error, file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
