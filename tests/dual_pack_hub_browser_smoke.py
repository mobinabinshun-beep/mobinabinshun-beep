#!/usr/bin/env python3
"""Browser acceptance for Main-default entry and conditional Gate Pack transitions."""
# The dedicated read-only geometry workflow is now active on the default branch.
from __future__ import annotations
import argparse, asyncio, json, xml.etree.ElementTree as ET
from pathlib import Path
from playwright.async_api import async_playwright

async def hold(locator, page):
    await locator.hover()
    await page.mouse.down()
    await page.wait_for_timeout(650)
    await page.mouse.up()

async def assert_runtime_identity(scope, expected_status: str, expected_sha: str, label: str) -> None:
    await scope.locator("#tab-identities").click()
    card=scope.locator("#runtime-identity-list .identity-card").first
    await card.wait_for(state="visible",timeout=20000)
    text=(await card.inner_text()).strip()
    if expected_status not in text:
        raise RuntimeError(f"{label} Launcher Identity tab does not identify the active pack: {text}")
    if expected_sha not in text:
        raise RuntimeError(f"{label} Launcher Identity tab has the wrong pack SHA: {text}")
    if await scope.locator("#runtime-identity-empty").is_visible():
        raise RuntimeError(f"{label} Launcher reports that the active pack identity is unverified")


async def reveal_gate_after_intro_dismissal(scope, action: str = "close") -> None:
    intro = scope.locator("#intro")
    mount = scope.locator("#nu-pack-gate-mount")
    if await intro.count() and await intro.is_visible():
        await mount.wait_for(state="hidden", timeout=15000)
        state = await mount.evaluate("""(el) => {
          const rect = el.getBoundingClientRect();
          return {
            hidden: el.hidden, inert: el.inert,
            ariaHidden: el.getAttribute("aria-hidden"),
            display: getComputedStyle(el).display,
            width: rect.width, height: rect.height
          };
        }""")
        if not (state["hidden"] and state["inert"] and state["ariaHidden"] == "true" and
                state["display"] == "none" and state["width"] == 0 and state["height"] == 0):
            raise RuntimeError("Gate Pack must have no layout or pointer access while the calibration notice is visible")
        if action == "confirm":
            await scope.locator("#intro-start").wait_for(state="visible", timeout=30000)
            await scope.wait_for_function(
                "() => { const button = document.querySelector('#intro-start'); return !!button && !button.disabled; }",
                timeout=30000,
            )
            await scope.locator("#intro-start").click()
        elif action == "close":
            await scope.locator("#intro-close").click()
        else:
            raise ValueError("unsupported calibration notice action")
        await intro.wait_for(state="hidden", timeout=15000)
    await scope.locator("#nu-pack-gate").wait_for(state="visible", timeout=15000)


async def assert_page_transition(scope, label: str) -> None:
    script = scope.locator('script[src*="nu-page-transition.js"]')
    stylesheet = scope.locator('link[rel="stylesheet"][href*="nu-page-transition.css"]')
    if await script.count() != 1 or await stylesheet.count() != 1:
        raise RuntimeError(f"{label} is missing the shared neon page transition assets")
    await scope.locator("#nu-page-transition.is-hidden").wait_for(state="attached", timeout=15000)

