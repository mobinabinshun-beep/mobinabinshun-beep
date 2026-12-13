#!/usr/bin/env python3
"""Read-only public Gate Pack geometry and dual-pack Launcher boundary/identity smoke."""
from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path

from playwright.async_api import async_playwright
from dual_pack_hub_browser_smoke import assert_gate_geometry_matrix, assert_runtime_identity


async def run(base_url: str, output: Path, manifest_path: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    main_sha = manifest["main"]["packCommit"]
    emergency_sha = manifest["emergency"]["packCommit"]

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

        main_gateway = page.locator("#nu-hex-gateway")
        await main_gateway.wait_for(state="visible", timeout=15000)
        expected_actions = ["profile", "menu", "back"]
        main_actions = await main_gateway.locator(".nu-gateway-item").evaluate_all(
            "(items) => items.map(item => item.getAttribute('data-action'))"
        )
        if main_actions != expected_actions:
            raise RuntimeError(f"Main Launcher Gateway destinations differ from Profile/Menu/Home contract: {main_actions}")
        if await page.locator("#nu-pack-gate-mount").count():
            raise RuntimeError("Gate Pack must not be mounted on Main Launcher")
        await page.locator("#tab-identities").click()
        await assert_runtime_identity(page, "MAIN LIVE-PACK · RUNNING", main_sha, "Main")

        response = await page.goto(base_url.rstrip("/") + "/emergency/launcher.html", wait_until="domcontentloaded")
        if not response or response.status != 200:
            raise RuntimeError("Emergency Launcher did not return HTTP 200")
        emergency_gateway = page.locator("#nu-hex-gateway")
        await emergency_gateway.wait_for(state="visible", timeout=15000)
        emergency_actions = await emergency_gateway.locator(".nu-gateway-item").evaluate_all(
            "(items) => items.map(item => item.getAttribute('data-action'))"
        )
        if emergency_actions != expected_actions:
            raise RuntimeError(f"Emergency Launcher Gateway destinations differ from Profile/Menu/Home contract: {emergency_actions}")
        if await page.locator("#nu-pack-gate-mount").count():
            raise RuntimeError("Gate Pack must not be mounted on Emergency Launcher")
        await page.locator("#tab-identities").click()
        await assert_runtime_identity(page, "EMERGENCY TEST PACK · RUNNING", emergency_sha, "Emergency")
        await context.close()

        # Negative test: a mismatched passport must fail closed, never display a verified runtime identity.
        mismatch_context = await browser.new_context(viewport={"width": 390, "height": 844})
        mismatch_page = await mismatch_context.new_page()

        async def corrupt_main_passport(route):
            response = await route.fetch()
            payload = await response.json()
            payload["packCommit"] = "0" * 40
            await route.fulfill(response=response, body=json.dumps(payload))

        await mismatch_page.route("**/main/pack-passport.json", corrupt_main_passport)
        response = await mismatch_page.goto(base_url.rstrip("/") + "/main/launcher.html", wait_until="domcontentloaded")
        if not response or response.status != 200:
            raise RuntimeError("Main Launcher mismatch test did not return HTTP 200")
        await mismatch_page.locator("#tab-identities").click()
        await mismatch_page.locator("#runtime-identity-empty").wait_for(state="visible", timeout=15000)
        if await mismatch_page.locator("#runtime-identity-list .identity-card").count():
            raise RuntimeError("Mismatched Main passport was incorrectly presented as a verified runtime identity")
        await mismatch_context.close()
        await browser.close()

    evidence = {
        "status": "PASS",
        "target": base_url,
        "geometryViewports": measurements,
        "mainLauncherGateway": main_actions,
        "emergencyLauncherGateway": emergency_actions,
        "gatePackOnLaunchers": "ABSENT",
        "runtimeIdentity": {
            "main": {"status": "PASS", "packSha": main_sha},
            "emergency": {"status": "PASS", "packSha": emergency_sha},
            "mismatchedPassport": "FAIL_CLOSED",
        },
    }
    (output / "gate-pack-mobile-geometry.json").write_text(
        json.dumps(evidence, indent=2) + "\n",
        encoding="utf-8",
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--manifest-path", type=Path, default=Path(__file__).resolve().parents[1] / "dual-pack-manifest.json")
    args = parser.parse_args()
    asyncio.run(run(args.base_url, args.output_dir, args.manifest_path))


if __name__ == "__main__":
    main()
