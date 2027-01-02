#!/usr/bin/env python3
"""Validate Drawing Library layout guidance without modifying job instructions."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
CORE = [
    "CLAUDE.md", "Infrastructure/Visual Operations/Claude Extended Context/CLAUDE Extended Context.md", "Infrastructure/Visual Operations/CLAUDE Release.md",
    "docs/AGENTS.md",
    *[f"Infrastructure/Visual Operations/Claude Jobs/CLAUDE Job {i}.md" for i in range(1, 7)],
    *[f"Infrastructure/Visual Operations/Claude Extended Context/CLAUDE Job {i} Extended Context.md" for i in range(1, 7)],
]
GUIDES = [
    DOCS / "Organized Folders v1.md",
    ROOT / "Applications" / "Drawing Library" / "Drawing Library Dependency Audit v1.0.md",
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

# Verify the operational contract, not only the existence of folder links.
PREPARATION_GUIDES = [
    "CLAUDE.md", "Infrastructure/Visual Operations/CLAUDE Release.md", "docs/AGENTS.md",
    "docs/README.md", "docs/Drawing Library Structure v1.md",
]
for name in PREPARATION_GUIDES:
    path = ROOT / name
    if not path.is_file():
        errors.append(f"Missing preparation guide: {name}")
        continue
    content = path.read_text(encoding="utf-8")
    if "Prepare Library v1.py" not in content or "--write" not in content or "--check" not in content:
        errors.append(f"{name}: missing standard preparation and verification commands")
    if "Sync Library v1.py" not in content or "Sync Artwork v1.py" not in content:
        errors.append(f"{name}: missing targeted diagnostic utilities")
prepare = ROOT / "Applications" / "Drawing Library" / "tools" / "Prepare Library v1.py"
if not prepare.is_file():
    errors.append("Missing canonical preparation implementation")
else:
    source = prepare.read_text(encoding="utf-8")
    for token in ['"Sync Library v1.py"', '"Sync Artwork v1.py"', '"Check Library v1.py"', '"--write"', '"--check"']:
        if token not in source:
            errors.append(f"Canonical preparation implementation missing {token}")
for error in errors:
    print("FAIL:", error, file=sys.stderr)
print(f"Instruction files checked: {len(CORE)}; errors: {len(errors)}")
raise SystemExit(bool(errors))
