#!/usr/bin/env python3
"""Generate a private native viewer catalogue; never publish from this command."""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from release_source import S, export_visuals, source_revision, build_component_page, build_standalone_page


def catalogue():
    graph, _ = json.JSONDecoder().raw_decode(
        S("triangle", "components/model/graph.js").split("const data = ", 1)[1].lstrip())
    visuals = json.loads(export_visuals())
    records = []
    for space, model in graph.items():
        records.append({"id": "space:" + space, "kind": "space", "space": space,
                        "name": model.get("name", space)})
        for node in model["nodes"]:
            records.append({"id": f"node:{space}:{node}", "kind": "node", "space": space, "name": node})
        for edge in model.get("relationships", []):
            records.append({"id": f"edge:{space}:{edge['a']}:{edge['b']}", "kind": "edge",
                            "space": space, "name": edge["label"]})
    records.append({"id": "group:Ought:Four", "kind": "group", "space": "Ought", "name": "Four"})
    for key, record in visuals["detailObjects"].items():
        parent = record["parent"]
        if parent != "Ought":
            raise ValueError("Native detail export requires new parent qualification: " + key)
        records.append({"id": f"detail:{parent}:{key}", "kind": "detail", "space": parent, "name": key})
    assert len({r["id"] for r in records}) == len(records)
    return {"schema": 1, "source_revision": source_revision(), "public_bundle_qualified": False, "records": records}


def audit():
    """Check concrete export boundaries; flag release work without claiming content clearance."""
    component, standalone = build_component_page(), build_standalone_page()
    for page in (component, standalone):
        for marker in ("Limits-of-Justification", "/publisher-mcp", "replace_educational_text",
                       'id="pbRoot"', 'id="pbNav"', "const SG_COMPONENTS="):
            assert marker not in page, "Forbidden export dependency: " + marker
        for pattern in (r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----",
                        r"gh[pousr]_[A-Za-z0-9]{30,}", r"github_pat_[A-Za-z0-9_]{40,}"):
            assert not re.search(pattern, page), "Potential credential in export"
    scoped = json.loads(S("triangle", "public-companion-tabs.json"))["triangle"]
    serialized = json.dumps(scoped, ensure_ascii=False)
    drawings = sorted(set(re.findall(r'Drawings/[^"\\\s<>]+\.svg', serialized)))
    print("Public Drawing Library SVG references:", len(drawings))
    for drawing in drawings:
        print("  " + drawing)
    print("Release gate: review content authorship and sources; inspect physical OBS; no publish action")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = catalogue()
    audit()
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    for kind in sorted({record["kind"] for record in result["records"]}):
        print(kind + ": " + str(sum(record["kind"] == kind for record in result["records"])))
    print("Catalogue records:", len(result["records"]))


if __name__ == "__main__":
    main()
