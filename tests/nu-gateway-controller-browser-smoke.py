#!/usr/bin/env python3
"""Real Chromium Gamepad API smoke for Gateway selection and neutral-guarded pointer input."""
from __future__ import annotations

import argparse
import asyncio
import json
from pathlib import Path

from playwright.async_api import async_playwright


FAKE_GAMEPAD = r"""
window.__fakePad = {
  index: 0,
  connected: true,
  mapping: "standard",
  buttons: Array.from({length: 16}, () => ({pressed: false, value: 0})),
  axes: [0, 0]
};
Object.defineProperty(navigator, "getGamepads", {
  configurable: true,
  value: () => [window.__fakePad]
});
"""


async def prepare_gameplay(page, base_url: str) -> None:
    await page.add_init_script(FAKE_GAMEPAD)
    response = await page.goto(base_url.rstrip("/") + "/main/index.html", wait_until="domcontentloaded")
    if not response or response.status != 200:
        raise RuntimeError("Main Home did not return HTTP 200")
    await page.locator("#game-view").wait_for(state="attached")
    await page.locator("#game-canvas").wait_for(state="attached")
    transition = page.locator("#nu-page-transition")
    if await transition.count():
        await transition.wait_for(state="hidden", timeout=15000)
    if await page.locator("#intro").is_visible():
        await page.locator("#intro-close").click()
    await page.evaluate("""() => {
      const target = document.createElement("button");
      target.id = "qa-controller-target";
      target.type = "button";
      target.textContent = "QA controller target";
      target.style.cssText = "position:fixed;left:50%;top:50%;width:140px;height:140px;transform:translate(-50%,-50%);z-index:1000;";
      target.addEventListener("pointermove", event => {
        if (event.nuSimulated) window.__qaPointerMoveCount = (window.__qaPointerMoveCount || 0) + 1;
      });
      target.addEventListener("click", event => {
        if (event.nuSimulated) window.__qaClickCount = (window.__qaClickCount || 0) + 1;
      });
      document.body.appendChild(target);
      window.__qaGatewayEvents = {direction: 0, confirm: 0};
      window.addEventListener("nu:gateway-direction", () => window.__qaGatewayEvents.direction++);
      window.addEventListener("nu:gateway-confirm", () => window.__qaGatewayEvents.confirm++);
      const view = document.getElementById("game-view");
      view.classList.add("active");
      document.body.classList.add("nu-game-active");
      window.NUControllerPointer.startClickController();
    }""")
    await page.wait_for_function(
        "() => window.NUControllerPointer && window.NUControllerPointer.getState().enabled",
        timeout=10000,
    )
    await page.wait_for_function(
        "() => document.body.classList.contains('nu-game-active') && getComputedStyle(document.getElementById('nu-hex-gateway')).display !== 'none'",
        timeout=10000,
    )


async def pulse(page, button_index: int, duration_ms: int = 80) -> None:
    await page.evaluate("(i) => { window.__fakePad.buttons[i].pressed = true; window.__fakePad.buttons[i].value = 1; }", button_index)
    await page.wait_for_timeout(duration_ms)
    await page.evaluate("(i) => { window.__fakePad.buttons[i].pressed = false; window.__fakePad.buttons[i].value = 0; }", button_index)


async def open_gateway(page) -> None:
    await page.locator("#nu-hex-gateway .nu-gateway-trigger").hover()
    await page.wait_for_function("() => document.body.classList.contains('nu-gateway-open')", timeout=10000)


