#!/usr/bin/env python3
"""Fail-closed Triangle source copier for the isolated migration branch.

This tool deliberately does not certify or publish an incomplete application.
Private ICC checkout is only an input; nothing from it is pushed directly.
"""
import argparse
import json
import re
import shutil
from public_export import prepare
import subprocess
import sys
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--source", required=True, type=Path)
    ap.add_argument("--destination", required=True, type=Path)
    args = ap.parse_args()
    source = args.source.resolve()
    destination = args.destination.resolve()
    if not (source / "Projects/Study Guide/Deployment/src/triangle/manifest.json").is_file():
        raise SystemExit("Private source manifest missing; nothing copied")
    manifest = json.loads((source / "Projects/Study Guide/Deployment/src/triangle/manifest.json").read_text(encoding="utf-8"))
    if not isinstance(manifest.get("js"), list) or not isinstance(manifest.get("css"), list):
        raise SystemExit("Unexpected manifest")
    fixed = {
        "components/bundle-prefix.css", "components/bundle-prefix.js",
        "components/runtime/bootstrap.js", "components/model/object-registry.js",
        "components/model/visual-definitions.js", "components/model/detail-topology.js",
        "components/bundle-suffix.js",
    }
    # Public-source clearance is an allowlist, not a blanket copy of ICC folders.
    # A private link or privileged editor path halts the transfer before a commit.
    candidates = list(dict.fromkeys(manifest["css"] + manifest["js"]))
    candidates += [
        "markup/brand.html", "markup/toolbar-navigation.html",
        "markup/toolbar-controls.html", "markup/settings.html",
        "markup/map.html", "markup/stage-controls.html",
        "markup/companion.html", "markup/footer.html", "markup/dialogs.html",
    ]
    forbidden = re.compile(
        r"publisher-mcp|edit-content|Limits-of-Justification|"
        r"gh[pousr]_[A-Za-z0-9]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY-----",
        re.IGNORECASE,
    )
    copied = 0
    (destination / "staged").mkdir(parents=True, exist_ok=True)
    (destination / "staged/manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    for relative in dict.fromkeys(candidates):
        p = Path(relative)
        if p.is_absolute() or ".." in p.parts or "\\\\" in relative:
            raise SystemExit("Unsafe manifest path")
        root = ("Deployment/src/triangle" if relative in fixed else "Resources/triangle")
        original = source / "Projects/Study Guide" / root / p
        if not original.is_file():
            raise SystemExit(f"Missing source: {relative}")
        content = original.read_text(encoding="utf-8")
        if forbidden.search(content):
            raise SystemExit(f"Public source review required: {relative}")
        target = destination / "staged" / p
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")
        copied += 1
    prepare(source, destination)
    # No commit until a destination-owned builder and actual smoke tests exist.
    # An incomplete staged copy is not a finished migration.
    build = destination / "tools" / "build.py"
    if not build.is_file():
        raise SystemExit(
            f"Copied {copied} reviewed files to local staging, but independent "
            "builder is not installed. Refusing to commit or declare Job 1 complete."
        )
    subprocess.run([sys.executable, str(build), "--verify"], check=True)
    print(f"Qualified {copied} public Triangle sources")

if __name__ == "__main__":
    main()
