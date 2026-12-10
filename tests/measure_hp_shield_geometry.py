"""Read-only Playwright measurement of current Gen1 HP/Shield HUD geometry."""
import asyncio, json, os
from pathlib import Path
from playwright.async_api import async_playwright

VIEWPORTS = {
    "desktop": {"width": 1440, "height": 900},
    "portrait": {"width": 390, "height": 844},
    "landscape": {"width": 844, "height": 390},
}

async def main():
    output = Path("artifacts/hp-shield-geometry")
    output.mkdir(parents=True, exist_ok=True)
    results = {}
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        for name, viewport in VIEWPORTS.items():
            page = await browser.new_page(viewport=viewport)
            await page.goto("http://127.0.0.1:8766/index.html", wait_until="networkidle")
            await page.evaluate("""() => {
                const game = document.getElementById("game-view");
                game?.classList.add("active");
                const bars = game?.querySelector(".bars");
                const mana = bars?.querySelectorAll(".bar-wrap")[1];
                if (mana) {
                    mana.style.display = "block";
                    mana.style.width = "min(34vw, 260px)";
                    mana.style.height = "13px";
                }
                for (const id of ["arcane-shield-panel", "arcane-shield-charge", "hp-pill-use"]) {
                    const element = document.getElementById(id);
                    if (element) element.hidden = false;
                }
            }""")
            await page.wait_for_timeout(100)
            measured = await page.evaluate("""() => {
                const rect = id => {
                    const e = document.getElementById(id);
                    if (!e) return null;
                    const r = e.getBoundingClientRect(), s = getComputedStyle(e);
                    return {x:r.x,y:r.y,width:r.width,height:r.height,right:r.right,bottom:r.bottom,
                            display:s.display,visibility:s.visibility,hidden:e.hidden};
                };
                const hp=rect("hp-bar"), shield=rect("arcane-shield-panel"),
                      charge=rect("arcane-shield-charge"), pill=rect("hp-pill-use");
                const manaCapsules=rect("mana-capsules");
                const br=document.querySelector("#game-view .bars")?.getBoundingClientRect();
                const barsRect=br?{x:br.x,y:br.y,width:br.width,height:br.height,right:br.right,bottom:br.bottom}:null;
                const overlap=(a,b)=>{
                    if(!a||!b)return 0;
                    const w=Math.max(0,Math.min(a.right,b.right)-Math.max(a.x,b.x));
                    const h=Math.max(0,Math.min(a.bottom,b.bottom)-Math.max(a.y,b.y));
                    return w*h;
                };
                const center=r=>r?{x:(r.x+r.right)/2,y:(r.y+r.bottom)/2}:null;
                const cc=center(charge),bc=center(barsRect),mc=center(manaCapsules);
                const chargeBarsDistance=cc&&bc?Math.hypot(cc.x-bc.x,cc.y-bc.y):null;
                const chargeManaCapsulesDistance=cc&&mc?Math.hypot(cc.x-mc.x,cc.y-mc.y):null;
                return {viewport:{width:innerWidth,height:innerHeight},bars:barsRect,
                        hpBar:hp,shieldPanel:shield,chargeButton:charge,hpPill:pill,manaCapsules,
                        chargeBarsDistance,chargeManaCapsulesDistance,hpShieldOverlapArea:overlap(hp,shield)};
            }""")
            results[name] = measured
            await page.screenshot(path=str(output / f"{name}.png"), full_page=True)
            await page.close()
        await browser.close()
    rendered = json.dumps(results, ensure_ascii=False, indent=2)
    (output / "measurements.json").write_text(rendered + "\n", encoding="utf-8")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write("Gen1 HP / Shield geometry read-only baseline\n\n" + rendered + "\n")
    print(rendered)

if __name__ == "__main__":
    asyncio.run(main())
