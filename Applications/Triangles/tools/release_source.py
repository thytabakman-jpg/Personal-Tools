"""Local source adapter for the existing native release tools."""
from build import read, build, ROOT
import subprocess

def S(scope, path):
    if scope != "triangle":
        raise ValueError("Unexpected source scope: " + scope)
    return read(path)

def source_revision():
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()

def export_visuals():
    return read("data/visuals.json")

def build_component_page():
    return build(True)

def build_standalone_page():
    return build(False)