async def assert_gate_geometry_matrix(browser, base_url: str, direct_main: bool = False) -> list[dict]:
    """Measure the Home-only Gate Pack on narrow, standard, wide and landscape touch viewports."""
    matrix = [
        {"width": 320, "height": 568, "label": "narrow-portrait"},
        {"width": 360, "height": 800, "label": "small-portrait"},
        {"width": 390, "height": 844, "label": "standard-portrait"},
        {"width": 430, "height": 932, "label": "large-portrait"},
        {"width": 667, "height": 375, "label": "compact-landscape"},
        {"width": 844, "height": 390, "label": "wide-landscape"},
    ]
    measurements = []
    for viewport in matrix:
        context = await browser.new_context(
            viewport={"width": viewport["width"], "height": viewport["height"]},
            is_mobile=True, has_touch=True,
        )
        page = await context.new_page()
        entry_path = "/main/index.html" if direct_main else "/index.html"
        response = await page.goto(base_url.rstrip("/") + entry_path, wait_until="domcontentloaded")
        if not response or response.status != 200:
            raise RuntimeError(f"Gate geometry {viewport['label']}: Main Home did not return HTTP 200")
        if not direct_main:
            await page.wait_for_url("**/main/index.html")
        gate = page.locator("#nu-pack-gate")
        await reveal_gate_after_intro_dismissal(page, "close")
        metrics = await gate.evaluate("""(gate) => {
          const rect = gate.getBoundingClientRect();
          const style = getComputedStyle(gate);
          const mount = document.getElementById('nu-pack-gate-mount');
          const mountRect = mount.getBoundingClientRect();
          const menu = document.getElementById('menu-open');
          const menuRect = menu?.getBoundingClientRect();
          const visible = (el) => {
            const s = getComputedStyle(el), r = el.getBoundingClientRect();
            return s.display !== 'none' && s.visibility === 'visible' &&
              Number(s.opacity) > 0.01 && r.width > 0 && r.height > 0 &&
              !el.disabled && !el.closest('[hidden],[inert]');
          };
          const targets = [...document.querySelectorAll(
            'button,a[href],input,select,textarea,[role="button"],[tabindex]:not([tabindex="-1"])'
          )].filter(el => el !== gate && !gate.contains(el) && visible(el));
          const overlaps = targets.filter(el => {
            const r = el.getBoundingClientRect();
            return rect.left < r.right && rect.right > r.left &&
              rect.top < r.bottom && rect.bottom > r.top;
          }).map(el => el.id ? '#' + el.id : el.tagName.toLowerCase() +
            (el.className && typeof el.className === 'string' ? '.' + el.className.trim().replace(/\\s+/g,'.') : ''));
          return {
            x: rect.x, y: rect.y, width: rect.width, height: rect.height,
            rightGap: innerWidth - rect.right, bottomGap: innerHeight - rect.bottom,
            mountWidth: mountRect.width, display: style.display,
            menuBottom: menuRect ? menuRect.bottom : null,
            overlaps
          };
        }""")
        if metrics["overlaps"]:
            raise RuntimeError("Gate Pack overlaps other interactive controls at " + viewport["label"] + ": " + str(metrics))
        if metrics["x"] < 0 or metrics["y"] < 0 or metrics["x"] + metrics["width"] > viewport["width"] or metrics["y"] + metrics["height"] > viewport["height"]:
            raise RuntimeError(f"Gate Pack escapes viewport at {viewport['label']}: {metrics}")
        expected_size = 56 if viewport["width"] <= 600 else 76
        if metrics["width"] != expected_size or metrics["height"] != expected_size:
            raise RuntimeError(f"Gate Pack footprint differs from the responsive size contract at {viewport['label']}: {metrics}")
        if metrics["width"] < 48 or metrics["height"] < 48:
            raise RuntimeError(f"Gate Pack touch target is below 48 CSS px at {viewport['label']}: {metrics}")
        # The portal is anchored to the live MENU header, not a viewport-height formula.
        # Keep the minimum safe inset and prove it clears the actual header on every viewport.
        if metrics["y"] < 136:
            raise RuntimeError(f"Gate Pack top inset is below the minimum safe inset at {viewport['label']}: {metrics}")
        if metrics["menuBottom"] is not None and metrics["y"] < metrics["menuBottom"] + 12:
            raise RuntimeError(f"Gate Pack is not anchored below the responsive MENU header at {viewport['label']}: {metrics}")
        expected_right = 10 if viewport["width"] <= 600 else max(12, min(28, viewport["width"] * 0.024))
        if abs(metrics["rightGap"] - expected_right) > 1.5:
            raise RuntimeError(f"Gate Pack right-edge inset is unexpected at {viewport['label']}: {metrics}")
        if metrics["menuBottom"] is not None and metrics["y"] <= metrics["menuBottom"] + 6:
            raise RuntimeError(f"Gate Pack overlaps or crowds Home MENU at {viewport['label']}: {metrics}")
        if metrics["overlaps"]:
            raise RuntimeError(f"Gate Pack overlaps interactive touch targets at {viewport['label']}: {metrics}")
        measurements.append({"viewport": viewport, **metrics})
        await context.close()
    return measurements


async def assert_gate_after_calibration_confirmation(browser, base_url: str) -> None:
    context = await browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    page = await context.new_page()
    response = await page.goto(base_url.rstrip("/") + "/main/index.html", wait_until="domcontentloaded")
    if not response or response.status != 200:
        raise RuntimeError("Calibration confirmation test: Main Home did not return HTTP 200")
    await reveal_gate_after_intro_dismissal(page, "confirm")
    await context.close()


async def assert_core_games_playable(browser, base_url: str) -> None:
    async def play(game_id: str, title: str, interactions: int, save_script: str | None = None) -> None:
        context = await browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
        if save_script:
            await context.add_init_script(save_script)
        page = await context.new_page()
        response = await page.goto(base_url.rstrip("/") + "/main/index.html", wait_until="domcontentloaded")
        if not response or response.status != 200:
            raise RuntimeError(f"{title}: Main Home did not return HTTP 200")
        await reveal_gate_after_intro_dismissal(page, "close")
        await page.locator("#menu-open").click()
        await page.locator(f"#menu-{game_id}").click()
        await page.locator("#game-view.active").wait_for(state="visible", timeout=15000)
        if (await page.locator("#game-title").inner_text()).strip() != title:
            raise RuntimeError(f"{title}: wrong game title after launch")
        mount = page.locator("#nu-pack-gate-mount")
        await mount.wait_for(state="hidden", timeout=15000)
        state = await mount.evaluate("(el) => ({hidden:el.hidden,inert:el.inert,ariaHidden:el.getAttribute('aria-hidden'),display:getComputedStyle(el).display,rect:el.getBoundingClientRect().width})")
        if not (state["hidden"] and state["inert"] and state["ariaHidden"] == "true" and state["display"] == "none" and state["rect"] == 0):
            raise RuntimeError(f"{title}: Gate Pack remained interactive or visible inside the game")
        canvas = page.locator("#game-canvas")
        # chooseGame() focuses the canvas and initializes keyboardTargetIndex
        # to the first live target. Each successful Enter advances that index;
        # adding ArrowRight here would skip every other target.
        for _ in range(interactions):
            await canvas.press("Enter")
        await page.wait_for_function("() => document.querySelector('#game-info')?.textContent === 'Round complete.'", timeout=20000)
        await context.close()

    await play("bubble", "Bubble Hunt", 10)
    await play("mana", "Mana Collector", 10)
    await play("chaos", "Chaos Attack", 9,
               "localStorage.setItem('nu-world-save-v1', JSON.stringify({mana:90,manaCapsules:9,hp:10,arcaneShieldLevel:1}));")


