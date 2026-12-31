#!/usr/bin/env python3
"""Validate root navigation shelves and canonical file contracts, without writing."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
SHELVES = (
    "Documentation/Claude Jobs/README.md",
    "Documentation/Claude Extended Context/README.md",
    "Documentation/Integration/README.md",
    "Documentation/Execution/README.md",
)
CANONICAL = (
    "CLAUDE.md", "Documentation/Integration/CLAUDE Release.md", "Documentation/Claude Extended Context/CLAUDE Extended Context.md",
    "README.md", "Documentation/Integration/README GitHub Integration.md",
    "Batch Execution v1.py", "Batch Execution v1.1.py",
    "Private Batch v1.py", "Public Batch v1.json",
    *(f"Documentation/Claude Jobs/CLAUDE Job {i}.md" for i in range(1, 7)),
    *(f"Documentation/Claude Extended Context/CLAUDE Job {i} Extended Context.md" for i in range(1, 7)),
)
errors = []
for relative in (*SHELVES, *CANONICAL):
    if not (ROOT / relative).is_file():
        errors.append(f"Missing canonical path: {relative}")
MOVED = tuple(path for path in CANONICAL if path.startswith("Documentation/"))
for relative in MOVED:
    old = ROOT / Path(relative).name
    if old.exists():
        errors.append(f"Obsolete root duplicate: {old.name}")
# Validate local navigation guides at every depth, not just selected shelves.
GUIDES = {
    *SHELVES, *MOVED,
    "README.md", "CLAUDE.md",
    "docs/Organized Folders v1.md",
    "docs/Drawing Library Structure v1.md",
    "docs/Drawing Library Knowledge Web v1.md",
    "Documentation/Knowledge Web.md",
    *(f"docs/Job {i} Evidence v1.md" for i in range(1, 7)),
}
GUIDES.update(
    p.relative_to(ROOT).as_posix()
    for p in ROOT.rglob("*.md")
    if p.name in {"README.md", "AGENTS.md", "CLAUDE.md"}
    and ".git" not in p.relative_to(ROOT).parts
)
for relative in sorted(GUIDES):
    path = ROOT / relative
    if not path.is_file():
        continue
    for raw in re.findall(r"(?<!!)\[[^\]]*\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
        if raw.startswith(("https://", "http://", "#", "mailto:")):
            continue
        target = (path.parent / unquote(raw.split("#", 1)[0])).resolve()
        if not target.is_relative_to(ROOT.resolve()) or not target.exists():
            errors.append(f"{relative}: unresolved link {raw}")
for relative in SHELVES:
    if relative.replace(" ", "%20") not in (ROOT / "README.md").read_text(encoding="utf-8"):
        errors.append(f"Root README missing shelf: {relative}")
# Ensure every tracked top-level directory has a root navigation entry.
root_readme = (ROOT / "README.md").read_text(encoding="utf-8")
for directory in sorted(p for p in ROOT.iterdir() if p.is_dir() and p.name != ".git"):
    if directory.name == "__pycache__":
        continue
    if f"[`{directory.name}/`]" not in root_readme:
        errors.append(f"Root README missing directory map entry: {directory.name}/")
for error in errors:
    print("FAIL:", error, file=sys.stderr)
print(f"Root navigation: {len(SHELVES)} shelves, {len(CANONICAL)} canonical paths, {len(errors)} errors")
raise SystemExit(bool(errors))
