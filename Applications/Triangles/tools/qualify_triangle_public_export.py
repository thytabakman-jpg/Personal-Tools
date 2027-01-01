#!/usr/bin/env python3
"""Fail-closed public release gate for the exact generated standalone HTML."""
import argparse
import hashlib
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from release_source import build_standalone_page, source_revision

PUBLIC_HOSTS = {
    "doi.org", "pmc.ncbi.nlm.nih.gov", "www.nature.com", "dictionary.apa.org",
    "pubmed.ncbi.nlm.nih.gov", "plato.stanford.edu", "cancercontrol.cancer.gov",
    "www.sciencedirect.com", "www.w3.org", "scholars.duke.edu",
    "thytabakman-jpg.github.io",
}
PRIVATE_MARKERS = (
    "github.com/thytabakman-jpg/", "/publisher-mcp", "replace_educational_text",
    "edit-content", 'id="pbRoot"', 'id="pbNav"', 'id="pbCompanionHost"',
    'data-pb-unit="host-sync"', 'data-pb-unit="mirror-watchdog"',
    'id="triangle-purple-book-bridge"', 'id="studyModeSwitch"',
)

class PublicShell(HTMLParser):
    def __init__(self):
        super().__init__()
        self.data_ids = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "script":
            assert not attrs.get("src"), "External executable dependency"
            if attrs.get("type") == "application/json":
                self.data_ids.append(attrs.get("id"))
        # The existing visual-gallery frame has no external source; input.js
        # fills it exclusively with the bundled terminalReviewHTML via srcdoc.
        if tag == "iframe":
            assert attrs == {"id": "visualGalleryFrame", "title": "Animated visual model gallery"}, "Unreviewed iframe"
        assert tag not in ("object", "embed"), "External embedded document"

    handle_startendtag = handle_starttag

def audit_html(raw, expected, *, renderer=True):
    page = raw.decode("utf-8")
    assert raw == expected.encode("utf-8"), "Artifact differs from canonical export"
    for marker in PRIVATE_MARKERS:
        assert marker.lower() not in page.lower(), "Private marker: " + marker
    for pattern in (r"\b(?:gh[pousr]_|github_pat_|sk-proj-|AKIA)[A-Za-z0-9_]{16,}",
                    r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
                    r"\b[A-Za-z]:[\\/]+Users[\\/]+[^\\/]+",
                    r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"):
        assert not re.search(pattern, page), "Unreviewed credential, address or local path"
    shell = PublicShell()
    shell.feed(page)
    shell.close()
    assert sorted(shell.data_ids) == (["companionTabsData", "triangleVisualData"] if renderer else [])
    hosts = set()
    for match in re.finditer(r"https?://[A-Za-z0-9.-]+", page, re.I):
        host = urlsplit(match.group()).hostname
        hosts.add(host)
    assert hosts <= PUBLIC_HOSTS, "Unreviewed public URL hosts: " + ", ".join(sorted(hosts - PUBLIC_HOSTS))
    return {"sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw), "url_hosts": sorted(hosts)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--html", type=Path, required=True)
    parser.add_argument("--receipt", type=Path, required=True)
    args = parser.parse_args()
    raw = args.html.read_bytes()
    page = raw.decode("utf-8")
    assert raw == build_standalone_page().encode("utf-8"), "Artifact differs from canonical export"
    result = audit_html(raw, build_standalone_page())
    receipt = {
        "schema": "triangle-public-release-v1",
        "source_revision": source_revision(),
        "html_sha256": hashlib.sha256(raw).hexdigest(),
        "bytes": len(raw),
        "public_data_gate": "passed",
        "url_hosts": result["url_hosts"],
        "physical_obs": "not tested",
    }
    args.receipt.write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    print("PUBLIC DATA GATE PASSED", json.dumps(receipt))

if __name__ == "__main__":
    main()
