#!/usr/bin/env python3
"""Fast local native Gallery preview. Never publishes or modifies docs/."""
import argparse
import hashlib
import http.server
import socketserver
import sys
import tempfile
import webbrowser
from functools import partial
from pathlib import Path
from urllib.parse import quote, urlsplit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(HERE))
from build import build as build_page
from build_native_gallery_preview import build as build_gallery, TEMPLATE_BLOB

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--object", default="Value")
    ap.add_argument("--port", type=int, default=0)
    ap.add_argument("--no-open", action="store_true")
    args = ap.parse_args()
    with tempfile.TemporaryDirectory(prefix="triangle-preview-") as tmp:
        out = Path(tmp)
        raw = (ROOT / "Applications/Triangle Gallery/Triangle Gallery.template").read_bytes().replace(b"\r\n", b"\n")
        blob = hashlib.sha1(("blob " + str(len(raw)) + "\0").encode() + raw).hexdigest()
        if blob != TEMPLATE_BLOB:
            raise ValueError("Gallery template no longer matches pinned source")
        (out / "index.html").write_text(build_page(False), encoding="utf-8")
        (out / "component.html").write_text(build_page(True), encoding="utf-8")
        (out / "gallery.html").write_text(build_gallery(raw.decode("utf-8")), encoding="utf-8")
        class Handler(http.server.SimpleHTTPRequestHandler):
            def do_GET(self):
                route = urlsplit(self.path).path
                if route.startswith("/Personal-Tools/Triangles/"):
                    name = route.rsplit("/", 1)[-1]
                    if name in ("gallery.html", "component.html", "index.html"):
                        self.path = "/" + name
                return super().do_GET()
            def end_headers(self):
                self.send_header("Cache-Control", "no-store")
                super().end_headers()
        with socketserver.TCPServer(("127.0.0.1", args.port), partial(Handler, directory=str(out))) as server:
            url = f"http://127.0.0.1:{server.server_address[1]}/Personal-Tools/Triangles/gallery.html?category=Terminal+Objects&q={quote(args.object)}"
            print("LOCAL PREVIEW:", url, flush=True)
            print("Ctrl+C to stop. No production publication.", flush=True)
            if not args.no_open:
                webbrowser.open(url)
            try:
                server.serve_forever()
            except KeyboardInterrupt:
                pass

if __name__ == "__main__":
    main()
