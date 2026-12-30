#!/usr/bin/env python3
"""Generate a read-only object gallery solely from the published Triangle HTML.

Do not use private repository source, authorization, cookies or learner endpoints.
No production scripts are executed while extracting. The published output is a
derived view, not an independent source of geometry. Fail closed on source drift.
"""
import argparse
import hashlib
import json
import pathlib
import re
import urllib.request

# === Published source and local output location ===
SOURCE = "https://tzvis-study-guide.victoriouslarch1.chatgpt.site/"
ROOT = pathlib.Path(__file__).resolve().parent


# === Fail-closed source extraction ===
def extract(html, name):
    start = "/*SGCOMPONENT:triangle:components/" + name + ".js:BEGIN*/"
    end = start.replace(":BEGIN", ":END")
    if html.count(start) != 1 or html.count(end) != 1:
        raise ValueError("Missing or ambiguous published component: " + name)
    return html.split(start, 1)[1].split(end, 1)[0].strip()



def section(source, start, end):
    i = source.index(start)
    j = source.index(end, i + len(start))
    return source[i:j].strip()

# === Extraction contract and assembly order ===
# Source: published Study Guide HTML, not private repository files.
# extract() requires exactly one BEGIN/END marker for each named component.
# section() selects bounded runtime fragments; marker drift fails the build.
# build() retains source dependency order and a narrowly scoped gyro preview
# adapter. The adapter is intentionally fail-closed if its source changes.
# The output digest identifies the exact injected public renderer.
# === Public renderer assembly and digest ===
def build(html):
    component_names = (
        "model/graph", "model/palettes", "runtime/colour",
        "runtime/state", "runtime/geometry", "runtime/semantic-geometry", "runtime/pad",
    )
    graph, palettes, colour, state, geom, semantic, pad = (
        extract(html, name) for name in component_names
    )
    match = re.search(r'<script id="triangleVisualData" type="application/json">\s*(.*?)</script>', html, re.S)
    if not match:
        raise ValueError("Published visual definitions missing")
    visuals = {k:v for k,v in json.loads(match[1]).items() if k=="Thoughts" or k.startswith("Thoughts.")}
    gyro = section(semantic, "function isGyroRings", "// === Ought group identities")
    old = "const tilt=visual.tilt+.10*Math.sin(p*.82),yaw=.16*Math.sin(s*.95)"
    if gyro.count(old) != 1:
        raise ValueError("Published gyroscope adapter needs review")
    gyro = gyro.replace(old, "const tilt=visual.tilt+.10*Math.sin(p*.82)+(previewGyroPitch||0),yaw=.16*Math.sin(s*.95)+(previewGyroYaw||0)")
    # Dependency order is significant: model and palettes precede rendering.
    fragments = [
        "const triangleVisualDefinitions=" + json.dumps(visuals, ensure_ascii=False, separators=(",",":")) + ";",
        graph,palettes,colour,"const color = k => palettes[paletteMode][k] || '#b3c7df';",
        section(state,"const clamp =","// === Settings storage"),
        section(geom,"function cameraVector","function transform"),
        section(geom,"function polygon","// === Portal geometry"),
        section(geom,"function surfaceTexture","// === Terminal portal"),
        section(geom,"const TERMINAL_MOTION_SCALE","// === Return emphasis"),
        gyro, section(geom,"const RELATION_GLYPH_PATHS","// === Regular scene assembly"),pad]
    renderer = "\n\n".join(fragments)
    if re.search(r"</script",renderer,re.I):
        raise ValueError("Unsafe script boundary in public renderer")
    digest = hashlib.sha256(renderer.encode()).hexdigest()
    template = (ROOT/"Triangle Gallery.template").read_text()
    assert template.count("/*__PUBLIC_TRIANGLE_RENDERER__*/")==1
    return template.replace("/*__PUBLIC_TRIANGLE_RENDERER__*/",renderer).replace("__SOURCE_DIGEST__",digest), digest

# === Command-line input, qualification, and output ===
def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=pathlib.Path, required=True)
    parser.add_argument("--published-html",type=pathlib.Path,help="Previously retrieved public HTML for offline qualification")
    args = parser.parse_args()
    if args.published_html:
        source=args.published_html.read_text()
    else:
        req=urllib.request.Request(SOURCE,headers={"User-Agent":"DrawingLibraryGallery/1.0"})
        with urllib.request.urlopen(req,timeout=60) as response:
            if response.geturl()!=SOURCE or "text/html" not in response.headers.get("Content-Type",""):
                raise ValueError("Unexpected published source response")
            raw=response.read(60_000_001)
            if len(raw) > 60_000_000:
                raise ValueError("Published source exceeds bound")
            source=raw.decode()
    page,digest=build(source)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(page)
    print("PASS generated gallery from published renderer SHA256",digest)
if __name__ == "__main__":
    main()
