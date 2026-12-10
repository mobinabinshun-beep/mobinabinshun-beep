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
                document.getElementById("game-view")?.classList.add("active");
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
                const mana=document.querySelector("#game-view .bars .bar-wrap:nth-of-type(2)");
                const mr=mana?.getBoundingClientRect();
                const manaRect=mr?{x:mr.x,y:mr.y,width:mr.width,height:mr.height,right:mr.right,bottom:mr.bottom}:null;
                const overlap=(a,b)=>{
                    if(!a||!b)return 0;
                    const w=Math.max(0,Math.min(a.right,b.right)-Math.max(a.x,b.x));
                    const h=Math.max(0,Math.min(a.bottom,b.bottom)-Math.max(a.y,b.y));
                    return w*h;
                };
                return {viewport:{width:innerWidth,height:innerHeight},hpBar:hp,shieldPanel:shield,
                        chargeButton:charge,hpPill:pill,manaBar:manaRect,
                        hpShieldOverlapArea:overlap(hp,shield)};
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
