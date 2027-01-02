"""Verify the deployed Gallery uses the live, revision-pinned native Canvas."""
import json
import shutil
import time
import urllib.request
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from playwright.sync_api import sync_playwright

BASE = "https://thytabakman-jpg.github.io/Personal-Tools/"
REVISION = json.loads(Path("docs/Triangles/release.json").read_text())["source_revision"]
# A source-push check may start just before the Pages deployment. Never test stale renderer bytes.
for attempt in range(40):
    try:
        with urllib.request.urlopen(BASE + "Triangles/release.json", timeout=12) as response:
            if json.load(response)["source_revision"] == REVISION:
                break
    except Exception:
        pass
    if attempt == 39:
        raise RuntimeError("Qualified native Triangle release not live")
    time.sleep(5)

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=shutil.which("google-chrome") or shutil.which("chromium"), headless=True)
    page = browser.new_page(viewport={"width":1440,"height":1000})
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    # Pages can publish the receipt and Gallery HTML at different moments.
    # Reload the actual page until the iframe revision matches the receipt.
    for deployment_attempt in range(24):
        page.goto(BASE + "Triangle%20Gallery.html?release_check=" + str(deployment_attempt), wait_until="domcontentloaded")
        page.wait_for_function("typeof window.gallerySetFilter === 'function' && document.querySelectorAll('.card').length === 71")
        page.wait_for_function("document.querySelectorAll('.card iframe').length >= 3")
        matched = page.evaluate("""revision => {
          const frames=[...document.querySelectorAll('.card iframe')];
          return frames.length>=3 && frames.slice(0,3).every(f =>
            new URL(f.src).searchParams.get('revision') === revision);
        }""", REVISION)
        if matched:
            break
        time.sleep(5)
    else:
        raise AssertionError("Published Gallery HTML is stale relative to qualified Triangle release")
    def painted(frame):
        frame.wait_for_url("**/Triangles/component.html?*", wait_until="domcontentloaded")
        assert urlsplit(frame.url).path == "/Personal-Tools/Triangles/component.html"
        assert parse_qs(urlsplit(frame.url).query)["revision"] == [REVISION]
        assert frame.locator('meta[name="triangle-component-source"]').get_attribute("content") == REVISION
        frame.wait_for_function("""() => {const c=document.querySelector('#space'); if(!c||!c.width||!c.height)return false;
         const d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;
         let count=0; for(let i=3;i<d.length;i+=4)if(d[i]&&++count>100)return true; return false;}""")
    frames = page.locator(".card iframe")
    for i in range(3):
        frame = frames.nth(i).element_handle().content_frame()
        painted(frame)
    # Verify object identity at the transport boundary, not just iframe count.
    # The same identity in every frame is a release-blocking Gallery defect.
    identities = [parse_qs(urlsplit(frames.nth(i).get_attribute("src")).query).get("componentId", []) for i in range(3)]
    assert len({tuple(identity) for identity in identities}) == 3, f"Gallery reused one component identity: {identities}"
    # A valid componentId is not enough: different objects must paint
    # distinct native pixels. Compare stable, paused first-frame outputs.
    signatures = []
    for i in (0, 2):
        frame = frames.nth(i).element_handle().content_frame()
        signatures.append(frame.evaluate("""() => {
          const c=document.querySelector('#space');
          const pixels=c.getContext('2d').getImageData(0,0,c.width,c.height).data;
          let h=2166136261;
          for(let k=0;k<pixels.length;k+=4) {
            h=Math.imul(h ^ pixels[k],16777619);
            h=Math.imul(h ^ pixels[k+1],16777619);
            h=Math.imul(h ^ pixels[k+2],16777619);
            h=Math.imul(h ^ pixels[k+3],16777619);
          }
          return h >>> 0;
        }"""))
    assert len(set(signatures)) == 2, f"Psychology and Is painted identical pixels: {signatures}"
    page.evaluate("window.gallerySetFilter('Terminal Objects','Necessity','')")
    card = page.locator(".card:not([hidden])").filter(has_text="Necessity").first
    card.get_by_role("button",name="Inspect").click()
    inspector = page.locator("#inspectCanvas iframe")
    inspector.wait_for()
    painted(inspector.element_handle().content_frame())
    page.locator("#closeInspector").click()
    page.locator("#inspectCanvas iframe").wait_for(state="detached")
    assert page.locator("#inspectCanvas iframe").count() == 0
    assert not errors, errors
    assert not page.evaluate("window.galleryStats.errors"), page.evaluate("window.galleryStats.errors")
    print("LIVE NATIVE GALLERY VERIFIED: 71-card catalogue, simultaneous native canvases, revision-pinned inspector, and disposal")
    browser.close()
