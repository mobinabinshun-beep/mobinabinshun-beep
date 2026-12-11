#!/usr/bin/env python3
import argparse
from playwright.sync_api import sync_playwright

parser=argparse.ArgumentParser()
parser.add_argument("--base-url",default="http://127.0.0.1:8765")
parser.add_argument("--browser",default="chromium")
args=parser.parse_args()
base=args.base_url.rstrip("/")

with sync_playwright() as p:
    browser_type=getattr(p,args.browser)
    browser=browser_type.launch(headless=True)
    for width,height in [(1280,900),(390,844)]:
        context=browser.new_context(viewport={"width":width,"height":height})
        context.grant_permissions(["clipboard-read","clipboard-write"],origin=base)
        page=context.new_page()
        page.goto(base+"/launcher.html",wait_until="domcontentloaded")
        page.locator("#tab-identities").wait_for(state="visible")
        page.locator("#tab-identities").click()
        page.locator("#active-runtime-identity .identity-card").wait_for(state="visible")
        page.locator("#candidate-identity-list .identity-card").first.wait_for(state="visible")
        assert page.locator("#public-identity-empty").is_visible()
        assert page.locator("#candidate-identity-list .identity-card").count() >= 2
        copy=page.locator("#active-runtime-identity .identity-card button").first
        copy.click()
        page.wait_for_function("document.querySelector('#active-runtime-identity .identity-card button').textContent === 'COPIED'")
        copied=page.evaluate("navigator.clipboard.readText()")
        assert "N.U PRODUCT IDENTITY" in copied
        build_info = page.evaluate("async () => await (await fetch('/build-info.json')).json()")
        expected_build_sha = build_info.get("sourceCommit", "")
        expected_identity_id = build_info.get("identityId", "")
        assert len(expected_build_sha) == 40 and all(c in "0123456789abcdef" for c in expected_build_sha.lower())
        assert f"Build identity ID: {expected_identity_id}" in copied
        assert f"Upstream source SHA: {expected_build_sha}" in copied
        assert "Pack ID: NOT DETECTED" in copied
        assert "Pack commit: NOT PROVIDED" in copied
        assert page.locator("#candidate-identity-list a").count() >= 1
        assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
        for path,selector in [("/", "#nu-candidate-status"),("/pixel-art-studio.html","#nu-studio-test-candidate")]:
            page.goto(base+path,wait_until="domcontentloaded")
            assert page.locator(selector).count() == 0
        context.close()
        print(f"Launcher identity smoke passed at {width}x{height}")
    browser.close()
