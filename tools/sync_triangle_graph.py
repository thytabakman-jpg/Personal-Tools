#!/usr/bin/env python3
"""Refresh the 3D object catalogue from an authorised ICC-System checkout.

Usage: python tools/sync_triangle_graph.py /path/to/ICC-System
Does not copy private runtime source, credentials or learner records.
This graph inventory is not the complete production Canvas renderer.
"""
import json, pathlib, re, sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
if len(sys.argv)!=2: raise SystemExit("Usage: sync_triangle_graph.py /path/to/ICC-System")
src=pathlib.Path(sys.argv[1])/"Projects/Study Guide/Resources/triangle/components/model/graph.js"
text=src.read_text(encoding="utf-8")
m=re.search(r"const data\s*=\s*(\{[\s\S]*?\});\s*(?:\n|$)",text)
if not m: raise SystemExit("Canonical graph data literal not found")
data=json.loads(m.group(1))
records=[]
for space,group in data.items():
    nodes=group.get("nodes",[])
    edges=[{"a":e["a"],"b":e["b"],"label":e["label"]} for e in group.get("relationships",[])]
    records.append({"id":"space:"+space,"space":space,"title":group.get("name",space),"kind":"layer","categories":["3d-layers","3d-terminal"],"nodes":nodes,"edges":edges})
    for node in nodes:
        records.append({"id":"node:"+space+":"+node,"space":space,"title":node,"kind":"terminal","categories":["3d-terminal","3d-ends","3d-labels"],"node":node})
    for e in edges:
        records.append({"id":"edge:"+space+":"+e["a"]+":"+e["b"],"space":space,"title":e["label"],"kind":"line","categories":["3d-lines","3d-ends","3d-labels"],"edge":e})
# Named terminal symbol owners and motion paths are sourced from the production runtime.
geometry=(src.parents[1]/"runtime/geometry.js").read_text(encoding="utf-8")
animation=(src.parents[1]/"runtime/animation.js").read_text(encoding="utf-8")
match=re.search(r"function reviewedTerminalGlyph\\([\\s\\S]*?const accepted=\\[([^\\]]+)\\]",geometry)
if not match: raise SystemExit("Native terminal registry not found")
glyphs=re.findall(r"'([^']+)'",match.group(1))
for name in glyphs:
    records.append({"id":"glyph:"+name,"space":"terminal-symbol-registry","title":name,"kind":"glyph","categories":["3d-terminal","3d-ends","3d-labels"],"source":"runtime/geometry.js:reviewedTerminalGlyph"})
transitions=[
 ("containment-zoom","Containment zoom","drawZoom","runtime/animation.js:drawZoom"),
 ("semantic-zoom","Semantic zoom","semanticZoom","runtime/animation.js:semanticZoom"),
 ("terminal-dive","Terminal portal dive","terminalDiveFrame","runtime/geometry.js:terminalDiveFrame"),
 ("view-mode-morph","View mode morph","portalGeometryForMode","runtime/geometry.js:portalGeometryForMode"),
 ("spatial-spin","Spatial rotation","animate","runtime/animation.js:animate"),
 ("leaf-transition","Leaf transition","leafTransition","runtime/animation.js:animate"),
]
for key,title,needle,owner in transitions:
    if needle not in geometry and needle not in animation: raise SystemExit("Missing native transition "+needle)
    records.append({"id":"transition:"+key,"space":"motion-runtime","title":title,"kind":"transition","categories":["3d-transitions","3d-layers"],"source":owner})
if not records: raise SystemExit("No graph records; refusing empty catalogue")
out=ROOT/"docs/Catalogues/Triangle 3D Source Records v1.js"
out.write_text("// GENERATED from ICC-System authoritative triangle/components/model/graph.js.\n// Read-only source snapshot; regenerate after canonical graph changes.\nconst TRIANGLE_3D_SOURCE_RECORDS="+json.dumps(records,ensure_ascii=False,separators=(",",":"))+";\n",encoding="utf-8")
print(f"Exported {len(records)} source-derived graph and runtime components to {out}")
