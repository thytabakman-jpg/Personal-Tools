#!/usr/bin/env python3
"""Build the complete static Drawing Library in an isolated output directory.

Original public paths are preserved. Generated artwork and support copies are
recreated from canonical sources even when a checkout still has tracked mirrors.
The source checkout is never modified.
"""
import argparse
import hashlib
import json
import os
import pathlib
import runpy
import shutil
import subprocess
import sys
import tempfile

REPO = pathlib.Path(__file__).resolve().parents[2]
MANIFEST = pathlib.Path(__file__).with_name("source-ownership.json")

def source_locations():
    """Resolve existing canonical paths from the source ownership contract."""
    contract = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if contract.get("schema_version") != 1:
        raise SystemExit("Unsupported Drawing Library ownership schema")
    families = {item["id"]: item for item in contract["families"]}
    if len(families) != len(contract["families"]):
        raise SystemExit("Duplicate ownership family")
    def resolve(key):
        relative = pathlib.PurePosixPath(families[key]["source_path"])
        if relative.is_absolute() or ".." in relative.parts:
            raise SystemExit(f"Unsafe source path for {key}")
        path = (REPO / relative).resolve()
        if not path.is_relative_to(REPO) or not path.exists():
            raise SystemExit(f"Invalid canonical source for {key}: {path}")
        return path
    docs = REPO / "docs"
    runtime = resolve("library-runtime")
    catalogues = resolve("catalogues-and-mappings")
    templates = resolve("templates")
    if not (templates / "Composition Templates" / "Reuse Example v1.svg").is_file() or not (templates / "Feedback Templates" / "Stop Sign Template v1.svg").is_file():
        raise SystemExit("Missing canonical composition or feedback template")
    if not (runtime / "index.html").is_file() or not (catalogues / "Question Card Map v1.json").is_file():
        raise SystemExit("Incomplete application-owned runtime or catalogues")
    if resolve("library-scripts") != pathlib.Path(__file__).resolve().parent / "tools":
        raise SystemExit("Library tools ownership mismatch")
    if resolve("artwork-drawings") != docs / "Drawings":
        raise SystemExit("Artwork source relocation requires staging support")
    if resolve("artwork-feedback") != docs / "Feedback":
        raise SystemExit("Feedback source relocation requires staging support")
    if resolve("builder") != pathlib.Path(__file__).resolve():
        raise SystemExit("Builder ownership mismatch")
    return docs, runtime, catalogues, templates, resolve("workshop"), resolve("triangle-gallery")

