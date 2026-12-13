#!/usr/bin/env python3
"""Read-only public Gate Pack geometry and Launcher Gateway boundary smoke."""
from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path

from playwright.async_api import async_playwright
from dual_pack_hub_browser_smoke import assert_gate_geometry_matrix


async def run(base_url: str, output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        measurements = await assert_gate_geometry_matrix(browser, base_url, direct_main=True)

        context = await browser.new_context(
            viewport={"width": 390, "height": 844},
            is_mobile=True,
            has_touch=True,
        )
        page = await context.new_page()
        response = await page.goto(base_url.rstrip("/") + "/main/launcher.html", wait_until="domcontentloaded")
        if not response or response.status != 200:
            raise RuntimeError("Main Launcher did not return HTTP 200")

        gateway = page.locator("#nu-hex-gateway")
        await gateway.wait_for(state="visible", timeout=15000)
        expected_actions = {"profile", "menu", "back"}
        actual_actions = set(await gateway.locator(".nu-gateway-item").evaluate_all(
            "(items) => items.map(item => item.getAttribute('data-action'))"
        ))
        if actual_actions != expected_actions:
            raise RuntimeError(f"Launcher Gateway destinations differ from Profile/Menu/Home contract: {actual_actions}")

        gate = page.locator("#nu-pack-gate")
        if await gate.count() and await gate.is_visible():
            raise RuntimeError("Gate Pack must not be visible on Main Launcher")
        await context.close()
        await browser.close()

    evidence = {
        "status": "PASS",
        "target": base_url,
        "geometryViewports": measurements,
        "launcherGateway": sorted(actual_actions),
        "gatePackOnLauncher": "ABSENT_OR_HIDDEN",
    }
    (output / "gate-pack-mobile-geometry.json").write_text(
        json.dumps(evidence, indent=2) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    asyncio.run(run(args.base_url, args.output_dir))


if __name__ == "__main__":
    main()
