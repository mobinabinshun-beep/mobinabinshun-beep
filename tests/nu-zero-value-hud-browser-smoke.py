#!/usr/bin/env python3
"""Real Chromium acceptance for zero-value HUD visibility on desktop and mobile."""
from __future__ import annotations

import argparse
import asyncio
import json
from urllib.parse import urljoin

from playwright.async_api import async_playwright


def seed_script(save: dict) -> str:
    payload = json.dumps(save, separators=(",", ":"))
    return (
        "(() => {"
        "localStorage.setItem('nu-world-save-v1', " + json.dumps(payload) + ");"
        "localStorage.setItem('nu-intro-seen', '1');"
        "})();"
    )


async def open_chaos(browser, base_url: str, viewport: dict, mobile: bool, save: dict, game_id: str = "chaos"):
    context = await browser.new_context(
        viewport=viewport,
        is_mobile=mobile,
        has_touch=mobile,
    )
    page = await context.new_page()
    errors: list[str] = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    await page.add_init_script(seed_script(save))
    response = await page.goto(
        urljoin(base_url.rstrip("/") + "/", "index.html"),
        wait_until="domcontentloaded",
        timeout=60000,
    )
    assert response and response.status == 200, "N.U Home did not return HTTP 200"
    intro = page.locator("#intro")
    if await intro.is_visible():
        await page.locator("#intro-close").click()
    await page.locator("#menu-open").wait_for(state="visible", timeout=20000)
    await page.locator("#menu-open").click()
    await page.locator(f"#menu-{game_id}").click()
    await page.locator("#game-view.active").wait_for(state="visible", timeout=20000)
    await page.wait_for_timeout(120)
    return context, page, errors


def save_state(**overrides) -> dict:
    state = {
        "xp": 0,
        "level": 1,
        "mana": 0,
        "manaCapsules": 1,
        "hp": 5,
        "hpPills": 0,
        "arcaneShieldCharge": 0,
        "arcaneShieldLevel": 1,
        "arcaneShieldPrepared": False,
        "arcaneShieldUsedWaveIds": [],
        "activeWave": None,
        "settledWaveIds": [],
        "transactions": [],
        "rewardIds": [],
        "nonExchangeableAssets": [],
    }
    state.update(overrides)
    return state


async def assert_zero_meters(browser, base_url: str, viewport: dict, mobile: bool):
    context, page, errors = await open_chaos(
        browser, base_url, viewport, mobile,
        save_state(hp=0, hpPills=0, xp=0, mana=10, manaCapsules=2, arcaneShieldCharge=0, arcaneShieldLevel=1),
    )
    assert await page.locator("#level-chip").is_visible(), "Level chip must remain visible at zero XP"
    assert await page.locator("#xp-fill").evaluate("(el) => el.parentElement.hidden"), "Zero XP bar must be hidden"
    assert await page.locator("#hp-bar").evaluate("(el) => el.hidden"), "Zero HP meter must be hidden"
    assert await page.locator("#arcane-shield-panel").evaluate("(el) => el.hidden"), "Unavailable zero Shield panel must be hidden"
    assert not errors, "Browser runtime errors: " + "; ".join(errors)
    await context.close()



async def assert_zero_mana_hud(browser, base_url: str, viewport: dict, mobile: bool):
    # Mana Collector remains launchable at zero Mana; this isolates the zero-value Mana HUD contract
    # without weakening Chaos Attack's full-capsule launch requirement.
    context, page, errors = await open_chaos(
        browser, base_url, viewport, mobile,
        save_state(hp=5, hpPills=0, xp=0, mana=0, manaCapsules=2, arcaneShieldCharge=0, arcaneShieldLevel=1),
        game_id="mana",
    )
    assert await page.locator("#mana-fill").evaluate("(el) => el.parentElement.hidden"), "Zero Mana bar must be hidden"
    assert await page.locator("#mana-capsules").evaluate("(el) => el.hidden"), "Empty Mana capsules must be hidden"
    assert not errors, "Browser runtime errors: " + "; ".join(errors)
    await context.close()


