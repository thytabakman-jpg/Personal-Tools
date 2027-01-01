#!/usr/bin/env python3
"""Qualify exact standalone, native component and Drawing Library release bytes."""
import argparse
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from release_source import build_standalone_page, build_component_page, source_revision
from build_native_gallery_preview import build, TEMPLATE_BLOB
from qualify_triangle_public_export import audit_html

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, required=True)
    parser.add_argument("--template", type=Path, required=True)
    args = parser.parse_args()
    root = args.directory
    template = args.template.read_bytes().replace(b"\r\n", b"\n")
    blob = hashlib.sha1(("blob " + str(len(template)) + "\0").encode() + template).hexdigest()
    assert blob == TEMPLATE_BLOB, "Unreviewed gallery template"
    expected = {
        "index.html": build_standalone_page(),
        "component.html": build_component_page(),
        "gallery.html": build(template.decode("utf-8")),
    }
    files = {
        name: audit_html((root/name).read_bytes(), value, renderer=(name != "gallery.html"))
        for name, value in expected.items()
    }
    assert '/Personal-Tools/Triangles/component.html' in expected["gallery.html"]
    assert "Private native renderer" not in expected["gallery.html"]
    assert 'triangle-test-snapshot' not in expected["component.html"], "Test hook leaked"
    receipt = {
        "schema": "triangle-native-library-release-v1",
        "source_revision": source_revision(),
        "template_git_blob": blob,
        "public_data_gate": "passed",
        "files": files,
    }
    (root/"release.json").write_bytes((json.dumps(receipt, indent=2) + "\n").encode("utf-8"))
    print("PUBLIC RELEASE DATA GATE PASSED", json.dumps(receipt))

if __name__ == "__main__":
    main()
