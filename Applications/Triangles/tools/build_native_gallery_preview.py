#!/usr/bin/env python3
"""Assemble the native Gallery page for previews and Triangles release candidates.

The CLI builds a local preview from a pinned template. prepare_release.py also
imports build() when assembling the qualified standalone release. The Gallery
interface and base styles are owned by Applications/Triangle Gallery; the
native renderer and transport are owned by Applications/Triangles/src.

build() embeds the authored native-host interface, styles, metadata and
component transport using explicit assembly markers. The Gallery interface owns
mount and disposal calls; this builder never rewrites its implementation.
This module does not publish or access private Study Guide resources.
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from release_source import S, source_revision

TEMPLATE_BLOB = "7fbf19ecbe48139002457f4c2efbfbfbc56fdb29"


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError("Public gallery UI contract changed: " + old[:100])
    return text.replace(old, new, 1)


def read_gallery_asset(name, forbidden):
    """Read a nonempty Gallery-owned UTF-8 asset with a safe embed boundary."""
    path = HERE.parent.parent / "Triangle Gallery" / name
    content = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not content.strip() or re.search(forbidden, content, re.I):
        raise ValueError("Invalid Gallery asset: " + name)
    return content


def build_metadata():
    """Assemble identities, labels and the native component transport."""
    graph, _ = json.JSONDecoder().raw_decode(
        S("triangle", "components/model/graph.js").split("const data = ", 1)[1].lstrip())
    # The gallery UI needs identities and labels only. No renderer snippets.
    graph = {k: {"nodes": v["nodes"], "relationships": [
        {n: e[n] for n in ("a", "b", "label")} for e in v["relationships"]]}
        for k, v in graph.items()}
    leaves = list(dict.fromkeys(n for v in graph.values() for n in v["nodes"] if n not in graph))
    labels = {e["label"]: True for k, v in graph.items() if k != "root" for e in v["relationships"]}
    thoughts = json.loads(S("triangle", "data/visuals.json"))["Thoughts"]
    def literal(value):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    revision = source_revision()
    metadata = (
        "const data=" + literal(graph) + ";\n"
        "const terminalIdentities=" + literal(leaves) + ";\n"
        "const galleryRelationshipLabels=" + literal(labels) + ";\n"
        "const thoughtsVisual=" + literal({"relationLabels": thoughts["relationLabels"]}) + ";\n"
        "const clamp=(x,a,b)=>Math.min(b,Math.max(a,x));\n"
        "const nativeOptions=" + literal({"sourceUrl": "/Personal-Tools/Triangles/component.html", "sourceRevision": revision}) + ";\n"
        + S("triangle", "component-transport.js") + "\n"
        + S("triangle", "component-gallery-adapter.js")
    )
    if re.search(r"</script", metadata, re.I):
        raise ValueError("Unsafe script boundary")

    return metadata, revision


def build(template):
    """Embed authored assets, metadata and release identity into the page."""
    interface = read_gallery_asset("Triangle Gallery Interface.js", r"</script")
    catalogue = read_gallery_asset("Triangle Gallery Catalogue.js", r"</script")
    review = read_gallery_asset("Triangle Gallery Review.js", r"</script")
    review_parts = {
        "/*__GALLERY_REVIEW_OPTIONS__*/": review.split("/* Review options */\n", 1)[1].split("/* Review persistence */\n", 1)[0].strip(),
        "/*__GALLERY_REVIEW_PERSISTENCE__*/": review.split("/* Review persistence */\n", 1)[1].split("/* Review controls */\n", 1)[0].strip(),
        "/*__GALLERY_REVIEW_CONTROLS__*/": review.split("/* Review controls */\n", 1)[1].split("/* Review export */\n", 1)[0].strip(),
        "/*__GALLERY_REVIEW_EXPORT__*/": review.split("/* Review export */\n", 1)[1].strip(),
    }
    for marker, source in review_parts.items():
        interface = replace_once(interface, marker, source)
    interface = replace_once(interface, "/*__GALLERY_CATALOGUE__*/", catalogue)
    base_styles = read_gallery_asset("Triangle Gallery Base.css", r"</style")
    metadata, revision = build_metadata()
    template = replace_once(template, "/*__GALLERY_INTERFACE__*/\n", interface)
    template = replace_once(template, "\n/*__PUBLIC_TRIANGLE_RENDERER__*/\n", "\n" + metadata + "\n")
    template = replace_once(template, "\n/*__GALLERY_BASE_STYLES__*/\n", base_styles)
    template = replace_once(template, "Public Triangle renderer: __SOURCE_DIGEST__", "Native Triangle renderer: " + revision)
    for forbidden in ("reviewedTerminalGlyph(", "drawRelationGlyph(", "drawIsGyroscope(", "affectAxisPulse("):
        if forbidden in template:
            raise ValueError("A duplicate painter remains in the gallery UI: " + forbidden)
    return template


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--template", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    raw = args.template.read_bytes()
    # Git checkout on Windows may translate line endings. Validate the canonical blob.
    raw = raw.replace(b"\r\n", b"\n")
    blob = hashlib.sha1(("blob " + str(len(raw)) + "\0").encode() + raw).hexdigest()
    if blob != TEMPLATE_BLOB:
        raise ValueError("Unreviewed Drawing Library template blob: " + blob)
    page = build(raw.decode("utf-8"))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(page.encode("utf-8"))
    print("Native Drawing Library UI candidate, source revision", source_revision())


if __name__ == "__main__":
    main()
