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
    result = page.evaluate("""async () => {
      if (typeof sgNativeSvgFrame !== 'function') {
        return {available:false, reason:'Study Guide live renderer not exposed on this page'};
      }
      const host=document.createElement('div');
      host.style.cssText='position:absolute;left:-10000px;width:300px;height:200px';
      document.body.append(host);
      const source='Drawings/People - Aaron Beck v1.svg';
      const stored='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 50" data-library-source="'+source+'"><text>STORED FALLBACK</text></svg>';
      const shown=sgNativeSvgFrame(stored,host);
      const frame=host.querySelector('iframe');
      if (!shown || !frame) return {available:true,shown,frame:!!frame};
      let current=frame;
      for(let i=0;i<80;i++){
        current=host.querySelector('iframe');
        if(current && current.srcdoc && !current.srcdoc.includes('STORED FALLBACK')) break;
        await new Promise(resolve=>setTimeout(resolve,100));
      }
      const result={available:true,shown,replaced:current!==frame,
        loaded:!!current?.srcdoc&&!current.srcdoc.includes('STORED FALLBACK'),
        valid:!!current?.srcdoc&&current.srcdoc.includes('<svg')};
      host.remove();
      return result;
    }""")
    print("Study Guide live SVG renderer:", result, flush=True)
    if not result.get("available") or not result.get("shown") or not result.get("loaded") or not result.get("valid"):
        raise SystemExit("Study Guide live renderer did not replace the fallback with current Library art")
    browser.close()
print("PASS: live Study Guide origin fetches canonical public artwork", flush=True)
