"""Export only the public-cleared Triangle data and read-only shared scripts."""
import json
from pathlib import Path

def prepare(source: Path, dest: Path):
    stage = dest / "staged"
    visual = json.loads((source / "Projects/Study Guide/Resources/triangle/data/visuals.json").read_text(encoding="utf-8"))
    for record in visual["detailObjects"].values():
        link = record.get("source")
        if isinstance(link, str) and link.startswith("https://github.com/thytabakman-jpg/Limits-of-Justification/"):
            record["source"] = None
    output = json.dumps(visual, ensure_ascii=False, separators=(",", ":"))
    if "github.com/" in output:
        raise ValueError("Unreviewed research URL")
    (stage / "data").mkdir(parents=True, exist_ok=True)
    (stage / "data/visuals.json").write_text(output, encoding="utf-8")

    shared = source / "Projects/Study Guide/Deployment/src/shared"
    (stage / "diagram-spec.js").write_text((shared / "diagram-spec.js").read_text(encoding="utf-8"), encoding="utf-8")
    script = (shared / "companion-tabs.js").read_text(encoding="utf-8")
    gate = " const editing=typeof location!=='undefined'&&new URLSearchParams(location.search).get('edit-content')==='1';"
    start = " async function call(name,args){"
    end = " if(editing)host.addEventListener('click',pick,true);"
    cleanup = "host.removeEventListener('click',pick,true);"
    if any(script.count(marker) != 1 for marker in (gate, start, end, cleanup)):
        raise ValueError("Editor boundary changed")
    script = script.replace(gate, " const editing=false;", 1)
    a, b = script.index(start), script.index(end) + len(end)
    if b <= a:
        raise ValueError("Editor boundary reversed")
    script = script[:a] + script[b:]
    script = script.replace(cleanup, "", 1)
    if any(marker in script for marker in ("/publisher-mcp", "replace_educational_text", "edit-content")):
        raise ValueError("Owner-only editor remains")
    (stage / "companion-tabs-readonly.js").write_text(script, encoding="utf-8")

    source_tabs = json.loads((source / "Projects/Study Guide/Resources/shared/data/companion-tabs.json").read_text(encoding="utf-8"))
    tabs = {"triangle": source_tabs["triangle"],
            "study": {"default": [{"id": "Feedback", "label": "Feedback"}], "overrides": {}},
            "clinical": {"default": [{"id": "Feedback", "label": "Feedback"}], "overrides": {}},
            "archive": {"default": [{"id": "feedback", "label": "feedback"}], "overrides": {}}}
    tab_text = json.dumps(tabs, ensure_ascii=False, separators=(",", ":"))
    if "github.com/" in tab_text or "/publisher-mcp" in tab_text:
        raise ValueError("Unreviewed Companion data")
    (stage / "public-companion-tabs.json").write_text(tab_text, encoding="utf-8")
    fixed = source / "Projects/Study Guide/Deployment/src/triangle"
    for name in ("shell.template.html", "component-isolated-view.js", "component-native-bridge.js"):
        value = (fixed / name).read_text(encoding="utf-8")
        if "/publisher-mcp" in value or "edit-content" in value:
            raise ValueError("Private scaffold: " + name)
        (stage / name).write_text(value, encoding="utf-8")
