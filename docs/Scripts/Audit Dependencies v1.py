#!/usr/bin/env python3
"""Inventory path dependencies without changing repository contents.

Usage: python3 "docs/Audit Dependencies v1.py" [--json PATH]
Checks tracked repository files, classifies canonical/organized paths and
prints evidence for the next migration phase. Never rewrites files.
"""
import argparse
import collections
import json
import pathlib
import re
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
PATTERNS = {
    "legacy-artwork": re.compile(r"(?<![\w/])(?:docs/)?(?:Drawings|Feedback)/", re.I),
    "organized-artwork": re.compile(r"(?<![\w/])(?:docs/)?Artwork/", re.I),
    "legacy-runtime": re.compile(r"(?:Library (?:App|Styles|Catalogue)|People Catalogue|Feedback Catalogue|Blank Feedback Catalogue) v1\.(?:js|css)", re.I),
    "legacy-utilities": re.compile(r"(?:Card Links|Check Library|Check Artwork Mirror|Inventory Library|Sync Artwork) v1\.py", re.I),
    "legacy-mappings": re.compile(r"Question Card Map v1\.json", re.I),
    "legacy-templates": re.compile(r"(?:Composition Templates|Feedback Templates)/", re.I),
    "legacy-workshop": re.compile(r"Exposure Therapy Workshop v1\.2\.html", re.I),
    "runtime-load": re.compile(r"\b(?:fetch|import|require|new URL)\s*\(|\b(?:src|href)\s*=", re.I),
    "browser-storage": re.compile(r"\b(?:localStorage|sessionStorage|indexedDB|caches\.open|serviceWorker)\b"),
    "external-link": re.compile(r"(?:github\.io|raw\.githubusercontent\.com|github\.com)/", re.I),
}
TEXT_EXT = {".md", ".js", ".py", ".html", ".css", ".json", ".yml", ".yaml", ".txt", ".gitignore"}
SKIP = ("docs/Artwork/", "docs/Drawings/", "docs/Feedback/", "docs/Artwork Index/")
GROUPS = {
    "site": lambda p: p == "docs/index.html" or p.startswith("docs/App/"),
    "catalogues": lambda p: p.startswith("docs/Catalogues/") or p.endswith("Catalogue v1.js"),
    "scripts": lambda p: p.endswith(".py"),
    "workflows": lambda p: p.startswith(".github/workflows/"),
    "claude": lambda p: p.startswith("CLAUDE") or p.startswith(".claude/"),
    "documentation": lambda p: p.endswith(".md"),
}

def tracked():
    try:
        paths = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode().split("\0")
        return [p for p in paths if p]
    except (FileNotFoundError, subprocess.CalledProcessError):
        return [p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*") if p.is_file()]

def audit():
    files = tracked()
    findings = []
    totals = collections.Counter()
    for path in files:
        if path.startswith(SKIP) or pathlib.Path(path).suffix.lower() not in TEXT_EXT:
            continue
        file = ROOT / path
        try:
            text = file.read_text(encoding="utf-8")
        except (UnicodeError, OSError):
            continue
        for line_number, line in enumerate(text.splitlines(), 1):
            matches = [name for name, pattern in PATTERNS.items() if pattern.search(line)]
            if not matches:
                continue
            for name in matches:
                totals[name] += 1
            findings.append({"path": path, "line": line_number, "categories": matches,
                             "excerpt": line.strip()[:220]})
    files_by_category = {name: sorted({f["path"] for f in findings if
        predicate(f["path"])}) for name, predicate in GROUPS.items()}
    return {"tracked_files": len(files), "scanned_text_files": len({
        f["path"] for f in findings}), "total_matches": dict(sorted(totals.items())),
        "files_by_category": files_by_category, "findings": findings}

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", metavar="PATH", help="Write complete machine-readable report")
    args = parser.parse_args()
    result = audit()
    if args.json:
        pathlib.Path(args.json).write_text(json.dumps(result, indent=2) + "\n")
    print("TRACKED_FILES", result["tracked_files"])
    print("FILES_WITH_REFERENCES", result["scanned_text_files"])
    print("MATCHES", json.dumps(result["total_matches"], sort_keys=True))
    for group, paths in result["files_by_category"].items():
        print("GROUP", group, len(paths))
        for path in paths[:35]:
            print("  ", path)
    for name in ("legacy-artwork", "legacy-runtime", "legacy-utilities",
                 "legacy-mappings", "legacy-templates", "legacy-workshop",
                 "browser-storage"):
        selected = [f for f in result["findings"] if name in f["categories"]]
        print("DETAIL", name, "total", len(selected))
        for item in selected[:24]:
            print(f'  {item["path"]}:{item["line"]}: {item["excerpt"][:150]}')
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
