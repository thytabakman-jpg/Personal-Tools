"""Prepare a qualified, non-publishing Triangles release candidate.

Entry point: main() via ``python Applications/Triangles/tools/prepare_release.py
--output <new-directory>`` (pass the command on one line).

Inputs: canonical source renderer, qualified Gallery template and catalogue.
Outputs: candidate HTML pages, catalogue, hashes and release receipt.
Verification: native component browser suite, public-data audit and rollback data.
Boundary: never writes into docs/Triangles or publishes a live release.
Pedagogy/release contract: the candidate is checked as a coherent standalone,
component and Gallery trio. Source-level 3D improvements are not proof of
visual teaching quality; verify rendered terminal semantics and camera parity
before claiming a visual pass. The receipt records qualification, not pedagogy.
Owner: Applications/Triangles/README.md documents the publication procedure.
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from release_source import source_revision, build_component_page, build_standalone_page
from build_native_gallery_preview import build, TEMPLATE_BLOB
from triangle_release_catalogue import catalogue
from qualify_triangle_public_export import audit_html

ROOT = Path(__file__).resolve().parents[3]
APP = Path(__file__).resolve().parents[1]

def candidate_output():
    """Parse and validate the isolated output destination."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    out = args.output.resolve()
    if out.exists():
        raise ValueError("Use a new output directory")
    if out.is_relative_to(ROOT / "docs"):
        raise ValueError("Never stage into published docs")
    return out


def assemble_pages(out):
    """Validate source inputs, assemble pages and audit public data."""
    template = (ROOT / "Applications/Triangle Gallery/Triangle Gallery.template").read_bytes().replace(b"\r\n", b"\n")
    blob = hashlib.sha1(("blob " + str(len(template)) + "\0").encode() + template).hexdigest()
    if blob != TEMPLATE_BLOB:
        raise ValueError("Unreviewed Gallery template: " + blob)
    pages = {"index.html": build_standalone_page(), "component.html": build_component_page(), "gallery.html": build(template.decode("utf-8"))}
    out.mkdir(parents=True)
    files = {}
    for name, page in pages.items():
        raw = page.encode("utf-8")
        (out / name).write_bytes(raw)
        files[name] = audit_html(raw, page, renderer=name != "gallery.html")
    return files, blob


def qualify_browser(out):
    """Run the existing integration harness against the candidate pages."""
    cat = out / "catalogue.json"
    cat.write_text(json.dumps(catalogue(), ensure_ascii=False), encoding="utf-8")
    subprocess.run(["node", str(APP / "tests/test_triangle_component_browser.mjs"), str(out / "component.html"), source_revision(), str(out / "index.html"), str(cat), str(out / "gallery.html")], check=True)
    

def capture_rollback(out):
    """Preserve verified previous release bytes for recovery."""
    rollback = ROOT / "docs/Triangles"
    # Read canonical Git bytes, not Windows checkout-translated HTML.
    rollback_revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    def old_bytes(name):
        return subprocess.check_output(["git", "show", rollback_revision + ":docs/Triangles/" + name], cwd=ROOT)
    old = json.loads(old_bytes("release.json"))
    backup = out / "rollback"
    backup.mkdir()
    for name, entry in old["files"].items():
        raw = old_bytes(name)
        print("Rollback", name, "git", hashlib.sha256(raw).hexdigest(), "checkout", hashlib.sha256((rollback / name).read_bytes()).hexdigest())
        if len(raw) != entry["bytes"] or hashlib.sha256(raw).hexdigest() != entry["sha256"]:
            raise ValueError("Rollback artifact mismatch: " + name)
        (backup / name).write_bytes(raw)
    (backup / "release.json").write_bytes(old_bytes("release.json"))
    (out / "rollback.json").write_text(json.dumps({"git_revision": rollback_revision, "release": old}, indent=2), encoding="utf-8")
    

def main():
    out = candidate_output()
    files, blob = assemble_pages(out)
    qualify_browser(out)
    capture_rollback(out)
    receipt = {"schema": "triangle-native-library-release-v1", "source_revision": source_revision(), "template_git_blob": blob, "public_data_gate": "passed", "files": files}
    (out / "release.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print("INDEPENDENT RELEASE QUALIFIED", json.dumps(receipt))

if __name__ == "__main__":
    main()
