#!/usr/bin/env python3
"""Verify public Drawing Library artwork is fetchable from the live Study Guide origin.

Isolated headless Chrome; read-only cross-origin request. Does not touch Study Guide state.
"""
import os
import shutil
from playwright.sync_api import sync_playwright

SITE = "https://tzvis-study-guide.victoriouslarch1.chatgpt.site/"
ASSET = "https://thytabakman-jpg.github.io/Personal-Tools/Drawings/People%20-%20Aaron%20Beck%20v1.svg"
CHROME = next((p for p in (os.environ.get("CHROME_PATH"), shutil.which("google-chrome"),
    shutil.which("chromium")) if p), None)
if not CHROME:
    raise SystemExit("Chrome/Chromium is unavailable")
with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True, executable_path=CHROME,
        args=["--no-sandbox", "--disable-dev-shm-usage"])
    page = browser.new_page()
    response = page.goto(SITE, wait_until="domcontentloaded", timeout=45000)
    if response is None or response.status != 200:
        raise SystemExit(f"Study Guide origin unavailable: {response.status if response else 'no response'}")
    result = page.evaluate("""async url => {
      try {
        const response = await fetch(url, {cache:'no-store'});
        const text = await response.text();
        const doc = new DOMParser().parseFromString(text,'image/svg+xml');
        return {ok:response.ok,status:response.status,svg:doc.documentElement.localName==='svg',
                invalid:!!doc.querySelector('parsererror'),bytes:text.length};
      } catch (error) {return {error:String(error)}}
    }""", ASSET)
    print("Cross-origin result:", result, flush=True)
    if not result.get("ok") or not result.get("svg") or result.get("invalid"):
        raise SystemExit("Study Guide origin cannot fetch valid Drawing Library SVG")
    browser.close()
print("PASS: live Study Guide origin fetches canonical public artwork", flush=True)
