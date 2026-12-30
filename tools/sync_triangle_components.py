#!/usr/bin/env python3
"""Regenerate the public Triangle SVG mirror from an authorised local ICC-System checkout.

Usage: python tools/sync_triangle_components.py /path/to/ICC-System
Outputs only approved detail-object main SVGs and a catalogue in Personal-Tools/docs.
Run after canonical Triangle edits, review the diff, commit and publish the Library.
No GitHub-hosted runner or private network/API access is required.
"""
import json
import pathlib
import re
import sys
import hashlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / "docs"
SOURCE = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else None
if not SOURCE:
    raise SystemExit("Usage: sync_triangle_components.py /path/to/ICC-System")
visuals = SOURCE / "Projects/Study Guide/Resources/triangle/data/visuals.json"
if not visuals.is_file():
    raise SystemExit("Canonical visuals.json not found; pass the ICC-System checkout root.")
payload = json.loads(visuals.read_text(encoding="utf-8"))
objects = payload.get("detailObjects", {})
if not isinstance(objects, dict) or not objects:
    raise SystemExit("No canonical detail objects; refusing to overwrite export.")
records = []
for component_id, obj in sorted(objects.items()):
    if not isinstance(obj, dict):
        continue
    svg = obj.get("main")
    if not isinstance(svg, str) or not re.match(r"^\\s*<svg\\b", svg, re.I):
        continue
    if re.search(r"<script\\b|<foreignObject\\b|\\bon\\w+\\s*=|(?:href|src)\\s*=\\s*['\\\"](?:https?:|javascript:)", svg, re.I):
        raise SystemExit(f"Unsafe SVG markup for {component_id}; export stopped.")
    slug = re.sub(r"[^a-z0-9]+", "-", component_id.lower()).strip("-")
    filename = f"triangle-source-{slug}-main.svg"
    (OUT / "Drawings" / filename).write_text(svg, encoding="utf-8")
    # These are conservative semantic classifications; the native runtime
    # geometry, edges and transitions require separate capture/qualification.
    categories = ["triangle-terminal", "triangle-ends", "triangle-layers", "triangle-labels"]
    records.append({
        "file": filename, "triangleComponentId": component_id,
        "title": obj.get("name") or component_id,
        "words": "Triangle " + component_id + " " + str(obj.get("kind", "")),
        "source": "Triangle source export",
        "sourceRevision": hashlib.sha256(svg.encode("utf-8")).hexdigest(),
        "categories": categories, "svg": None,
        "sourceUrl": "Drawings/" + filename
    })
if not records:
    raise SystemExit("No valid main SVGs; refusing empty catalogue.")
catalogue = "// Generated from ICC-System; do not hand-edit.\\nconst TRIANGLE_COMPONENT_EXPORTS=" + json.dumps(records, ensure_ascii=False, indent=2) + ";\\n"
(OUT / "Catalogues" / "Triangle Component Exports v1.js").write_text(catalogue, encoding="utf-8")
print(f"Exported {len(records)} canonical main SVGs; review and publish the Library diff.")
