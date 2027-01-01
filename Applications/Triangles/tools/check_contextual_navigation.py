#!/usr/bin/env python3
"""Validate canonical Triangles contextual routes without hosted runners.

Checks Markdown destinations, local heading anchors, and production symbol ownership.
Run: python3 Applications/Triangles/tools/check_contextual_navigation.py
"""
from pathlib import Path
from urllib.parse import unquote
import re
import sys
import json

ROOT = Path(__file__).resolve().parents[3]
DOCS = (
    "README.md", "CLAUDE.md", "Documentation/README.md",
    "Documentation/Knowledge Web.md", "docs/README.md",
    "docs/Drawing Library Knowledge Web v1.md",
    "Applications/Triangles/README.md",
    "Applications/Triangles/Documentation/Terminal Object Audit.md",
    "Applications/Triangle Gallery/README.md",
)
SYMBOLS = {
    "Applications/Triangles/staged/components/runtime/geometry.js":
        ("cameraVector", "project", "reviewedTerminalGlyph", "terminalGlyph", "drawScene"),
    "Applications/Triangles/staged/components/runtime/semantic-geometry.js":
        ("semanticSpec", "semanticProject"),
    "Applications/Triangles/staged/components/runtime/animation.js": ("drawZoom", "draw"),
    "Applications/Triangles/staged/component-gallery-adapter.js": ("mount", "nativeId"),
}
LINK = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
DECL = r"\b(?:function\s+{name}\s*\(|(?:const|let|var)\s+{name}\s*=)"
errors = []
checked = 0

def check_doc(name):
    global checked
    source = ROOT / name
    text = source.read_text(encoding="utf-8")
    for raw in LINK.findall(text):
        target = raw.split(maxsplit=1)[0].strip("<>")
        if not target or target.startswith(("https:", "http:", "mailto:", "#")):
            continue
        path, _, anchor = target.partition("#")
        resolved = (source.parent / unquote(path)).resolve()
        checked += 1
        if not resolved.is_relative_to(ROOT) or not resolved.exists():
            errors.append(f"{name}: missing local target {target}")
        elif anchor and re.fullmatch(r"L\d+(?:-L\d+)?", anchor):
            errors.append(f"{name}: drifting line-number anchor {target}")

for doc in DOCS:
    check_doc(doc)
for path, names in SYMBOLS.items():
    content = (ROOT / path).read_text(encoding="utf-8")
    for name in names:
        checked += 1
        if not re.search(DECL.format(name=re.escape(name)), content):
            errors.append(f"{path}: missing declared symbol {name}")
# Confirm that documented native owners are actually included in the production bundle.
manifest = json.loads((ROOT / "Applications/Triangles/staged/manifest.json").read_text(encoding="utf-8"))
# Validate every production asset, not only the four named runtime owners.
# Resolve within staged/ so a manifest cannot silently load missing or escaped paths.
staged = ROOT / "Applications/Triangles/staged"
for kind, suffix in (("js", ".js"), ("css", ".css")):
    entries = manifest.get(kind)
    if not isinstance(entries, list):
        errors.append(f"manifest.json: {kind} must be a list")
        continue
    seen = set()
    for relative in entries:
        checked += 1
        if not isinstance(relative, str) or not relative.endswith(suffix):
            errors.append(f"manifest.json: invalid {kind} entry {relative!r}")
            continue
        if relative in seen:
            errors.append(f"manifest.json: duplicate {kind} entry {relative}")
        seen.add(relative)
        target = (staged / relative).resolve()
        if not target.is_relative_to(staged.resolve()) or not target.is_file():
            errors.append(f"manifest.json: missing or escaped {kind} asset {relative}")
loaded = set(manifest.get("js", ()) if isinstance(manifest.get("js"), list) else ())
for path in (
    "components/runtime/geometry.js",
    "components/runtime/semantic-geometry.js",
    "components/runtime/animation.js",
    "components/runtime/presentation-display.js",
):
    checked += 1
    if path not in loaded:
        errors.append(f"Applications/Triangles/staged/manifest.json: missing production owner {path}")
checked += 1
if "components/runtime/terminal-3d-primitives.js" in loaded:
    errors.append("Applications/Triangles/staged/manifest.json: experimental duplicate projector entered production bundle")

for problem in errors:
    print("FAIL:", problem)
print(f"Contextual navigation: {checked} checks; {len(errors)} failures")
sys.exit(bool(errors))
