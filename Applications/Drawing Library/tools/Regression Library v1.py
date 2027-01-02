#!/usr/bin/env python3
"""Phase 6 Drawing Library regression: runtime contracts and live assets.

Usage: python3 "docs/Regression Library v1.py" --local
       python3 "docs/Regression Library v1.py" --live
Read-only. Live mode compares actual published bytes with this checkout.
"""
import argparse
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
import subprocess
import tempfile
import time
from urllib.parse import quote, unquote, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[3] / 'docs'
BASE = "https://thytabakman-jpg.github.io/Personal-Tools/"
ASSETS = [
    "App/Library Styles v1.css",
    "App/Library App v1.js",
    "Catalogues/Library Catalogue v1.js",
    "Catalogues/People Catalogue v1.js",
    "Catalogues/Feedback Catalogue v1.js",
    "Catalogues/Blank Feedback Catalogue v1.js",
]
class Elements(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.resources = []
    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if values.get("id"):
            self.ids.add(values["id"])
        if tag == "script" and values.get("src"):
            self.resources.append(unquote(urlsplit(values["src"]).path))
        if tag == "link" and values.get("href"):
            self.resources.append(unquote(urlsplit(values["href"]).path))

def local_checks():
    errors = []
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    parsed = Elements()
    parsed.feed(html)
    for name in ASSETS:
        if name not in parsed.resources:
            errors.append(f"Runtime resource absent from index: {name}")
        if not (ROOT / name).is_file():
            errors.append(f"Runtime resource absent from checkout: {name}")
    for name in ("librarySidebar", "sidebarToggle", "fl", "questionFilters", "g", "q",
                 "jumpSearch", "statusChoices", "backgroundChoices", "layoutChoices"):
        if name not in parsed.ids:
            errors.append(f"Missing UI control: {name}")
    app = (ROOT / "Library App v1.js").read_text(encoding="utf-8")
    css = (ROOT / "Library Styles v1.css").read_text(encoding="utf-8")
    contracts = {
        "combined people": r"combined-people",
        "question filters": r"questionFilters",
        "source composition resolver": r"itemBySource",
        "source slot parsing": r"data-source",
        "status persistence": r"localStorage\.setItem\('drawings'",
        "edit persistence": r"localStorage\.setItem\('drawing-svg-edits-v2'",
        "storage migration": r"loadRenamedStorage",
        "mobile sidebar swipe": r"touchstart[\s\S]*touchend",
        "sidebar accessibility": r"aria-expanded",
        "edit fetch": r"fetch\(item\.sourceUrl",
    }
    for label, pattern in contracts.items():
        if not re.search(pattern, app):
            errors.append(f"Missing runtime contract: {label}")
    if not re.search(r"max-width:\s*700px", app + css):
        errors.append("Missing mobile breakpoint")
    samples = []
    for folder in ("People", "All Answers", "Combined People", "Etymology", "Feedback", "Other"):
        files = sorted((ROOT / "Artwork" / folder).glob("*.svg"))
        if not files:
            errors.append(f"Empty artwork category: {folder}")
        else:
            samples.append(files[0].relative_to(ROOT).as_posix())
    # Existing public URLs are a compatibility contract; do not replace them with mirrors.
    for folder in ("Drawings", "Feedback"):
        files = sorted((ROOT / folder).glob("*.svg"))
        if not files:
            errors.append(f"Missing public legacy folder: {folder}")
        else:
            samples.append(files[0].relative_to(ROOT).as_posix())
    print(f"LOCAL: {len(ASSETS)} runtime assets, {len(parsed.ids)} HTML IDs, "
          f"{len(contracts)} JS contracts, {len(samples)} representative SVG URLs")
    return errors, samples

def download(path):
    request = Request(BASE + quote(path, safe="/"), headers={"User-Agent": "DrawingLibraryRegression/1"})
    with urlopen(request, timeout=25) as response:
        if response.status != 200:
            raise RuntimeError(f"HTTP {response.status}: {path}")
        return response.read()

def live_checks(samples):
    paths = ["index.html", *ASSETS, *samples]
    errors = []
    for path in paths:
        try:
            live = download(path)
            expected = (ROOT / path).read_bytes()
            if hashlib.sha256(live).digest() != hashlib.sha256(expected).digest():
                errors.append(f"Live content differs from checkout: {path}")
        except Exception as exc:
            errors.append(f"Live request failed: {path}: {exc}")
    print(f"LIVE: checked {len(paths)} published resources")
    return errors

def main():
    global ROOT
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--local", action="store_true")
    mode.add_argument("--live", action="store_true")
    parser.add_argument("--root", type=Path, help="reuse a prepared site staging directory")
    args = parser.parse_args()
    if args.root:
        ROOT = args.root.resolve()
        return verify(args)
    with tempfile.TemporaryDirectory(prefix="drawing-library-regression-") as temp:
        staging = Path(temp) / "site"
        subprocess.run([sys.executable, str(ROOT / "Build Library Site.py"), "--output", str(staging)], check=True)
        ROOT = staging
        return verify(args)

def verify(args):
    errors, samples = local_checks()
    if args.live and not errors:
        # Allow normal Pages propagation before treating a version mismatch as a defect.
        for attempt in range(12):
            live_errors = live_checks(samples)
            if not live_errors:
                break
            if attempt < 11:
                print(f"Pages not yet identical (attempt {attempt + 1}/12); waiting 15 seconds")
                time.sleep(15)
        errors.extend(live_errors)
    for error in errors:
        print("FAIL:", error, file=sys.stderr)
    print(f"RESULT: {'PASS' if not errors else 'FAIL'} ({len(errors)} errors)")
    return int(bool(errors))

if __name__ == "__main__":
    sys.exit(main())