async def run(base_url: str, output: Path, skip_core_games: bool = False) -> None:
    errors=[]
    async with async_playwright() as p:
        browser=await p.chromium.launch()
        context=await browser.new_context(viewport={"width":1440,"height":1000},accept_downloads=True)
        page=await context.new_page()
        page.on("pageerror",lambda e: errors.append(str(e)))
        response=await page.goto(base_url.rstrip("/")+"/index.html",wait_until="domcontentloaded")
        if not response or response.status!=200: raise RuntimeError("Canonical entry did not return HTTP 200")
        await page.wait_for_url("**/main/index.html")
        manifest=json.loads((Path(__file__).resolve().parents[1]/"dual-pack-manifest.json").read_text(encoding="utf-8"))
        main_pack_sha=manifest["main"]["packCommit"]
        emergency_pack_sha=manifest["emergency"]["packCommit"]

        # Main Launcher: prove the active runtime identity is resolved from the generated pack registry/passport.
        await page.goto(base_url.rstrip("/")+"/main/launcher.html",wait_until="domcontentloaded")
        # Launcher intentionally has no page-transition overlay; its Gateway is tested separately.
        if await page.locator("#nu-pack-gate-mount").count():
            raise RuntimeError("Pack Gate must not be mounted on the Launcher page")
        await page.locator("#tab-identities").wait_for(state="visible")
        await assert_runtime_identity(page,"MAIN LIVE-PACK · RUNNING",main_pack_sha,"Main")
        main_launcher_gateway=page.locator("#nu-hex-gateway")
        await main_launcher_gateway.wait_for(state="attached")
        if await main_launcher_gateway.evaluate("(e)=>getComputedStyle(e).display")=="none":
            raise RuntimeError("Main Launcher Gateway is hidden")
        if not await page.locator("body").evaluate("(e)=>e.classList.contains('nu-gateway-utility-active')"):
            raise RuntimeError("Main Launcher must declare the utility Gateway scope")
        main_launcher_actions=await main_launcher_gateway.locator(".nu-gateway-item").evaluate_all("(els)=>els.map(e=>e.dataset.action)")
        main_launcher_labels=await main_launcher_gateway.locator(".nu-gateway-item").evaluate_all("(els)=>els.map(e=>e.innerText.trim())")
        if main_launcher_actions!=["profile","menu","back"] or main_launcher_labels!=["👤 PROFILE","📋 MENU","🏠 HOME"]:
            raise RuntimeError("Main Launcher Gateway contract mismatch")
        await main_launcher_gateway.locator(".nu-gateway-trigger").hover()
        await page.wait_for_timeout(650)
        await main_launcher_gateway.locator('[data-action="profile"]').click()
        await page.locator("#profile-view.active").wait_for(timeout=15000)
        await page.goto(base_url.rstrip("/")+"/main/launcher.html",wait_until="domcontentloaded")
        main_launcher_gateway=page.locator("#nu-hex-gateway")
        await main_launcher_gateway.wait_for(state="attached")
        await main_launcher_gateway.locator(".nu-gateway-trigger").hover()
        await page.wait_for_timeout(650)
        await main_launcher_gateway.locator('[data-action="menu"]').click()
        await page.locator("#menu.open").wait_for(timeout=15000)
        await page.goto(base_url.rstrip("/")+"/main/launcher.html",wait_until="domcontentloaded")
        main_launcher_gateway=page.locator("#nu-hex-gateway")
        await main_launcher_gateway.wait_for(state="attached")
        await main_launcher_gateway.locator(".nu-gateway-trigger").hover()
        await page.wait_for_timeout(650)
        await main_launcher_gateway.locator('[data-action="back"]').click()
        await page.wait_for_url("**/main/index.html")

        # Return to the canonical Main Home before Gate Pack checks.
        await page.goto(base_url.rstrip("/")+"/index.html",wait_until="domcontentloaded")
        await page.wait_for_url("**/main/index.html")
        await assert_page_transition(page,"Main Home")
        # Gate Pack is appended only after registry/passport fetches complete.
        await page.locator("#nu-pack-identity").wait_for(state="attached",timeout=15000)
        await page.locator("#nu-pack-gate").wait_for(state="attached",timeout=15000)
        if await page.locator("#nu-pack-gate").count()!=1: raise RuntimeError("Active Emergency candidate did not render one Gate Pack on Main Home")
        if await page.locator("#nu-hex-gateway").evaluate("(e)=>getComputedStyle(e).display")!="none":
            raise RuntimeError("Gateway must not render on the Home page")
        gate=page.locator("#nu-pack-gate")
        main_identity=page.locator("#nu-pack-identity")
        main_identity_text=await main_identity.text_content()
        if "MAIN LIVE-PACK" not in main_identity_text or "SHA" not in main_identity_text: raise RuntimeError("Main runtime identity content is missing")
        if await main_identity.get_attribute("role")!="status" or await main_identity.get_attribute("aria-live")!="polite": raise RuntimeError("Main pack identity is not announced accessibly")
        if await main_identity.evaluate("(e)=>getComputedStyle(e).visibility")!="hidden" or float(await main_identity.evaluate("(e)=>getComputedStyle(e).opacity"))>0.01:
            raise RuntimeError("Main pack identity must be hidden in the default state")
        if await page.locator("#nu-pack-gate-mount").evaluate("(e)=>e.getBoundingClientRect().width")>90:
            raise RuntimeError("Hidden identity card must not reserve visual layout width beside the portal")
        # The portal is intentionally zero-layout until the calibration notice is dismissed.
        await reveal_gate_after_intro_dismissal(page, "close")
        menu_box=await page.locator("#menu-open").bounding_box()
        gate_box=await gate.bounding_box()
        if not menu_box or not gate_box or gate_box["y"] < menu_box["y"]+menu_box["height"]+6:
            raise RuntimeError("Gate Pack must sit below the Home MENU control and never overlap it")
        await page.locator("#menu-open").click()
        await page.locator("#menu.open").wait_for(timeout=15000)
        if await page.locator('#menu a[href="#library-section"]').count():
            raise RuntimeError("Game Library must not be duplicated as a Menu destination")
        if await page.locator('#menu .menu-item').filter(has_text="GAME LIBRARY").count():
            raise RuntimeError("Game Library label must not appear in the Menu")
        await page.locator("#menu-close").click()
        await page.locator("#menu-open").click()
        await page.locator("#menu.open").wait_for(timeout=15000)
        await page.locator("#menu-bag").click()
        await page.locator("#bag-view.active").wait_for(timeout=15000)
        if not await page.locator("#nu-pack-gate-mount").evaluate("(e)=>e.hidden && e.inert && e.getAttribute('aria-hidden')==='true'"):
            raise RuntimeError("Pack Gate must be fully hidden and inert outside the Home view")
        bag_gateway=page.locator("#nu-hex-gateway")
        await bag_gateway.wait_for(state="visible",timeout=15000)
        await bag_gateway.locator(".nu-gateway-trigger").hover()
        await page.wait_for_timeout(650)
        await bag_gateway.locator('[data-action="back"]').click()
        await page.locator("#home-view.active").wait_for(timeout=15000)
        await reveal_gate_after_intro_dismissal(page, "close")
        if await page.locator("#intro").is_visible(): raise RuntimeError("Top-level Home intro overlay must be dismissed before the Gate Pack interaction smoke")
        await gate.hover()
        await page.wait_for_function("() => { const e=document.getElementById('nu-pack-identity'); return e && getComputedStyle(e).visibility==='visible' && Number(getComputedStyle(e).opacity)>.95; }")
        card_box=await main_identity.bounding_box()
        if not card_box or card_box["width"]<160 or card_box["height"]<24:
            raise RuntimeError("Pack identity card must remain readable when revealed")
        if card_box["y"] <= menu_box["y"]+menu_box["height"]:
            raise RuntimeError("Revealed pack identity card must not cover the Home MENU control")
        await page.mouse.move(0,0)
        await page.wait_for_function("() => { const e=document.getElementById('nu-pack-identity'); return e && getComputedStyle(e).visibility==='hidden'; }")

        # Touch reveals the identity only while the finger is on the Gate; release dismisses it.
        mobile_context=await browser.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True)
        mobile_page=await mobile_context.new_page()
        mobile_response=await mobile_page.goto(base_url.rstrip("/")+"/index.html",wait_until="domcontentloaded")
        if not mobile_response or mobile_response.status!=200: raise RuntimeError("Mobile canonical entry did not return HTTP 200")
        await mobile_page.wait_for_url("**/main/index.html")
        mobile_gate=mobile_page.locator("#nu-pack-gate")
        mobile_identity=mobile_page.locator("#nu-pack-identity")
        await reveal_gate_after_intro_dismissal(mobile_page, "close")
        if await mobile_identity.evaluate("(e)=>getComputedStyle(e).visibility")!="hidden":
            raise RuntimeError("Mobile identity card must start hidden")
        mobile_menu_box=await mobile_page.locator("#menu-open").bounding_box()
        mobile_gate_box=await mobile_gate.bounding_box()
        if not mobile_menu_box or not mobile_gate_box or mobile_gate_box["y"]<=mobile_menu_box["y"]+mobile_menu_box["height"]+6:
            raise RuntimeError("Mobile Gate Pack must sit below the Home MENU control")
        await mobile_gate.evaluate("(e)=>e.dispatchEvent(new PointerEvent('pointerdown',{bubbles:true,cancelable:true,pointerType:'touch',pointerId:17,isPrimary:true,button:0}))")
        await mobile_page.wait_for_function("() => { const e=document.getElementById('nu-pack-identity'); return e && getComputedStyle(e).visibility==='visible'; }")
        mobile_card_box=await mobile_identity.bounding_box()
        if not mobile_card_box or mobile_card_box["width"]<160 or mobile_card_box["height"]<24:
            raise RuntimeError("Mobile pack identity card must remain readable while touched")
        if mobile_card_box["y"]<=mobile_menu_box["y"]+mobile_menu_box["height"]:
            raise RuntimeError("Mobile pack identity card must not cover the Home MENU control")
        await mobile_gate.evaluate("(e)=>e.dispatchEvent(new PointerEvent('pointerup',{bubbles:true,cancelable:true,pointerType:'touch',pointerId:17,isPrimary:true,button:0}))")
        await mobile_page.wait_for_function("() => { const e=document.getElementById('nu-pack-identity'); return e && getComputedStyle(e).visibility==='hidden'; }")
        await mobile_context.close()
        if (await gate.inner_text()).strip():
            raise RuntimeError("Gate Pack portal must not display visible words or options")
        if not (await gate.get_attribute("aria-label")):
            raise RuntimeError("Text-free Gate Pack portal must retain an accessible name")
        await hold(gate,page)
        await page.get_by_text("Do you want to test the Emergency Pack?",exact=True).wait_for()
        dialog_identity=await page.locator("#nu-pack-gate-current").text_content()
        if dialog_identity.strip()!=main_identity_text.strip(): raise RuntimeError("Main transition dialog does not identify the exact current Main pack")
        await page.wait_for_function("document.body.classList.contains('nu-pack-gate-open')")
        await page.get_by_role("button",name="Stay here").click()
        await page.wait_for_function("!document.body.classList.contains('nu-pack-gate-open')")
        if await page.locator("#nu-pack-gate").count()!=1: raise RuntimeError("Declining Gate Pack did not preserve Main")
        await hold(gate,page)
        await page.get_by_role("button",name="Test Emergency Pack").click()
        await page.wait_for_url("**/emergency/emergency-demo.html")
        await assert_page_transition(page,"Emergency wrapper")
        await page.get_by_text("DEMO READY",exact=True).wait_for(timeout=90000)
        frame=page.frame_locator("#game")
        await assert_page_transition(frame,"Emergency Home iframe")
        await frame.locator("#nu-pack-gate").wait_for(state="attached", timeout=30000)
        await frame.locator("#nu-pack-identity").wait_for(state="attached")
        emergency_identity=frame.locator("#nu-pack-identity")
        emergency_identity_text=await emergency_identity.text_content()
        if "EMERGENCY LIVE-PACK" not in emergency_identity_text or "SHA" not in emergency_identity_text: raise RuntimeError("Emergency runtime identity content is missing")
        if await emergency_identity.get_attribute("role")!="status" or await emergency_identity.get_attribute("aria-live")!="polite": raise RuntimeError("Emergency pack identity is not announced accessibly")
        if await emergency_identity.evaluate("(e)=>getComputedStyle(e).visibility")!="hidden":
            raise RuntimeError("Emergency pack identity must be hidden in the default state")
        await reveal_gate_after_intro_dismissal(frame, "close")
        await frame.locator("#nu-pack-gate").hover()
        await page.wait_for_function("() => { const f=document.querySelector('#game'); const e=f?.contentDocument?.getElementById('nu-pack-identity'); return e && getComputedStyle(e).visibility==='visible'; }")
        await page.mouse.move(0,0)
        await page.wait_for_function("() => { const f=document.querySelector('#game'); const e=f?.contentDocument?.getElementById('nu-pack-identity'); return e && getComputedStyle(e).visibility==='hidden'; }")
        if await frame.locator("#hp-bar #arcane-shield-panel").count()!=1: raise RuntimeError("Emergency Shield control is not docked in the HP frame")
        if await frame.locator("#hp-pill-use img[src='./assets/nu-hp-pill-golden-pixel.svg']").count()!=1: raise RuntimeError("Emergency HP capsule SVG is missing")
        if await frame.locator("#arcane-shield-panel img[src='./assets/material/nu-arcane-shield.svg']").count()!=1: raise RuntimeError("Emergency Shield SVG is missing")
        await page.screenshot(path=str(output/"gate-pack-emergency-desktop.png"),full_page=True)

        # Emergency memory survives refresh, then is cleared only on confirmed Gate Pack exit.
        await page.evaluate("localStorage.setItem('nu-emergency-world-save-v1', JSON.stringify({turn:4}))")
        await page.evaluate("localStorage.setItem('nu-world-save-v1', JSON.stringify({main:'preserve'}))")
        await page.reload()
        await page.get_by_text("DEMO READY",exact=True).wait_for(timeout=90000)
        await page.wait_for_function("localStorage.getItem('nu-emergency-world-save-v1') !== null")
        # A long idle interval expires only Emergency's temporary memory.
        await page.evaluate("""() => {
          const stale = Date.now() - 25*60*60*1000;
          localStorage.setItem('nu.emergency.session.v1', JSON.stringify({startedAt:stale,lastActivity:stale}));
        }""")
        await page.reload()
        await page.get_by_text("DEMO READY",exact=True).wait_for(timeout=90000)
        await page.wait_for_function("localStorage.getItem('nu-emergency-world-save-v1') === null")
        await page.evaluate("localStorage.setItem('nu-emergency-world-save-v1', JSON.stringify({turn:5}))")
        emergency_frame=page.frame_locator("#game")
        if await emergency_frame.locator(".nu-gateway-item").count()!=3:
            raise RuntimeError("Emergency Gateway must have exactly three destinations")
        emergency_actions=await emergency_frame.locator(".nu-gateway-item").evaluate_all("(els)=>els.map(e=>e.dataset.action)")
        if emergency_actions!=["profile","menu","back"]:
            raise RuntimeError("Emergency Gateway destinations/order are incorrect: "+str(emergency_actions))
        if await emergency_frame.locator("#nu-hex-gateway").evaluate("(e)=>getComputedStyle(e).display")!="none":
            raise RuntimeError("Emergency Gateway must not render on its Home page")
        # Exercise the Emergency Studio Gateway and prove it stays inside Emergency.
        await page.locator("#game").evaluate("(el)=>{el.src='./pixel-art-studio.html'}")
        await emergency_frame.locator(".nu-gateway-item").first.wait_for(timeout=30000)
        await assert_page_transition(emergency_frame,"Emergency Studio")
        if await emergency_frame.locator("#nu-pack-gate-mount").count():
            raise RuntimeError("Emergency Pack Gate must not be mounted on Studio")
        if await emergency_frame.locator(".nu-gateway-item").count()!=3:
            raise RuntimeError("Emergency Studio Gateway must have exactly three destinations")
        await emergency_frame.locator(".nu-gateway-trigger").hover()
        await page.wait_for_timeout(650)
        await emergency_frame.locator('[data-action="menu"]').click()
        await page.wait_for_function("document.querySelector('#game').contentWindow.location.pathname.endsWith('/emergency/index.html')")
        await emergency_frame.locator("#menu.open").wait_for(timeout=15000)
        # Exercise the Emergency Launcher Gateway independently of the Home and Studio gates.
        await page.locator("#game").evaluate("(el)=>{el.src='./launcher.html'}")
        await emergency_frame.locator("#nu-hex-gateway").wait_for(timeout=30000)
        if await emergency_frame.locator("#nu-pack-gate-mount").count():
            raise RuntimeError("Emergency Pack Gate must not be mounted on the Launcher page")
        # Emergency Launcher intentionally has no page-transition overlay; its Gateway is tested separately.
        emergency_launcher_gateway=emergency_frame.locator("#nu-hex-gateway")
        await assert_runtime_identity(emergency_frame,"EMERGENCY TEST PACK · RUNNING",emergency_pack_sha,"Emergency")
        if await emergency_launcher_gateway.evaluate("(e)=>getComputedStyle(e).display")=="none":
            raise RuntimeError("Emergency Launcher Gateway is hidden")
        if not await emergency_frame.locator("body").evaluate("(e)=>e.classList.contains('nu-gateway-utility-active')"):
            raise RuntimeError("Emergency Launcher must declare the utility Gateway scope")
        emergency_launcher_actions=await emergency_launcher_gateway.locator(".nu-gateway-item").evaluate_all("(els)=>els.map(e=>e.dataset.action)")
        emergency_launcher_labels=await emergency_launcher_gateway.locator(".nu-gateway-item").evaluate_all("(els)=>els.map(e=>e.innerText.trim())")
        if emergency_launcher_actions!=["profile","menu","back"] or emergency_launcher_labels!=["👤 PROFILE","📋 MENU","🏠 HOME"]:
            raise RuntimeError("Emergency Launcher Gateway contract mismatch")
        await emergency_launcher_gateway.locator(".nu-gateway-trigger").hover()
        await page.wait_for_timeout(650)
        await emergency_launcher_gateway.locator('[data-action="profile"]').click()
        await emergency_frame.locator("#profile-view.active").wait_for(timeout=15000)
        await page.locator("#game").evaluate("(el)=>{el.src='./launcher.html'}")
        await emergency_launcher_gateway.wait_for(timeout=30000)
        await emergency_launcher_gateway.locator(".nu-gateway-trigger").hover()
        await page.wait_for_timeout(650)
        await emergency_launcher_gateway.locator('[data-action="menu"]').click()
        await emergency_frame.locator("#menu.open").wait_for(timeout=15000)
        await page.locator("#game").evaluate("(el)=>{el.src='./index.html'}")
        await emergency_frame.locator("#nu-pack-gate").wait_for(state="attached", timeout=30000)
        await emergency_frame.locator("#nu-page-transition").wait_for(state="hidden",timeout=15000)
        await reveal_gate_after_intro_dismissal(emergency_frame, "close")
        emergency_gate=emergency_frame.locator("#nu-pack-gate")
        if (await emergency_gate.inner_text()).strip():
            raise RuntimeError("Emergency Gate Pack portal must not display visible words or options")
        if not (await emergency_gate.get_attribute("aria-label")):
            raise RuntimeError("Emergency Gate Pack portal must retain an accessible name")
        await hold(emergency_gate,page)
        await emergency_frame.get_by_text("Do you want to return to the Live Pack?",exact=True).wait_for()
        emergency_dialog_identity=await emergency_frame.locator("#nu-pack-gate-current").text_content()
        if emergency_dialog_identity.strip()!=emergency_identity_text.strip(): raise RuntimeError("Emergency transition dialog does not identify the exact current Emergency pack")
        await emergency_frame.get_by_role("button",name="Return to Live Pack").click()
        await page.wait_for_url("**/main/index.html")
        if await page.evaluate("localStorage.getItem('nu-emergency-world-save-v1')") is not None:
            raise RuntimeError("Emergency temporary memory was not cleared on confirmed exit")
        if await page.evaluate("localStorage.getItem('nu-world-save-v1')") is None:
            raise RuntimeError("Main persistent memory was cleared by Emergency exit")

        # Pixel Art Studio Gateway must expose only Profile, List/Menu and Home; no Gate Pack outside Home.
        studio=await page.goto(base_url.rstrip("/")+"/main/pixel-art-studio.html",wait_until="domcontentloaded")
        if not studio or studio.status!=200: raise RuntimeError("Pixel Art Studio did not load")
        if await page.locator(".nu-gateway-item").count()!=3: raise RuntimeError("Studio Gateway must have exactly three destinations")
        actions=await page.locator(".nu-gateway-item").evaluate_all("(els)=>els.map(e=>e.dataset.action)")
        if actions!=["profile","menu","back"]: raise RuntimeError("Studio Gateway destinations/order are incorrect: "+str(actions))
        if await page.locator("#nu-pack-gate").count(): raise RuntimeError("Gate Pack must not render in Pixel Art Studio")
        await page.locator(".nu-gateway-trigger").hover()
        await page.wait_for_timeout(650)
        await page.locator('[data-action="menu"]').click()
        await page.locator("#menu.open").wait_for(timeout=15000)
        if await page.locator('#menu a[href="./launcher.html"]').count()!=1: raise RuntimeError("Launcher is missing from the Menu")
        if await page.locator('#menu a[href="./casino.html"]').count()!=1: raise RuntimeError("Casino is missing from the Menu")
        await page.locator("#menu-close").click()
        await page.goto(base_url.rstrip("/")+"/main/pixel-art-studio.html",wait_until="domcontentloaded")
        await page.locator("#pixel-canvas").wait_for(state="visible")
        await page.screenshot(path=str(output/"studio-gateway-desktop.png"),full_page=True)
        await page.goto(base_url.rstrip("/")+"/main/casino.html",wait_until="domcontentloaded")
        casino_gateway=page.locator("#nu-hex-gateway")
        await casino_gateway.wait_for(state="attached")
        casino_actions=await casino_gateway.locator(".nu-gateway-item").evaluate_all("(els)=>els.map(e=>e.dataset.action)")
        if casino_actions!=["profile","menu","back"]: raise RuntimeError("Casino Gateway must expose Profile, Menu, Home only: "+str(casino_actions))
        await casino_gateway.locator(".nu-gateway-trigger").wait_for(state="visible",timeout=15000)

        await page.goto(base_url.rstrip("/")+"/main/sim-pixel-demo.html",wait_until="domcontentloaded")
        sim_gateway=page.locator("#nu-hex-gateway")
        await sim_gateway.wait_for(state="attached")
        sim_actions=await sim_gateway.locator(".nu-gateway-item").evaluate_all("(els)=>els.map(e=>e.dataset.action)")
        if sim_actions!=["profile","menu","back"]: raise RuntimeError("SIM PIXEL test slice must have the three-action Gateway: "+str(sim_actions))
        await sim_gateway.locator(".nu-gateway-trigger").wait_for(state="visible",timeout=15000)
        if await page.locator("#nu-pack-gate").count(): raise RuntimeError("Gate Pack must not render in SIM PIXEL test slice")

        await page.goto(base_url.rstrip("/")+"/main/launcher.html",wait_until="domcontentloaded")
        gateway=page.locator("#nu-hex-gateway")
        await gateway.wait_for(state="attached")
        if await gateway.locator(".nu-gateway-item").count()!=3: raise RuntimeError("Launcher Gateway must expose exactly three destinations")
        launcher_actions=await gateway.locator(".nu-gateway-item").evaluate_all("(els)=>els.map(e=>e.dataset.action)")
        if launcher_actions!=["profile","menu","back"]: raise RuntimeError("Launcher Gateway order is incorrect: "+str(launcher_actions))
        if await gateway.evaluate("(e)=>getComputedStyle(e).display")=="none": raise RuntimeError("Launcher Gateway is hidden")
        if not await page.locator("body").evaluate("(e)=>e.classList.contains('nu-gateway-utility-active')"): raise RuntimeError("Launcher must declare the utility Gateway scope before script initialization")
        launcher_labels=await gateway.locator(".nu-gateway-item").evaluate_all("(els)=>els.map(e=>e.innerText.trim())")
        if launcher_labels!=["👤 PROFILE","📋 MENU","🏠 HOME"]: raise RuntimeError("Launcher Gateway labels are not child-readable: "+str(launcher_labels))
        await page.locator('[data-launcher-tab="identities"]').click()
        await page.locator("#runtime-identity-list .identity-card").wait_for(timeout=15000)
        runtime_text=await page.locator("#runtime-identity-list").inner_text()
        if "Main Live-Pack" not in runtime_text or "Pack SHA" not in runtime_text: raise RuntimeError("Launcher passport does not identify the active Main pack")
        await hold(gateway.locator(".nu-gateway-trigger"),page)
        await gateway.locator('[data-action="profile"]').click()
        await page.locator("#profile-view.active").wait_for(timeout=15000)
        await page.go_back()
        await page.locator("#nu-hex-gateway").wait_for(state="attached")
        gateway=page.locator("#nu-hex-gateway")
        await hold(gateway.locator(".nu-gateway-trigger"),page)
        await gateway.locator('[data-action="menu"]').click()
        await page.locator("#menu.open").wait_for(timeout=15000)
        # Menu is a Home surface. Use its Launcher entry to return to the Launcher;
        # do not expect the in-pack Gateway to remain visible on Home.
        await page.locator('#menu a[href="./launcher.html"]').click()
        await page.wait_for_url("**/main/launcher.html")
        gateway=page.locator("#nu-hex-gateway")
        await gateway.locator(".nu-gateway-trigger").wait_for(state="visible",timeout=15000)
        await hold(gateway.locator(".nu-gateway-trigger"),page)
        await gateway.locator('[data-action="back"]').click()
        await page.wait_for_url("**/main/index.html")
        if await page.locator("#nu-hex-gateway").evaluate("(e)=>getComputedStyle(e).display")!="none":
            raise RuntimeError("Gateway must remain hidden on Home by the owner navigation contract")
        # A standalone Main Studio page has the shared loader but never mounts the Pack Gate.
        await page.goto(base_url.rstrip("/")+"/main/pixel-art-studio.html",wait_until="domcontentloaded")
        await assert_page_transition(page,"Main Studio")
        if await page.locator("#nu-pack-gate-mount").count():
            raise RuntimeError("Pack Gate must not be mounted on Main Studio")
        await page.goto(base_url.rstrip("/")+"/main/index.html",wait_until="domcontentloaded")
        await assert_page_transition(page,"Main Home after Studio")
        await reveal_gate_after_intro_dismissal(page, "close")

        # Measure the Gate Pack hit target across narrow, standard, wide and landscape touch layouts.
        gate_geometry = await assert_gate_geometry_matrix(browser, base_url)
        await assert_gate_after_calibration_confirmation(browser, base_url)
        if not skip_core_games:
            await assert_core_games_playable(browser, base_url)

        # Mobile identity is transient: visible during contact, hidden on release.
        mobile_context=await browser.new_context(viewport={"width":390,"height":844},is_mobile=True,has_touch=True)
        mobile_page=await mobile_context.new_page()
        mobile_page.on("pageerror",lambda e: errors.append(str(e)))
        if await mobile_page.evaluate("matchMedia('(hover:hover) and (pointer:fine)').matches"):
            raise RuntimeError("Touch browser must not use sticky desktop-hover disclosure")
        mobile_response=await mobile_page.goto(base_url.rstrip("/")+"/index.html",wait_until="domcontentloaded")
        if not mobile_response or mobile_response.status!=200: raise RuntimeError("Mobile canonical entry did not return HTTP 200")
        await mobile_page.wait_for_url("**/main/index.html")
        await mobile_page.locator("#nu-page-transition").wait_for(state="hidden",timeout=15000)
        await reveal_gate_after_intro_dismissal(mobile_page, "close")
        mobile_identity=mobile_page.locator("#nu-pack-identity")
        mobile_gate=mobile_page.locator("#nu-pack-gate")
        await mobile_identity.wait_for(state="attached",timeout=15000)
        await mobile_gate.wait_for(state="attached",timeout=15000)
        if await mobile_identity.evaluate("(e)=>getComputedStyle(e).visibility")!="hidden":
            raise RuntimeError("Mobile pack identity must be hidden before touch")
        await mobile_gate.tap()
        await mobile_page.wait_for_function("() => { const e=document.getElementById('nu-pack-identity'); return e && getComputedStyle(e).visibility==='hidden' && !e.parentElement.classList.contains('nu-pack-identity-revealed'); }")
        await mobile_page.evaluate("document.getElementById('home-view').classList.remove('active')")
        await mobile_page.wait_for_function("() => { const m=document.getElementById('nu-pack-gate-mount'); return m.hidden && !m.classList.contains('nu-pack-identity-revealed'); }")
        await mobile_page.evaluate("document.getElementById('home-view').classList.add('active')")
        await mobile_page.wait_for_function("() => { const m=document.getElementById('nu-pack-gate-mount'); const e=document.getElementById('nu-pack-identity'); return !m.hidden && getComputedStyle(e).visibility==='hidden'; }")
        await mobile_page.locator("body").tap(position={"x":12,"y":12})
        await mobile_page.wait_for_function("() => { const e=document.getElementById('nu-pack-identity'); return e && getComputedStyle(e).visibility==='hidden' && !e.parentElement.classList.contains('nu-pack-identity-revealed'); }")
        if errors: raise RuntimeError("Browser page errors: "+" | ".join(errors[:5]))
        (output/"dual-pack-browser-smoke.json").write_text(json.dumps({
            "status":"PASS","canonicalEntry":"Main default","gatePack":"conditional two-way transition",
            "emergencyMemory":"refresh-preserved / exit-cleared","mainMemory":"preserved",
            "studioGateway":actions,"casinoGateway":casino_actions,"simPixelGateway":sim_actions,"launcherGateway":["profile","menu","home"],"gateGeometry":gate_geometry,"svgExport":"PASS","pageErrors":errors
        },indent=2)+"\n",encoding="utf-8")
        await context.close(); await browser.close()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--base-url",required=True)
    parser.add_argument("--output-dir",type=Path,default=Path("artifacts/dual-pack-smoke"))
    parser.add_argument("--skip-core-games",action="store_true")
    args=parser.parse_args(); args.output_dir.mkdir(parents=True,exist_ok=True)
    asyncio.run(run(args.base_url,args.output_dir,args.skip_core_games))
if __name__=="__main__": main()
