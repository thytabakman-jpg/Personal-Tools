#!/usr/bin/env python3
"""Local, non-publishing Triangle standalone/component builder from canonical source."""
import argparse
import hashlib
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src"
FRAGMENTS = {
 "TRIANGLE_BRAND":"markup/brand.html",
 "TRIANGLE_TOOLBAR_NAV":"markup/toolbar-navigation.html",
 "TRIANGLE_TOOLBAR_CONTROLS":"markup/toolbar-controls.html",
 "TRIANGLE_SETTINGS":"markup/settings.html",
 "TRIANGLE_MAP":"markup/map.html",
 "TRIANGLE_STAGE_CONTROLS":"markup/stage-controls.html",
 "TRIANGLE_COMPANION":"markup/companion.html",
 "TRIANGLE_FOOTER":"markup/footer.html",
 "TRIANGLE_DIALOGS":"markup/dialogs.html",
}
def read(path):
    return (SOURCE/path).read_text(encoding="utf-8")

def build(component=False):
    manifest=json.loads(read("manifest.json"))
    css="\n".join(read(p) for p in manifest["css"])
    js=[]
    for p in manifest["js"]:
        if component and p=="components/bundle-suffix.js":
            js += [read("component-isolated-view.js"),read("component-native-bridge.js")]
        js.append(read(p))
    script="\n".join(js)
    scoped=json.loads(read("public-companion-tabs.json"))
    if set(scoped)!={"triangle","study","clinical","archive"}:
        raise ValueError("Companion scopes missing")
    visuals=read("data/visuals.json")
    shell=read("shell.template.html")
    for marker,p in FRAGMENTS.items():
        slot="{{"+marker+"}}"
        if shell.count(slot)!=1: raise ValueError("Fragment mismatch: "+marker)
        shell=shell.replace(slot,read(p))
    for marker in ("PB_ROOT","PB_NAV","PB_COMPANION","STYLES_GLUE","PB_SCRIPTS","BRIDGE","HOST_CLIENTS"):
        shell=shell.replace("{{"+marker+"}}","")
    for old,new in (
        ('<title>Tzvi’s Study Guide v1.1</title>','<title>Tzvi’s Triangles</title>'),
        ('<meta name="website-release-witness" content="study-guide-v1.1-integration-candidate"/>',''),
        ('<meta name="pb-hosted" content="false"/>',''),
        ('<button type="button" id="studyModeSwitch" class="study-mode-switch">Explore Triangles</button>',''),
        ("<h1 data-triangle-title=\"Tzvi\'s Triangles\">Tzvi\'s Study Guide</h1>","<h1 data-triangle-title=\"Tzvi\'s Triangles\">Tzvi\'s Triangles</h1>"),
        ('<p data-triangle-subtitle="Explore thoughts, feelings and behaviours">Counselling practice and interactive learning</p>','<p data-triangle-subtitle="Explore thoughts, feelings and behaviours">Explore thoughts, feelings and behaviours</p>'),
        ('<!--SG-OBS-STUDY-START--><!--SG-OBS-STUDY-END-->',''),
    ):
        if shell.count(old)!=1: raise ValueError("Unexpected shell boundary: "+old)
        shell=shell.replace(old,new,1)
    # This is a standalone Triangle, not the Study Guide's default workspace.
    shell=shell.replace('document.body.classList.add("study-mode");','void 0;')
    revision=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip()
    if not re.fullmatch(r"[0-9a-f]{40}",revision):
        raise ValueError("Invalid source revision")
    if component:
        shell=shell.replace("</head>",'<meta name="triangle-component-source" content="'+revision+'"/>\n</head>',1)
        css += "\nhtml,body,main,.workspace,#triangleVisual,#stage{width:100%;height:100%;min-height:0;margin:0;overflow:hidden}main>header,.toolbar,#companion,#dimensionPanel,footer,#status,.stage-controls{display:none!important}#stage{position:relative}#space{display:block;width:100%;height:100%}"
        shell=shell.replace('<main data-app-version="11.24">','<main data-app-version="11.24" data-triangle-component="true">')
    else:
        shell=shell.replace("</head>",'<meta name="triangle-standalone-source" content="'+revision+'"/>\n</head>',1)
        shell=shell.replace('<body>','<body><script>if(new URLSearchParams(location.search).get("obs")==="1")document.body.dataset.obsOutput="true";</script>',1)
    shared=('<script id="companionTabsData" type="application/json">'+json.dumps(scoped,ensure_ascii=False,separators=(",",":"))+'</script>'
        '<script>'+read("diagram-spec.js")+'</script>'
        '<script>'+read("companion-tabs-readonly.js")+'</script>'
        '<script id="triangleVisualData" type="application/json">'+visuals+'</script>')
    shell=shell.replace("{{TRIANGLE_CSS}}",css)
    shell=shell.replace("<script>{{TRIANGLE_JS}}</script>",shared+"<script>"+script+"</script>")
    # Report the exact canonical input so a rejected HTML script boundary is
    # repaired at its owner rather than guessed from the assembled bundle.
    for path in manifest["js"]:
        if "</script" in read(path).lower():
            raise ValueError(f"Unsafe closing-script sequence in JS source: {path}")
    if component:
        for path in ("component-isolated-view.js", "component-native-bridge.js"):
            if "</script" in read(path).lower():
                raise ValueError(f"Unsafe closing-script sequence in JS source: {path}")
    if "</script" in visuals.lower():
        raise ValueError("Unsafe closing-script sequence in data/visuals.json")
    if any(("{{"+marker+"}}") in shell for marker in ("TRIANGLE_CSS","TRIANGLE_JS",*FRAGMENTS)):
        raise ValueError("Unresolved Triangle template placeholder")
    for forbidden in ("publisher-mcp","edit-content","Limits-of-Justification"):
        if forbidden.lower() in shell.lower(): raise ValueError("Private functionality in output")
    return shell

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--verify",action="store_true")
    ap.add_argument("--output",type=Path)
    args=ap.parse_args()
    outputs={"index.html":build(False),"component.html":build(True)}
    if not all("<canvas" in v and "triangleVisualData" in v and "companionTabsData" in v for v in outputs.values()):
        raise SystemExit("Smoke check failed")
    if outputs["index.html"] == outputs["component.html"]:
        raise SystemExit("Component isolation missing")
    if args.output:
        args.output.mkdir(parents=True,exist_ok=True)
        for name,value in outputs.items(): (args.output/name).write_text(value,encoding="utf-8")
    print("Local Triangle build verified", {name:hashlib.sha256(value.encode()).hexdigest() for name,value in outputs.items()})

if __name__=="__main__":
    main()