async def run(base_url: str, output: Path) -> None:
    output.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()

        # Phase 1: Gamepad D-pad selects a Gateway destination; A confirms separately.
        page = await browser.new_page(viewport={"width": 1280, "height": 900})
        await prepare_gameplay(page, base_url)
        await open_gateway(page)
        await pulse(page, 13)
        await page.wait_for_function(
            "() => !!document.querySelector('#nu-hex-gateway .nu-gateway-item.is-selected')",
            timeout=5000,
        )
        selected_action = await page.locator("#nu-hex-gateway .nu-gateway-item.is-selected").get_attribute("data-action")
        if selected_action != "profile":
            raise RuntimeError(f"First D-pad Down should select Profile without activating it; selected {selected_action}")
        if await page.evaluate("window.__qaGatewayEvents.confirm") != 0:
            raise RuntimeError("D-pad direction must not emit a Gateway confirm")
        await page.evaluate("""() => {
          window.__qaProfileClicked = false;
          const profile = document.getElementById("menu-profile");
          if (profile) profile.addEventListener("click", () => window.__qaProfileClicked = true, {once:true});
        }""")
        await pulse(page, 0)
        await page.wait_for_function("() => window.__qaGatewayEvents.confirm === 1", timeout=5000)
        await page.wait_for_function("() => !document.body.classList.contains('nu-gateway-open')", timeout=5000)
        profile_clicked = await page.evaluate("!!window.__qaProfileClicked")
        if not profile_clicked and "openProfile=1" not in page.url:
            raise RuntimeError("A-confirm did not activate the selected Profile destination")
        phase1 = {
            "selectedAction": selected_action,
            "directionEvents": await page.evaluate("window.__qaGatewayEvents.direction"),
            "confirmEvents": await page.evaluate("window.__qaGatewayEvents.confirm"),
            "profileActivated": profile_clicked or "openProfile=1" in page.url,
        }
        await page.close()

        # Phase 2: Closing Gateway while D-pad remains held blocks gameplay until neutral.
        page = await browser.new_page(viewport={"width": 1280, "height": 900})
        await prepare_gameplay(page, base_url)
        await open_gateway(page)
        await page.evaluate("window.__fakePad.buttons[13].pressed = true; window.__fakePad.buttons[13].value = 1")
        await page.wait_for_function(
            "() => !!document.querySelector('#nu-hex-gateway .nu-gateway-item.is-selected')",
            timeout=5000,
        )
        await page.keyboard.press("Escape")
        await page.wait_for_function("() => !document.body.classList.contains('nu-gateway-open')", timeout=5000)
        await page.wait_for_function(
            "() => window.NUControllerPointer.getState().blockedUntilNeutral",
            timeout=5000,
        )
        before = await page.evaluate("window.NUControllerPointer.getState()")
        await page.wait_for_timeout(260)
        while_held = await page.evaluate("window.NUControllerPointer.getState()")
        if (while_held["x"], while_held["y"]) != (before["x"], before["y"]):
            raise RuntimeError("Held D-pad input moved the gameplay pointer after Gateway closed")
        await page.evaluate("window.__fakePad.buttons[13].pressed = false; window.__fakePad.buttons[13].value = 0")
        await page.wait_for_function(
            "() => !window.NUControllerPointer.getState().blockedUntilNeutral",
            timeout=5000,
        )
        neutral = await page.evaluate("window.NUControllerPointer.getState()")
        await pulse(page, 15, 260)
        after_move = await page.evaluate("window.NUControllerPointer.getState()")
        if after_move["x"] <= neutral["x"]:
            raise RuntimeError("Fresh Right input after neutral did not move the gameplay pointer")
        await pulse(page, 0)
        await page.wait_for_function("() => (window.__qaClickCount || 0) > 0", timeout=5000)
        phase2 = {
            "blockedWhileHeld": before["blockedUntilNeutral"],
            "pointerStableWhileHeld": (while_held["x"], while_held["y"]) == (before["x"], before["y"]),
            "unblockedAfterNeutral": not neutral["blockedUntilNeutral"],
            "freshRightMovedPointer": after_move["x"] > neutral["x"],
            "separateConfirmClickedTarget": await page.evaluate("window.__qaClickCount > 0"),
            "simulatedPointerMoves": await page.evaluate("window.__qaPointerMoveCount || 0"),
        }
        if phase2["simulatedPointerMoves"] < 1:
            raise RuntimeError("Fresh gamepad movement did not dispatch simulated pointermove to the target")
        if not phase2["separateConfirmClickedTarget"]:
            raise RuntimeError("Separate gamepad A input did not deliver a simulated click")
        await page.close()
        await browser.close()

    evidence = {
        "status": "PASS",
        "target": base_url,
        "gamepad": "fake standard Gamepad API device",
        "gatewaySelectionAndConfirm": phase1,
        "neutralGuardAndGameplayPointer": phase2,
    }
    (output / "nu-gateway-controller-browser-smoke.json").write_text(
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
