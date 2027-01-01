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



def release_status(folder: Path, live_url: str) -> int:
    """Compare editable source, committed Pages release, and live Pages receipt."""
    import json
    import subprocess
    from urllib.error import HTTPError, URLError
    from urllib.request import Request, urlopen

    root = Path(__file__).resolve().parents[3]
    source = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=root, text=True
    ).strip()
    print(f"Current repository commit: {source}")
    local = json.loads((folder / "release.json").read_text(encoding="utf-8"))
    published = local.get("source_revision")
    print(f"Committed Pages release source: {published or 'missing'}")
    # A source revision can precede subsequent documentation-only commits.
    # Compare ancestry, not just string equality, and label this distinction.
    if not published or not re.fullmatch(r"[a-f0-9]{40}", published):
        print("STATUS: INVALID committed release receipt")
        return 2
    try:
        subprocess.run(["git", "merge-base", "--is-ancestor", published, source],
                       cwd=root, check=True, capture_output=True)
    except subprocess.CalledProcessError:
        print("STATUS: Committed release is not an ancestor of current source")
        return 2
    changed = subprocess.check_output(
        ["git", "diff", "--name-only", published, source, "--",
         "Applications/Triangles/src", "Applications/Triangles/tools",
         "Applications/Triangles/tests",
         "Applications/Triangle Gallery/Triangle Gallery.template"],
        cwd=root, text=True
    ).strip()
    print("Source since release: " + ("changed; qualification/publication pending" if changed else "unchanged"))
    try:
        request = Request(live_url.rstrip("/") + "/release.json",
                          headers={"Cache-Control": "no-cache", "User-Agent": "Triangles-release-status"})
        with urlopen(request, timeout=15) as response:
            live = json.load(response)
    except (HTTPError, URLError, TimeoutError, ValueError) as error:
        print(f"Live Pages receipt unavailable: {error}")
        print("STATUS: Cannot verify live publication")
        return 2
    live_source = live.get("source_revision")
    print(f"Live Pages release source: {live_source or 'missing'}")
    if live != local:
        print("STATUS: Live Pages release differs from committed Pages release")
        return 1
    if changed:
        print("STATUS: Live Pages matches committed release; newer source is not published")
        return 1
    print("STATUS: Live receipt matches committed release; source unchanged since release")
    return 0

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("folder", type=Path)
    parser.add_argument("--status", action="store_true", help="Compare source, committed release and live Pages receipt")
    parser.add_argument("--live-url", default="https://thytabakman-jpg.github.io/Personal-Tools/Triangles")
    args = parser.parse_args()
    if args.status:
        raise SystemExit(release_status(args.folder, args.live_url))
    verify(args.folder)
