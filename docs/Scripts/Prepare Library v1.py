#!/usr/bin/env python3
"""One-command Drawing Library preparation and regression validation.

Run from any working directory:
  python3 "docs/Prepare Library v1.py" --write
  python3 "docs/Prepare Library v1.py" --check

--write refreshes the canonical browse index and organized mirrors, then validates.
--check never modifies files. Neither mode stages, commits, pushes or deploys.
"""
import argparse
import pathlib
import subprocess
import sys

HOOK_MARKER = '# Drawing Library managed pre-commit sync v1'
CANONICAL_PREFIXES = ('docs/Drawings/', 'docs/Feedback/')
CANONICAL_EXACT = {
    'docs/Library App v1.js', 'docs/Library Styles v1.css',
    'docs/Library Catalogue v1.js', 'docs/People Catalogue v1.js',
    'docs/Feedback Catalogue v1.js', 'docs/Blank Feedback Catalogue v1.js',
    'docs/Question Card Map v1.json',
    'docs/Card Links v1.py', 'docs/Check Library v1.py',
    'docs/Check Artwork Mirror v1.py', 'docs/Inventory Library v1.py',
    'docs/Sync Artwork v1.py', 'docs/Sync Library v1.py',
    'docs/Audit Dependencies v1.py', 'docs/Prepare Library v1.py',
    'docs/Exposure Therapy Workshop v1.2.html',
    'docs/Composition Templates/Reuse Example v1.svg',
    'docs/Feedback Templates/Stop Sign Template v1.svg',
}

def install_hook():
    git_dir = subprocess.check_output(['git', 'rev-parse', '--git-path', 'hooks'], cwd=REPO, text=True).strip()
    hook = pathlib.Path(git_dir) / 'pre-commit'
    if not hook.is_absolute():
        hook = REPO / hook
    hook.parent.mkdir(parents=True, exist_ok=True)
    if hook.exists() and HOOK_MARKER not in hook.read_text(encoding='utf-8'):
        raise RuntimeError(f'Existing pre-commit hook left untouched: {hook}')
    script = f'''#!/usr/bin/env python3\n{HOOK_MARKER}\nimport pathlib, subprocess, sys\nrepo = pathlib.Path(subprocess.check_output(['git', 'rev-parse', '--show-toplevel'], text=True).strip())\nchanged = subprocess.check_output(['git', 'diff', '--cached', '--name-only', '-z'], cwd=repo).decode().split('\\0')\ncanonical = {CANONICAL_EXACT!r}\nif any(p.startswith({CANONICAL_PREFIXES!r}) or p in canonical for p in changed):\n    unstaged = subprocess.check_output(['git', 'diff', '--name-only', '-z', '--', 'docs/Drawings', 'docs/Feedback', 'docs/Library App v1.js', 'docs/Library Styles v1.css', 'docs/Library Catalogue v1.js', 'docs/People Catalogue v1.js', 'docs/Feedback Catalogue v1.js', 'docs/Blank Feedback Catalogue v1.js', 'docs/Question Card Map v1.json', 'docs/Artwork Index/Refresh Index.py'], cwd=repo).decode().split('\\0')\n    if any(unstaged):\n        sys.exit('Canonical files have unstaged changes; stage or stash them before committing to avoid mixing versions')\n    subprocess.run([sys.executable, str(repo / 'docs/Prepare Library v1.py'), '--write'], cwd=repo, check=True)\n    subprocess.run(['git', 'add', '--', 'docs/Artwork', 'docs/Artwork Index', 'docs/App', 'docs/Catalogues', 'docs/Mappings', 'docs/Scripts', 'docs/Templates', 'docs/Workshops'], cwd=repo, check=True)\n    subprocess.run([sys.executable, str(repo / 'docs/Prepare Library v1.py'), '--check'], cwd=repo, check=True)\n'''
    hook.write_text(script, encoding='utf-8')
    hook.chmod(hook.stat().st_mode | 0o111)
    print('Installed managed pre-commit mirror synchronization:', hook)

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
    modes.add_argument("--install-hook", action="store_true")
    args = parser.parse_args()
    try:
        if args.install_hook:
            install_hook()
            return 0
        if args.write:
            run(sys.executable, str(ROOT / "Artwork Index" / "Refresh Index.py"), "--write")
            run(sys.executable, str(ROOT / "Sync Library v1.py"), "--write")
            run(sys.executable, str(ROOT / "Sync Artwork v1.py"), "--write")
        run(sys.executable, str(ROOT / "Artwork Index" / "Refresh Index.py"), "--check")
        run(sys.executable, str(ROOT / "Sync Library v1.py"), "--check")
        run(sys.executable, str(ROOT / "Sync Artwork v1.py"), "--check")
        run(sys.executable, str(ROOT / "Check Library v1.py"))
        for path in [
            "Library App v1.js", "Library Catalogue v1.js",
            "People Catalogue v1.js", "Feedback Catalogue v1.js",
            "Blank Feedback Catalogue v1.js",
        ]:
            run("node", "--check", str(ROOT / path))
        print("PASS: artwork navigation, support mirrors, artwork mirrors, catalogue references and JS syntax")
        return 0
    except (subprocess.CalledProcessError, FileNotFoundError, RuntimeError, OSError) as error:
        print("FAIL:", error, file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(main())
