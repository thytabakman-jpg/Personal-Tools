#!/usr/bin/env python3
"""Validate Drawing Library layout guidance without modifying job instructions."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
CORE = [
    "CLAUDE.md", "CLAUDE Extended Context.md", "CLAUDE Release.md",
    "docs/AGENTS.md",
    *[f"CLAUDE Job {i}.md" for i in range(1, 7)],
    *[f"CLAUDE Job {i} Extended Context.md" for i in range(1, 7)],
]
GUIDES = [
    DOCS / "Organized Folders v1.md",
    ROOT / "Documentation" / "Drawing Library Dependency Audit v1.0.md",
]
REQUIRED = [
    "docs/Drawings/", "docs/Feedback/", "docs/Artwork/",
    "docs/Sync Library v1.py", "docs/Sync Artwork v1.py",
]
errors = []
for guide in GUIDES:
    if not guide.is_file():
        errors.append(f"Missing guide: {guide}")
for name in CORE:
    path = ROOT / name
    if not path.is_file():
        errors.append(f"Missing instruction: {name}")
        continue
    text = path.read_text(encoding="utf-8")
    for token in REQUIRED:
        if token not in text:
            errors.append(f"{name}: missing layout reference {token}")
    if "Organized%20Folders%20v1.md" not in text:
        errors.append(f"{name}: missing organized folder guide link")
    if "Drawing%20Library%20Dependency%20Audit%20v1.0.md" not in text:
        errors.append(f"{name}: missing dependency audit link")
for error in errors:
    print("FAIL:", error, file=sys.stderr)
print(f"Instruction files checked: {len(CORE)}; errors: {len(errors)}")
raise SystemExit(bool(errors))