async def assert_hp_pill_only(browser, base_url: str, viewport: dict, mobile: bool):
    context, page, errors = await open_chaos(
        browser, base_url, viewport, mobile,
        save_state(hp=0, hpPills=1, xp=0, mana=10, manaCapsules=1, arcaneShieldCharge=0, arcaneShieldLevel=1),
    )
    button = page.locator("#hp-pill-use")
    await button.wait_for(state="visible", timeout=2500)
    assert await page.locator("#hp-bar").is_visible(), "The HP control container must remain for an owned capsule"
    assert await page.locator("#hp-bar").evaluate("(el) => el.classList.contains('hp-meter-empty')"), "Zero HP must use compact meter-free layout"
    assert await page.locator("#hp-bar > span:first-child").evaluate("(el) => el.hidden"), "Zero HP label must be hidden"
    assert await page.locator("#hp-bar .hp-track").evaluate("(el) => el.hidden"), "Zero HP track must be hidden"
    assert await page.locator("#hp-value").evaluate("(el) => el.hidden"), "Zero HP numeric value must be hidden"
    assert await button.is_enabled(), "Owned HP Capsule control must remain actionable"
    assert not errors, "Browser runtime errors: " + "; ".join(errors)
    await context.close()

async def assert_positive_restore(browser, base_url: str, viewport: dict, mobile: bool):
    context, page, errors = await open_chaos(
        browser, base_url, viewport, mobile,
        save_state(
            hp=5, xp=1, mana=15, manaCapsules=3,
            arcaneShieldCharge=5, arcaneShieldLevel=2,
        ),
    )
    assert not await page.locator("#xp-fill").evaluate("(el) => el.parentElement.hidden"), "Positive XP bar did not return"
    assert not await page.locator("#mana-fill").evaluate("(el) => el.parentElement.hidden"), "Positive Mana bar did not return"
    assert not await page.locator("#mana-capsules").evaluate("(el) => el.hidden"), "Filled Mana capsules did not return"
    assert await page.locator("#mana-capsules .mana-slot").count() == 2, "Only the two positive Mana capsules should render"
    assert await page.locator("#hp-bar").is_visible(), "Positive HP meter did not remain visible"
    assert not await page.locator("#arcane-shield-panel").evaluate("(el) => el.hidden"), "Positive Shield meter did not return"
    assert not await page.locator("#arcane-shield-panel [role=progressbar]").evaluate("(el) => el.hidden"), "Positive Shield track should be visible"
    assert not errors, "Browser runtime errors: " + "; ".join(errors)
    await context.close()


async def assert_charge_only(browser, base_url: str, viewport: dict, mobile: bool):
    context, page, errors = await open_chaos(
        browser, base_url, viewport, mobile,
        save_state(
            hp=5, xp=0, mana=10, manaCapsules=1,
            arcaneShieldCharge=0, arcaneShieldLevel=2,
        ),
    )
    panel = page.locator("#arcane-shield-panel")
    assert await panel.is_visible(), "Actionable Level-2 charge control must remain visible"
    assert await panel.evaluate("(el) => el.classList.contains('charge-only')"), "Zero Shield panel must use compact control-only mode"
    assert await panel.locator(".nu-arcane-shield-heading").evaluate("(el) => el.hidden"), "Zero Shield heading should be hidden"
    assert await panel.locator("[role=progressbar]").evaluate("(el) => el.hidden"), "Zero Shield meter should be hidden"
    assert await page.locator("#arcane-shield-value").evaluate("(el) => el.hidden"), "Zero Shield value should be hidden"
    assert await page.locator("#arcane-shield-status").evaluate("(el) => el.hidden"), "Zero Shield status should be hidden"
    button = page.locator("#arcane-shield-charge")
    assert await button.is_visible() and await button.is_enabled(), "Only the actionable charge control should remain"
    assert not errors, "Browser runtime errors: " + "; ".join(errors)
    await context.close()


async def run(base_url: str):
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        for viewport, mobile, label in [
            ({"width": 1440, "height": 1000}, False, "desktop"),
            ({"width": 390, "height": 844}, True, "mobile"),
        ]:
            await assert_zero_meters(browser, base_url, viewport, mobile)
            await assert_zero_mana_hud(browser, base_url, viewport, mobile)
            await assert_hp_pill_only(browser, base_url, viewport, mobile)
            await assert_positive_restore(browser, base_url, viewport, mobile)
            await assert_charge_only(browser, base_url, viewport, mobile)
            print(f"PASS: zero-value, positive restoration and charge-only HUD on {label}")
        await browser.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", default="http://127.0.0.1:8765")
    args = parser.parse_args()
    asyncio.run(run(args.base_url))


if __name__ == "__main__":
    main()
