#!/usr/bin/env python3
"""Browser smoke for the same-origin Main/Emergency Gate Pack transition."""
import argparse
import json
import threading
import time
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright


def hold_gate(page):
    button = page.locator(".nu-pack-gate-button")
    button.wait_for(state="visible", timeout=15000)
    button.evaluate("(el) => el.dispatchEvent(new PointerEvent('pointerdown', {bubbles:true, button:0, pointerType:'touch'}))")
    page.wait_for_timeout(700)
    button.evaluate("(el) => el.dispatchEvent(new PointerEvent('pointerup', {bubbles:true, button:0, pointerType:'touch'}))")
    page.get_by_role("dialog").wait_for(state="visible", timeout=8000)


def confirm(page, name):
    page.get_by_role("dialog").get_by_role("button", name=name).click()
    page.wait_for_timeout(350)


def wait_for_main(page, main_path):
    page.wait_for_function("(path) => location.pathname === path", arg=main_path, timeout=15000)


def take_screenshot(page, path, label):
    page.screenshot(path=str(path), full_page=False, animations="disabled", timeout=10000)
    print(f"[{label}] screenshot: {path.name}", flush=True)


def open_cache(page, name):
    page.evaluate("""async (cacheName) => Promise.race([
      caches.open(cacheName),
      new Promise((_, reject) => setTimeout(() => reject(new Error("CacheStorage timeout")), 5000))
    ])""", name)


