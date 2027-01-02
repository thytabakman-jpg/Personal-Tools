#!/usr/bin/env python3
"""Assemble the native Gallery page for previews and Triangles release candidates.

The CLI builds a local preview from a pinned template. prepare_release.py also
imports build() when assembling the qualified standalone release. The Gallery
interface and base styles are owned by Applications/Triangle Gallery; the
native renderer and transport are owned by Applications/Triangles/src.

build() embeds those inputs and adapts the Gallery interface to the native
component transport. Its exact replacement strings are an assembly contract:
when changing matching interface or template markup, update this builder too.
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

TEMPLATE_BLOB = "23aace87135a5f530ea90e70650e792a2ad213d2"


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError("Public gallery UI contract changed: " + old[:100])
    return text.replace(old, new, 1)


def build(template):
    # Assemble the authored UI before applying the existing native adapter.
    interface_path = HERE.parent.parent / "Triangle Gallery" / "Triangle Gallery Interface.js"
    interface = interface_path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not interface.strip() or re.search(r"</script", interface, re.I):
        raise ValueError("Invalid Gallery interface script")
    template = replace_once(template, "/*__GALLERY_INTERFACE__*/\n", interface)
    graph, _ = json.JSONDecoder().raw_decode(
        S("triangle", "components/model/graph.js").split("const data = ", 1)[1].lstrip())
    # The gallery UI needs identities and labels only. No renderer snippets.
    graph = {k: {"nodes": v["nodes"], "relationships": [
        {n: e[n] for n in ("a", "b", "label")} for e in v["relationships"]]}
        for k, v in graph.items()}
    leaves = {n: True for v in graph.values() for n in v["nodes"] if n not in graph}
    labels = {e["label"]: True for k, v in graph.items() if k != "root" for e in v["relationships"]}
    thoughts = json.loads(S("triangle", "data/visuals.json"))["Thoughts"]
    def literal(value):
        return json.dumps(value, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    revision = source_revision()
    metadata = (
        "const data=" + literal(graph) + ";\n"
        "const TERMINAL_MOTION_SCALE=" + literal(leaves) + ";\n"
        "const RELATION_GLYPH_PATHS=" + literal(labels) + ";\n"
        "const thoughtsVisual=" + literal({"relationLabels": thoughts["relationLabels"]}) + ";\n"
        "const clamp=(x,a,b)=>Math.min(b,Math.max(a,x));\n"
        "const nativeOptions=" + literal({"sourceUrl": "/Personal-Tools/Triangles/component.html", "sourceRevision": revision}) + ";\n"
        + S("triangle", "component-transport.js") + "\n"
        + S("triangle", "component-gallery-adapter.js")
    )
    if re.search(r"</script", metadata, re.I):
        raise ValueError("Unsafe script boundary")
    template = replace_once(template, "\n/*__PUBLIC_TRIANGLE_RENDERER__*/\n", "\n" + metadata + "\n")
    template = replace_once(template, "Public Triangle renderer: __SOURCE_DIGEST__", "Native Triangle renderer: " + revision)
    template = replace_once(template, '<canvas class="inspector-view" id="inspectCanvas" width="400" height="300" tabindex="0" aria-label="Interactive object viewport"></canvas>',
                           '<div class="inspector-view" id="inspectCanvas" tabindex="0" aria-label="Interactive object viewport"></div>')
    template = replace_once(template, "const canvas=document.createElement('canvas');canvas.width=400;canvas.height=300;",
                           "const canvas=document.createElement('div');")
    template = replace_once(template, "r.ctx=canvas.getContext('2d');", "r.ctx=null;")
    template = replace_once(template, "inspectCtx=inspectCanvas.getContext('2d');", "inspectCtx=null;")
    template = replace_once(template, "else visible.delete(r)", "else{visible.delete(r);NativeTriangleGallery.dispose(r.canvas)}")
    template = replace_once(template, "if(!show)visible.delete(r);", "if(!show){visible.delete(r);NativeTriangleGallery.dispose(r.canvas);}")
    template = replace_once(template, "dialog.addEventListener('close',()=>{selected=null;if(inspectorOpener?.isConnected)inspectorOpener.focus();inspectorOpener=null});",
                           "dialog.addEventListener('close',()=>{NativeTriangleGallery.dispose(inspectCanvas);selected=null;if(inspectorOpener?.isConnected)inspectorOpener.focus();inspectorOpener=null});")
    # Embed the shared Gallery base styles so the qualified page stays self-contained.
    style_path = HERE.parent.parent / "Triangle Gallery" / "Triangle Gallery Base.css"
    base_styles = style_path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not base_styles.strip() or re.search(r"</style", base_styles, re.I):
        raise ValueError("Invalid Gallery base stylesheet")
    template = replace_once(template, "\n/*__GALLERY_BASE_STYLES__*/\n", base_styles)
    start = template.index("function draw(r,t){")
    end = template.index("\nfunction drawCard(r)", start)
    template = template[:start] + "function draw(r,t){NativeTriangleGallery.render(r,t,nativeOptions);}\n" + template[end:]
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