DOCS, RUNTIME_SOURCE, CATALOGUE_SOURCE, TEMPLATE_SOURCE, WORKSHOP_SOURCE, GALLERY_APP = source_locations()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=pathlib.Path)
    args = parser.parse_args()
    output = args.output.resolve()
    if output.exists() or output == DOCS or DOCS in output.parents or output in DOCS.parents:
        parser.error("Output must be a new directory outside the canonical docs tree")
    support = set(runpy.run_path(str(DOCS / "Sync Library v1.py"))["MIRRORS"].values())
    skipped = []
    def ignore(directory, names):
        relative = pathlib.Path(directory).relative_to(DOCS)
        omit = []
        for name in names:
            path = relative / name
            if name == "__pycache__" or name.endswith(".pyc"):
                omit.append(name)
            elif path.as_posix() in support or (
                path.parts[0] == "Artwork" and path.suffix.lower() == ".svg"
            ):
                omit.append(name)
                skipped.append(path)
        return omit
    shutil.copytree(DOCS, output, ignore=ignore)
    # Application-owned editable files become the legacy public URLs in staging.
    # Browser URLs, script order, IDs and localStorage keys are unchanged.
    for name in ["index.html","Library App v1.js","Library Sidebar v1.js","Library Styles v1.css","Library Identity Registry v1.js"]:
        shutil.copyfile(RUNTIME_SOURCE / name, output / name)
    for name in ["Library Catalogue v1.js","People Catalogue v1.js","Feedback Catalogue v1.js","Blank Feedback Catalogue v1.js","Question Card Map v1.json"]:
        shutil.copyfile(CATALOGUE_SOURCE / name, output / name)
    for relative in ("Composition Templates/Reuse Example v1.svg", "Feedback Templates/Stop Sign Template v1.svg"):
        destination = output / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(TEMPLATE_SOURCE / relative, destination)
        if destination.read_bytes() != (TEMPLATE_SOURCE / relative).read_bytes():
            raise SystemExit(f"Template staging differs from canonical source: {relative}")
    # Publish the Workshop from its one canonical application source.
    # Keep both legacy URLs; Sync Library regenerates Workshops/ from this staged original.
    workshop_source = WORKSHOP_SOURCE
    if not workshop_source.is_file():
        raise SystemExit(f"Missing canonical Workshop source: {workshop_source}")
    workshop_public = output / "Exposure Therapy Workshop v1.2.html"
    shutil.copyfile(workshop_source, workshop_public)
    if workshop_public.read_bytes() != workshop_source.read_bytes():
        raise SystemExit("Workshop staged bytes differ from canonical application source")
    for script in ("Sync Library v1.py", "Sync Artwork v1.py"):
        for mode in ("--write", "--check"):
            subprocess.run([sys.executable, str(DOCS / script), mode, "--root", str(output)], check=True)
    # The staged site is generated output: regenerate its browse index after
    # adding/removing canonical artwork, then validate the resulting pages.
    # This never modifies the tracked docs source or the original SVGs.
    tools_env = dict(os.environ, DRAWING_LIBRARY_TOOLS_ROOT=str(pathlib.Path(__file__).resolve().parent / "tools"))
    subprocess.run([sys.executable, str(output / "Prepare Library v1.py"), "--write"], check=True, env=tools_env)
    subprocess.run([sys.executable, str(output / "Prepare Library v1.py"), "--check"], check=True, env=tools_env)
    subprocess.run([sys.executable, str(output / "Check Artwork Mirror v1.py")], check=True, env=tools_env)
    # When pre-migration copies are available, prove each generated file is
    # byte-identical to the existing URL, including every artwork mirror.
    for path in skipped:
        if not (output / path).is_file() or (output / path).read_bytes() != (DOCS / path).read_bytes():
            raise SystemExit(f"Generated URL differs from original tracked copy: {path}")
    gallery_app = GALLERY_APP
    gallery_css = gallery_app / "Triangle Gallery Presentation.css"
    if not gallery_css.is_file():
        raise SystemExit(f"Missing canonical Gallery stylesheet: {gallery_css}")
    shutil.copyfile(gallery_css, output / gallery_css.name)
    if (output / gallery_css.name).read_bytes() != gallery_css.read_bytes():
        raise SystemExit("Staged Gallery stylesheet differs from canonical source")
    # Preserve the last known qualified Gallery when an unrelated Library-only
    # change arrives alongside an unqualified Gallery candidate. The fallback
    # is reconstructed from a pinned, immutable Git commit and independently
    # validated by the same strict Gallery builder; no unchecked HTML is used.
    try:
        subprocess.run([sys.executable, str(gallery_app / "Build Triangle Gallery.py"), "--output", str(output / "Triangle Gallery.html")], check=True)
    except subprocess.CalledProcessError:
        pinned = "18fe4ba5741497ef619258559f7142383b487010"
        names = [
            "docs/Triangles/release.json",
            "docs/Triangles/index.html",
            "docs/Triangles/component.html",
            "docs/Triangles/gallery.html",
            "Applications/Triangle Gallery/Triangle Gallery.template",
            "Applications/Triangle Gallery/Triangle Gallery Presentation.css",
            "Applications/Triangle Gallery/Build Triangle Gallery.py",
        ]
        with tempfile.TemporaryDirectory(prefix="qualified-gallery-") as temp:
            snapshot = pathlib.Path(temp)
            for name in names:
                raw = subprocess.check_output(["git", "show", f"{pinned}:{name}"], cwd=DOCS.parent)
                destination = snapshot / name
                destination.parent.mkdir(parents=True, exist_ok=True)
                destination.write_bytes(raw)
            historical = snapshot / "Applications" / "Triangle Gallery"
            subprocess.run([sys.executable, str(historical / "Build Triangle Gallery.py"), "--output", str(output / "Triangle Gallery.html")], check=True)
            # CSS is part of the pinned presentation; a rejected candidate
            # must never leak new CSS into an older, qualified Gallery.
            shutil.copyfile(historical / "Triangle Gallery Presentation.css", output / gallery_css.name)
        print("PASS: Library-only publication preserved qualified Gallery from", pinned)

    print(f"PASS: staged {len(list(output.rglob('*.svg')))} SVG paths; verified {len(skipped)} previously tracked mirror URLs")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
