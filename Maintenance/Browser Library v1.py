#!/usr/bin/env python3
"""Isolated Chromium smoke tests for the live Drawing Library.

Uses a fresh temporary browser profile, never the owner's stored edits.
Requires pip install playwright and a local Chromium/Chrome executable.
"""
import os
import shutil
import sys
from playwright.sync_api import sync_playwright

URL = os.environ.get("LIBRARY_URL", "https://thytabakman-jpg.github.io/Personal-Tools/")
CHROME = next((p for p in [os.environ.get("CHROME_PATH"), shutil.which("google-chrome"),
    shutil.which("chromium"), shutil.which("chromium-browser")] if p), None)
if not CHROME:
    raise SystemExit("No Chrome/Chromium executable; browser tests cannot run.")

def visible_cards(page):
    return page.locator("main#g article.c:visible")

def check(condition, message):
    if not condition:
        raise AssertionError(message)
    print("PASS:", message, flush=True)

with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=True, executable_path=CHROME,
        args=["--no-sandbox", "--disable-dev-shm-usage"])
    context = browser.new_context(viewport={"width": 1280, "height": 800},
        service_workers="block")
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    response = page.goto(URL, wait_until="domcontentloaded", timeout=60000)
    check(response is not None and response.status == 200, "Drawing Library page loads")
    page.locator("#fl button.filter-btn").first.wait_for(timeout=60000)
    check(visible_cards(page).count() > 0, "Default view contains drawings")
    check(page.locator("#fl button[data-tab='combined-people']").count() == 1,
        "Combined People navigation exists")
    page.locator("#fl button[data-tab='combined-people']").click()
    check(visible_cards(page).count() > 0, "Combined People contains drawings")
    q2 = page.locator("main#g article.c[data-file='combined-people-q2-v3.svg']")
    check(q2.count() == 1, "Question 2 Combined Front Runner appears exactly once")
    check(q2.is_visible(), "Question 2 Combined Front Runner is visible")
    q2_source = q2.get_attribute("data-file")
    check(q2_source == "combined-people-q2-v3.svg", "Question 2 uses the canonical SVG identity")
    # Navigate across subject and question views without resetting the page.
    for tab in ("people", "feedback", "all-answers", "combined-people"):
        button = page.locator(f"#fl button[data-tab='{tab}']")
        if button.count():
            button.click()
            check(button.get_attribute("aria-selected") == "true", f"{tab} navigation works")
    question = page.locator("#questionFilters button.filter-btn").first
    check(question.count() > 0, "Question views are populated")
    page.locator("#questionsSection summary").click()
    question.click()
    check(question.get_attribute("aria-selected") == "true", "Question navigation works")
    page.locator("#fl button[data-tab='combined-people']").click()
    card = visible_cards(page).first
    file_name = card.get_attribute("data-file")
    check(bool(file_name), "Card identity available")
    # Status and edited SVG content are written only in this isolated browser context.
    card.locator("button", has_text="Looks good").first.click(force=True)
    status = page.evaluate("JSON.parse(localStorage.getItem('drawings') || '{}')")
    check(status.get(file_name) == "ok", "Status saved in browser storage")
    page.reload(wait_until="domcontentloaded", timeout=60000)
    page.locator("#fl button.filter-btn").first.wait_for(timeout=60000)
    status = page.evaluate("JSON.parse(localStorage.getItem('drawings') || '{}')")
    check(status.get(file_name) == "ok", "Status survives refresh")
    check(page.locator("#fl button[data-tab='combined-people']").get_attribute("aria-selected") == "true",
        "Refresh defaults to Combined People")
    # Real editor save, not a direct localStorage injection.
    card = visible_cards(page).first
    toggle = card.locator("button.compact-actions-toggle")
    if toggle.is_visible():
        toggle.click()
    card.locator("button", has_text="Edit SVG").first.click()
    panel = page.locator(".open").filter(has=page.locator("textarea")).first
    panel.wait_for(timeout=30000)
    textarea = panel.locator("textarea").first
    svg = textarea.input_value()
    check("<svg" in svg, "SVG editor loads source")
    # Preserve content exactly; this verifies save and reload without altering the artwork.
    textarea.fill(svg)
    panel.locator("button", has_text="Save").first.click(force=True)
    page.wait_for_timeout(500)
    edits = page.evaluate("JSON.parse(localStorage.getItem('drawing-svg-edits-v2') || '{}')")
    check(bool(edits), "SVG edit saved in isolated browser storage")
    page.reload(wait_until="domcontentloaded", timeout=60000)
    check(bool(page.evaluate("Object.keys(JSON.parse(localStorage.getItem('drawing-svg-edits-v2') || '{}')).length")),
        "SVG edit survives refresh")
    check(not errors, "No uncaught JavaScript exceptions: " + "; ".join(errors[:3]))
    context.close()
    mobile = browser.new_context(viewport={"width": 390, "height": 844},
        is_mobile=True, has_touch=True, device_scale_factor=2, service_workers="block")
    page = mobile.new_page()
    page.goto(URL, wait_until="domcontentloaded", timeout=60000)
    page.locator("#sidebarToggle").wait_for(timeout=60000)
    sidebar = page.locator("#librarySidebar")
    if sidebar.is_hidden():
        page.locator("#sidebarToggle").click()
    check(sidebar.is_visible(), "Mobile sidebar opens")
    # Dispatch a real touch event pair to the swipe handler (not a mouse click).
    page.evaluate("""() => {
      const el=document.getElementById('librarySidebar');
      const start=new Touch({identifier:7,target:el,clientX:310,clientY:300});
      const end=new Touch({identifier:7,target:el,clientX:90,clientY:310});
      el.dispatchEvent(new TouchEvent('touchstart',{bubbles:true,touches:[start],changedTouches:[start]}));
      el.dispatchEvent(new TouchEvent('touchend',{bubbles:true,touches:[],changedTouches:[end]}));
    }""")
    check(sidebar.is_hidden(), "Mobile left-swipe closes sidebar")
    combined_mobile = page.locator("#fl button[data-tab='combined-people']")
    check(combined_mobile.count() == 1, "Mobile Combined People tab exists")
    page.locator("#sidebarToggle").click()
    check(sidebar.is_visible(), "Mobile sidebar reopens with button")
    check(page.locator(".library-header").evaluate(
        "(el) => getComputedStyle(el).position") == "static",
        "Mobile Library header scrolls with page")
    page.locator("#object3dFilters").evaluate("(el) => { el.closest('details').open = true; }")
    terminal = page.locator("#object3dFilters button[data-tab='3d-terminal']")
    check(terminal.count() == 1, "Mobile Terminal Objects category exists")
    terminal.click()
    frame = page.locator("iframe[title='Interactive Triangle object gallery']")
    frame.wait_for(timeout=60000)
    page.wait_for_function("""() => {
      const f=document.querySelector('iframe[title="Interactive Triangle object gallery"]');
      return f && f.contentDocument?.documentElement.classList.contains('embedded-gallery');
    }""", timeout=60000)
    check(frame.evaluate("""f => getComputedStyle(
        f.contentDocument.querySelector('header')).display === 'none'"""),
        "Embedded mobile Gallery hides duplicate navigation")
    check(frame.evaluate("""f => {
        const d=f.contentDocument;
        return d.querySelector('link[href="Triangle%20Gallery%20Presentation.css"]') !== null;
    }"""), "Gallery presentation CSS loads independently of renderer")
    mobile.close()
    browser.close()
print("BROWSER REGRESSION PASSED", flush=True)
