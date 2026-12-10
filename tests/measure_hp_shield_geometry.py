"""Browser geometry regression for the Gen1 HP / Arcane Shield HUD."""
import asyncio, json, os
from pathlib import Path
from playwright.async_api import async_playwright

VIEWPORTS = {
    "desktop": {"width": 1440, "height": 900},
    "portrait": {"width": 390, "height": 844},
    "landscape": {"width": 844, "height": 390},
}

async def set_state(page, state):
    await page.evaluate("""state => {
        const game = document.getElementById("game-view");
        game?.classList.add("active");
        const hp = document.getElementById("hp-bar");
        const slot = document.getElementById("hp-shield-slot");
        const panel = document.getElementById("arcane-shield-panel");
        const button = document.getElementById("arcane-shield-charge");
        const bars = game?.querySelector(".bars");
        const mana = document.getElementById("mana-bar");
        const capsules = document.getElementById("mana-capsules");
        if (mana) {
            mana.style.display = "block";
            mana.style.width = "min(31vw, 260px)";
            mana.style.height = "13px";
        }
        if (state === "meter") {
            hp?.classList.add("has-arcane-shield");
            if (slot) slot.hidden = false;
            if (panel) panel.hidden = false;
            if (button) button.hidden = true;
            bars?.classList.remove("has-shield-charge");
            if (capsules) capsules.hidden = true;
        } else {
            hp?.classList.remove("has-arcane-shield");
            if (slot) slot.hidden = true;
            if (panel) panel.hidden = true;
            if (button) { button.hidden = false; button.disabled = false; }
            bars?.classList.add("has-shield-charge");
            if (capsules) {
                capsules.hidden = false;
                capsules.style.display = "flex";
                capsules.textContent = "MANA CAPSULES 2";
            }
        }
    }""", state)

async def measure(page):
    return await page.evaluate("""() => {
        const rect = element => {
            if (!element) return null;
            const r = element.getBoundingClientRect();
            return {x:r.x,y:r.y,width:r.width,height:r.height,right:r.right,bottom:r.bottom};
        };
        const hp=document.getElementById("hp-bar");
        const slot=document.getElementById("hp-shield-slot");
        const shield=document.getElementById("arcane-shield-panel");
        const charge=document.getElementById("arcane-shield-charge");
        const mana=document.getElementById("mana-bar");
        const bars=document.querySelector("#game-view .bars");
        const h=rect(hp),s=rect(shield),c=rect(charge),m=rect(mana),b=rect(bars);
        const center=r=>r?{x:(r.x+r.right)/2,y:(r.y+r.bottom)/2}:null;
        const cc=center(c),mc=center(m);
        const within=(outer,inner)=>!!outer&&!!inner&&inner.x>=outer.x-1&&inner.right<=outer.right+1&&inner.y>=outer.y-1&&inner.bottom<=outer.bottom+1;
        return {
            viewport:{width:innerWidth,height:innerHeight},
            hpBar:h,shieldSlot:rect(slot),shieldPanel:s,chargeButton:c,manaBar:m,bars:b,
            hpContainsShield:!!hp&&!!shield&&hp.contains(shield),
            shieldWithinHp:within(h,s),
            chargeInBars:!!bars&&!!charge&&bars.contains(charge),
            chargeManaDistance:cc&&mc?Math.hypot(cc.x-mc.x,cc.y-mc.y):null,
            hpCenterOffset:h?Math.abs((h.x+h.right)/2-innerWidth/2):null,
            hpNoHorizontalOverflow:!!h&&h.x>=0&&h.right<=innerWidth
        };
    }""")

async def main():
    output=Path("artifacts/hp-shield-geometry")
    output.mkdir(parents=True,exist_ok=True)
    results={}
    async with async_playwright() as p:
        browser=await p.chromium.launch()
        for name,viewport in VIEWPORTS.items():
            page=await browser.new_page(viewport=viewport)
            await page.goto("http://127.0.0.1:8766/index.html",wait_until="networkidle")
            results[name]={}
            for state in ("meter","charge"):
                await set_state(page,state)
                await page.wait_for_timeout(100)
                data=await measure(page)
                results[name][state]=data
                await page.screenshot(path=str(output/f"{name}-{state}.png"),full_page=True)
                if state=="meter":
                    assert data["hpContainsShield"], f"{name}: Shield meter is not inside HP frame: {data}"
                    assert data["shieldWithinHp"], f"{name}: Shield meter overflows HP frame: {data}"
                    assert data["hpCenterOffset"] < 1, f"{name}: HP frame moved off center: {data}"
                    assert data["hpNoHorizontalOverflow"], f"{name}: HP frame exceeds viewport: {data}"
                    assert data["chargeButton"] is not None
                else:
                    assert data["chargeInBars"], f"{name}: charge control is not in Mana HUD group: {data}"
                    assert data["chargeManaDistance"] < 180, f"{name}: charge control is too far from Mana bar: {data}"
                    assert data["chargeButton"]["x"] >= 0 and data["chargeButton"]["right"] <= viewport["width"], f"{name}: charge control overflows viewport: {data}"
            await page.close()
        await browser.close()
    rendered=json.dumps(results,ensure_ascii=False,indent=2)
    (output/"measurements.json").write_text(rendered+"\n",encoding="utf-8")
    summary=os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary,"a",encoding="utf-8") as f:
            f.write("Gen1 HP / Shield geometry regression — PASS\n\n"+rendered+"\n")
    print(rendered)

if __name__=="__main__":
    asyncio.run(main())
