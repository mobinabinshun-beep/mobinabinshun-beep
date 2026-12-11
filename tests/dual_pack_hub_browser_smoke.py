#!/usr/bin/env python3
"""Real-browser smoke test for the staged NUGS dual-pack QA hub."""
from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path
from playwright.async_api import async_playwright


async def run(base_url: str, output: Path) -> None:
    errors = []
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        context = await browser.new_context(viewport={"width": 1440, "height": 1000})
        page = await context.new_page()
        page.on("pageerror", lambda error: errors.append(str(error)))

        response = await page.goto(base_url.rstrip("/") + "/index.html", wait_until="domcontentloaded")
        if not response or response.status != 200:
            raise RuntimeError("Dual-pack hub did not return HTTP 200")
        await page.locator("#pack-list .pack-card").nth(1).wait_for()
        if await page.locator("#pack-list .pack-card").count() != 2:
            raise RuntimeError("Hub must display exactly two pack cards")
        if await page.locator("iframe").count():
            raise RuntimeError("Hub must not load a hidden/parallel runtime")
        main_link = page.locator('a[href="./main/index.html"]')
        emergency_link = page.locator('a[href="./emergency/emergency-demo.html"]')
        if await main_link.count() != 1 or await emergency_link.count() != 1:
            raise RuntimeError("Hub routes do not match the two pinned pack entrypoints")
        await page.screenshot(path=str(output / "dual-pack-hub-desktop.png"), full_page=True)

        await main_link.click()
        await page.wait_for_url("**/main/index.html")
        if await page.title() == "":
            raise RuntimeError("Main pack did not render a document title")
        main_url = page.url
        await page.go_back(wait_until="domcontentloaded")
        await emergency_link.wait_for()
        await emergency_link.click()
        await page.wait_for_url("**/emergency/emergency-demo.html")
        await page.get_by_text("DEMO READY", exact=True).wait_for(timeout=90000)
        frame = page.frame_locator("#game")
        await frame.locator("body").wait_for(timeout=30000)
        emergency_url = page.url
        await page.screenshot(path=str(output / "dual-pack-emergency-desktop.png"), full_page=True)

        if len(context.pages) != 1:
            raise RuntimeError("Pack selection opened more than one top-level page")
        if errors:
            raise RuntimeError("Browser page errors: " + " | ".join(errors[:5]))

        (output / "dual-pack-browser-smoke.json").write_text(
            json.dumps({
                "status": "PASS",
                "hubStatus": 200,
                "mainEntry": main_url,
                "emergencyEntry": emergency_url,
                "hubCards": 2,
                "hubIframeCount": 0,
                "topLevelPageCount": len(context.pages),
                "emergencyIntegrity": "DEMO READY",
                "pageErrors": errors,
            }, indent=2) + "\n",
            encoding="utf-8",
        )
        await context.close()
        await browser.close()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--output-dir", type=Path, default=Path("artifacts/dual-pack-smoke"))
    args = parser.parse_args()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    asyncio.run(run(args.base_url, args.output_dir))


if __name__ == "__main__":
    main()