def run_context(browser, base_url, output_dir, viewport, label, deep=True):
    mobile = viewport["width"] < 600
    context = browser.new_context(viewport=viewport, is_mobile=mobile, has_touch=mobile)
    page = context.new_page()
    root = base_url.rstrip("/") + "/"
    main_path = urlparse(root).path.rstrip("/") + "/index.html"
    page.set_default_timeout(12000)
    page.set_default_navigation_timeout(15000)
    page.on("pageerror", lambda error: print(f"[{label}] PAGEERROR: {error}", flush=True))
    page.on("console", lambda message: print(f"[{label}] CONSOLE-ERROR: {message.text}", flush=True) if message.type == "error" else None)
    print(f"[{label}] open Main", flush=True)
    page.goto(root + "index.html", wait_until="domcontentloaded", timeout=15000)
    try:
        page.locator(".nu-pack-gate-button").wait_for(state="visible", timeout=15000)
    except Exception as error:
        detail = page.locator("#nu-pack-gate-mount").get_attribute("data-error")
        print(f"[{label}] Gate Pack verification diagnostic: {detail}", flush=True)
        raise RuntimeError(f"Gate Pack button did not appear; verification diagnostic: {detail}") from error
    take_screenshot(page, output_dir / f"{label}-main-home.png", label)

    # Verify Home-only placement through real navigation. Avoid mutating Home active-class
    # in place while runtime observers are attached to page state.
    print(f"[{label}] verify Gate Pack is absent from secondary pages", flush=True)
    page.goto(root + "launcher.html", wait_until="domcontentloaded", timeout=15000)
    assert page.locator(".nu-pack-gate-button").count() == 0, "Gate Pack appeared on Launcher"
    print(f"[{label}] return to canonical Home", flush=True)
    page.goto(root + "index.html", wait_until="domcontentloaded", timeout=15000)
    page.locator(".nu-pack-gate-button").wait_for(state="visible", timeout=15000)
    page.evaluate("localStorage.setItem('nu-main-test-sentinel','preserve-main')")
    print(f"[{label}] create Main cache sentinel", flush=True)
    open_cache(page, "nu-exchange-offline-v1")
    print(f"[{label}] begin Gate Pack hold interaction", flush=True)

    hold_gate(page)
    assert page.get_by_role("dialog").locator("iframe").count() == 0, "Gate Pack dialog must not embed another runtime"
    if deep:
        take_screenshot(page, output_dir / f"{label}-main-dialog.png", label)
        confirm(page, "Cancel")
        assert urlparse(page.url).path == main_path, "Cancel changed the current pack"
        assert page.evaluate("localStorage.getItem('nu-main-test-sentinel')") == "preserve-main"
        hold_gate(page)

    confirm(page, "Enter Emergency Live-Pack")
    print(f"[{label}] confirmed entry", flush=True)
    page.wait_for_url("**/emergency/index.html", timeout=15000)
    page.locator(".nu-pack-gate-button").wait_for(state="visible", timeout=15000)
    take_screenshot(page, output_dir / f"{label}-emergency-home.png", label)
    page.evaluate("localStorage.setItem('nu-emergency-test-sentinel','clear-me')")
    open_cache(page, "nu-emergency-exchange-offline-v1")

    # Refresh must retain the selected Emergency slot and its valid session.
    page.reload(wait_until="domcontentloaded", timeout=15000)
    page.wait_for_url("**/emergency/index.html", timeout=15000)
    page.locator(".nu-pack-gate-button").wait_for(state="visible", timeout=15000)
    assert page.evaluate("localStorage.getItem('nu-emergency-test-sentinel')") == "clear-me"

    if deep:
        # Cancelled exit must preserve the current pack and Emergency data.
        hold_gate(page)
        page.get_by_role("dialog").get_by_role("button", name="Test details").click()
        page.get_by_text("Candidate:", exact=False).wait_for(state="visible", timeout=5000)
        take_screenshot(page, output_dir / f"{label}-emergency-details.png", label)
        confirm(page, "Cancel")
        assert "/emergency/" in urlparse(page.url).path
        assert page.evaluate("localStorage.getItem('nu-emergency-test-sentinel')") == "clear-me"

    # Confirmed exit clears Emergency-only storage/cache and preserves Main.
    hold_gate(page)
    confirm(page, "Return to Live-Pack")
    print(f"[{label}] confirmed exit", flush=True)
    wait_for_main(page, main_path)
    assert page.evaluate("localStorage.getItem('nu-main-test-sentinel')") == "preserve-main"
    assert page.evaluate("localStorage.getItem('nu-emergency-test-sentinel')") is None
    cache_names = page.evaluate("caches.keys()")
    assert "nu-exchange-offline-v1" in cache_names
    assert "nu-emergency-exchange-offline-v1" not in cache_names

    if deep:
        # A clean browser context cannot bypass the Gate Pack via a direct Emergency URL.
        direct_context = browser.new_context(viewport=viewport, is_mobile=mobile, has_touch=mobile)
        direct = direct_context.new_page()
        direct.goto(root + "emergency/index.html", wait_until="domcontentloaded", timeout=15000)
        print(f"[{label}] direct-route guard checked", flush=True)
        wait_for_main(direct, main_path)
        assert "/emergency/" not in urlparse(direct.url).path, "Direct Emergency URL bypassed Gate Pack"
        direct_context.close()

        # A session inactive for more than 24 hours expires safely to Main.
        hold_gate(page)
        confirm(page, "Enter Emergency Live-Pack")
        page.wait_for_url("**/emergency/index.html", timeout=15000)
        page.evaluate("""() => {
          const key = "nu.emergency.session.v1";
          const s = JSON.parse(localStorage.getItem(key));
          s.lastActivity = Date.now() - 25 * 60 * 60 * 1000;
          localStorage.setItem(key, JSON.stringify(s));
          localStorage.setItem("nu-emergency-expiry-sentinel", "clear-me");
        }""")
        page.reload(wait_until="domcontentloaded", timeout=15000)
        wait_for_main(page, main_path)
        assert page.evaluate("localStorage.getItem('nu-emergency-expiry-sentinel')") is None
        assert page.evaluate("localStorage.getItem('nu-main-test-sentinel')") == "preserve-main"
    context.close()

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="")
    parser.add_argument("--root", default="")
    parser.add_argument("--output-dir", default="artifacts/gate-pack-browser-smoke")
    args = parser.parse_args()
    if not args.base_url and not args.root:
        parser.error("Provide --base-url or --root")
    output = Path(args.output_dir)
    output.mkdir(parents=True, exist_ok=True)
    server = None
    thread = None
    base_url = args.base_url
    if args.root:
        handler = partial(SimpleHTTPRequestHandler, directory=str(Path(args.root).resolve()))
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        server.daemon_threads = True
        server.block_on_close = False
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        base_url = f"http://127.0.0.1:{server.server_port}"
        time.sleep(0.25)
    report = {"status": "PASS", "baseUrl": base_url, "viewports": []}
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch()
            for label, viewport in (
                ("desktop", {"width": 1440, "height": 900}),
                ("mobile", {"width": 390, "height": 844}),
            ):
                run_context(browser, base_url, output, viewport, label, deep=(label == "desktop"))
                report["viewports"].append(label)
            browser.close()
        (output / "gate-pack-browser-smoke.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
        print(json.dumps(report, indent=2))
    finally:
        if server:
            server.shutdown()
            server.server_close()
        if thread:
            thread.join(timeout=2)


if __name__ == "__main__":
    main()
