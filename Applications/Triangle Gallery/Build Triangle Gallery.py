#!/usr/bin/env python3
"""Build the public Gallery from a qualified Personal-Tools Triangles release.

Authority: Applications/Triangles/README.md owns the canonical public renderer;
Applications/Triangle Gallery/README.md owns Gallery presentation. This builder
reads docs/Triangles/release.json, verifies the native component and template
hash, and emits the Gallery page. Historical ICC-System release provenance does
not make private Study Guide resources the public renderer authority.
No Study Guide HTML, private repository access or geometry extraction is needed.
"""
import argparse
import hashlib
import json
from pathlib import Path
import re

APP = Path(__file__).resolve().parent
ROOT = APP.parent.parent / "docs"

# === Release inputs and validation ===
def read_qualified_gallery():
    """Validate the release receipt and return the unchanged Gallery bytes."""
    root = ROOT / "Triangles"
    receipt = json.loads((root / "release.json").read_text(encoding="utf-8"))
    if receipt.get("schema") != "triangle-native-library-release-v1" or receipt.get("public_data_gate") != "passed":
        raise ValueError("Missing qualified native Triangle release")
    revision = receipt["source_revision"]
    if not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Invalid canonical Triangle source revision")
    template = (APP / "Triangle Gallery.template").read_bytes().replace(b"\r\n", b"\n")
    blob = hashlib.sha1(("blob " + str(len(template)) + "\0").encode() + template).hexdigest()
    if blob != receipt["template_git_blob"]:
        raise ValueError("Gallery UI changed; regenerate qualified release from canonical renderer")
    names = {"index.html", "component.html", "gallery.html"}
    if set(receipt["files"]) != names:
        raise ValueError("Unexpected native Triangle release files")
    pages = {}
    for name in names:
        raw = (root / name).read_bytes()
        entry = receipt["files"][name]
        if len(raw) != entry["bytes"] or hashlib.sha256(raw).hexdigest() != entry["sha256"]:
            raise ValueError("Native Triangle release content mismatch: " + name)
        pages[name] = raw
    checks = {
        "index.html": f'name="triangle-standalone-source" content="{revision}"',
        "component.html": f'name="triangle-component-source" content="{revision}"',
        "gallery.html": f'"sourceRevision":"{revision}"',
    }
    for name, marker in checks.items():
        if marker.encode() not in pages[name]:
            raise ValueError("Native Triangle revision mismatch: " + name)
    gallery = pages["gallery.html"]
    if b'"/Personal-Tools/Triangles/component.html"' not in gallery or b'tzvis-study-guide' in gallery:
        raise ValueError("Gallery must point only to its qualified public component endpoint")
    return gallery, revision


# === Public page assembly ===
def add_public_presentation(gallery):
    """Decorate a copy for the public site without changing release artifacts."""
    stylesheet = APP / "Triangle Gallery Presentation.css"
    if not stylesheet.is_file() or not stylesheet.read_bytes().strip():
        raise ValueError("Missing independent Gallery presentation stylesheet")
    marker = b"</style>"
    if gallery.count(marker) != 1:
        raise ValueError("Unexpected native Gallery style boundary")
    gallery = gallery.replace(marker, marker + b'\n<link rel="stylesheet" href="Triangle%20Gallery%20Presentation.css">', 1)
    # Public navigation only: keep the qualified renderer release bytes unchanged.
    header = b"<header>"
    if gallery.count(header) != 1:
        raise ValueError("Unexpected native Gallery header boundary")
    links = (b'<div class="gallery-site-links" aria-label="Related sites">'
             b'<a href="./">My Drawing Library</a>'
             b'<a href="Triangles/">Interactive Triangles</a></div>')
    gallery = gallery.replace(header, header + links, 1)
    return gallery


def build():
    gallery, revision = read_qualified_gallery()
    return add_public_presentation(gallery), revision

# === Entry point and output ===
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    page, revision = build()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(page)
    print("PASS installed native Triangle gallery from qualified public revision", revision)

if __name__ == "__main__":
    main()
