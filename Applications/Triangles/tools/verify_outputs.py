#!/usr/bin/env python3
"""Verify generated Triangle pages without publishing or external dependencies."""
import argparse
import re
from pathlib import Path

def verify(folder: Path) -> None:
    standalone = (folder / "index.html").read_text(encoding="utf-8")
    component = (folder / "component.html").read_text(encoding="utf-8")
    for name, page in (("standalone", standalone), ("component", component)):
        for required in ('<canvas', 'id="space"', 'id="triangleVisualData"', 'id="companionTabsData"', 'Tzvi’s Triangles'):
            if required not in page:
                raise AssertionError(f"{name}: missing {required}")
        if re.search(r"{{[A-Z][A-Z_]+}}", page):
            raise AssertionError(f"{name}: unresolved template placeholder")
        if 'classList.add("study-mode")' in page:
            raise AssertionError(f"{name}: still opens in Study Guide mode")
        for forbidden in ("publisher-mcp", "edit-content", "Limits-of-Justification"):
            if forbidden.lower() in page.lower():
                raise AssertionError(f"{name}: private boundary {forbidden}")
    if 'data-triangle-component="true"' not in component:
        raise AssertionError("component: component flag absent")
    if not re.search(r'<meta name="triangle-component-source" content="[0-9a-f]{40}"/>', component):
        raise AssertionError("component: missing valid source revision")
    if 'data-triangle-component="true"' in standalone:
        raise AssertionError("standalone: incorrectly marked as component")
    if 'dataset.obsOutput="true"' not in standalone:
        raise AssertionError("standalone: OBS query handling missing")
    if 'installNativeTriangleComponentBridge' not in component:
        raise AssertionError("component: native bridge missing")
    if 'installNativeTriangleComponentBridge' in standalone:
        raise AssertionError("standalone: embedded bridge leaked")
    print("Generated Triangle page structure verified (not browser interaction).")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    verify(parser.parse_args().folder)
