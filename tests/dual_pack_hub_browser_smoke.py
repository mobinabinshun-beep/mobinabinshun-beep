#!/usr/bin/env python3
"""Real-browser smoke test for the staged NUGS dual-pack QA hub."""
from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path
import xml.etree.ElementTree as ET
from playwright.async_api import async_playwright


async def run(base_url: str, output: Path) -> None:
    errors = []
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        context = await browser.new_context(viewport={"width": 1440, "height": 1000}, accept_downloads=True)
        page = await context.new_page()
        page.on("pageerror", lambda error: errors.append(str(error)))

        response = await page.goto(base_url.rstrip("/") + "/index.html", wait_until="domcontentloaded")
        if not response or response.status != 200:
            raise RuntimeError("Dual-pack hub did not return HTTP 200")
        await page.locator("#pack-list .pack-card").nth(1).wait_for()
        registry = await page.evaluate("""async () => await (await fetch("./pack-registry.json", {cache:"no-store"})).json()""")
        registry_main_commit = registry["packs"]["main"]["packCommit"]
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

        await page.goto(base_url.rstrip("/") + "/launcher.html", wait_until="domcontentloaded")
        await page.wait_for_url("**/main/launcher.html")
        await page.locator("#tab-identities").click()
        await page.locator("#active-runtime-identity .identity-card").wait_for()
        main_identity = await page.locator("#active-runtime-identity").inner_text()
        main_passport = await page.evaluate("""async () => await (await fetch("./pack-passport.json", {cache:"no-store"})).json()""")
        if "NUGS-MAIN-LIVE-PACK" not in main_identity or main_passport.get("packId") != "NUGS-MAIN-LIVE-PACK":
            raise RuntimeError("Launcher did not identify the exact Main runtime open in this tab")
        if main_passport.get("packCommit") != registry_main_commit:
            raise RuntimeError("Main runtime passport does not match the hub's pinned pack commit")

        await page.goto(base_url.rstrip("/") + "/main/index.html", wait_until="domcontentloaded")
        shield_layout = await page.evaluate("""() => {
          const view = document.querySelector("#game-view");
          const bar = document.querySelector("#hp-bar");
          const panel = document.querySelector("#arcane-shield-panel");
          if (!view || !bar || !panel) return { nested: false, display: "missing", belowHp: false };
          view.classList.add("active");
          bar.classList.add("has-arcane-shield");
          panel.hidden = false;
          const barRect = bar.getBoundingClientRect();
          const panelRect = panel.getBoundingClientRect();
          const hpRect = bar.querySelector("#hp-value").getBoundingClientRect();
          return {
            nested: panel.parentElement === bar,
            display: getComputedStyle(bar).display,
            belowHp: panelRect.top >= hpRect.bottom - 1 && panelRect.bottom <= barRect.bottom + 1,
            panelWidth: panelRect.width
          };
        }""")
        if not shield_layout["nested"] or shield_layout["display"] != "grid" or not shield_layout["belowHp"]:
            raise RuntimeError("Arcane Shield meter is not nested below the HP rail inside the HP frame")

        pixel_studio_url = base_url.rstrip("/") + "/pixel-art-studio.html"
        studio_response = await page.goto(pixel_studio_url, wait_until="domcontentloaded")
        await page.wait_for_url("**/main/pixel-art-studio.html")
        if not studio_response or studio_response.status != 200:
            raise RuntimeError("Pixel Art Studio did not return HTTP 200")
        await page.locator("#pixel-canvas").wait_for()
        await page.locator("#desktop-tools-toggle").click()
        await page.locator("#export-svg").wait_for(state="visible")
        canvas_box = await page.locator("#pixel-canvas").bounding_box()
        if not canvas_box:
            raise RuntimeError("Pixel Art Studio canvas has no visible bounds")
        await page.mouse.click(
            canvas_box["x"] + canvas_box["width"] / 2,
            canvas_box["y"] + canvas_box["height"] / 2,
        )
        pixel_count = await page.locator("#pixel-count").inner_text()
        if "1" not in pixel_count:
            raise RuntimeError("Pixel Art Studio smoke draw did not paint a pixel")
        async with page.expect_download(timeout=30000) as download_info:
            await page.locator("#export-svg").click()
        svg_download = await download_info.value
        svg_path = output / "pixel-art-studio-smoke.svg"
        await svg_download.save_as(str(svg_path))
        await page.locator("#export-download-fallback a").wait_for(state="visible")
        svg_root = ET.parse(svg_path).getroot()
        if not svg_root.tag.endswith("svg"):
            raise RuntimeError("Pixel Art Studio exported a non-SVG document")
        svg_paths = svg_root.findall(".//{http://www.w3.org/2000/svg}path")
        if not svg_paths:
            raise RuntimeError("Pixel Art Studio SVG contains no editable vector paths")
        if await page.locator("#adv-export-downloads a").count():
            raise RuntimeError("Basic SVG fallback link was routed into the hidden advanced panel")
        await page.screenshot(path=str(output / "pixel-art-studio-export-desktop.png"), full_page=True)

        await page.locator(".nu-gateway-trigger").hover()
        await page.wait_for_timeout(650)
        await page.locator('#nu-hex-gateway [data-action="back"]').hover()
        await page.wait_for_url("**/index.html")
        await page.locator("#pack-list .pack-card").nth(1).wait_for()
        if "/main/" in page.url or "/emergency/" in page.url:
            raise RuntimeError("Pixel Art Studio Gateway Back did not return to the canonical tester hub")

        await page.goto(base_url.rstrip("/") + "/index.html", wait_until="domcontentloaded")
        await page.locator("#pack-list .pack-card").nth(1).wait_for()
        emergency_link = page.locator('a[href="./emergency/emergency-demo.html"]')
        await emergency_link.wait_for()
        await emergency_link.click()
        await page.wait_for_url("**/emergency/emergency-demo.html")
        await page.get_by_text("DEMO READY", exact=True).wait_for(timeout=90000)
        frame = page.frame_locator("#game")
        await frame.locator("body").wait_for(timeout=30000)
        emergency_url = page.url
        await page.screenshot(path=str(output / "dual-pack-emergency-desktop.png"), full_page=True)

        await page.goto(base_url.rstrip("/") + "/emergency/launcher.html", wait_until="domcontentloaded")
        await page.locator("#tab-identities").click()
        await page.locator("#active-runtime-identity .identity-card").wait_for()
        emergency_identity = await page.locator("#active-runtime-identity").inner_text()
        emergency_passport = await page.evaluate("""async () => await (await fetch("./pack-passport.json", {cache:"no-store"})).json()""")
        if "NUGS-EMERGENCY-LIVE-PACK" not in emergency_identity or emergency_passport.get("packId") != "NUGS-EMERGENCY-LIVE-PACK":
            raise RuntimeError("Launcher did not identify the exact Emergency runtime open in this tab")
        if emergency_passport.get("packCommit") != registry["packs"]["emergency"]["packCommit"]:
            raise RuntimeError("Emergency runtime passport does not match the hub's pinned pack commit")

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
                "mainRuntimeIdentity": main_passport.get("packCommit"),
                "emergencyRuntimeIdentity": emergency_passport.get("packCommit"),
                "arcaneShieldLayout": shield_layout,
                "pixelArtSvgExport": "PASS",
                "pixelArtSvgPathCount": len(svg_paths),
                "pixelArtSvgBytes": svg_path.stat().st_size,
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
