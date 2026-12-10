"""Browser-level SVG download regression test for N.U Pixel Art Studio."""
import asyncio
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(accept_downloads=True, viewport={"width": 1280, "height": 900})
        page = await context.new_page()
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        await page.goto("http://127.0.0.1:8765/pixel-art-studio.html", wait_until="networkidle")
        canvas = page.locator("#pixel-canvas")
        await canvas.wait_for()
        await page.locator("#desktop-tools-toggle").click()
        await page.locator('[data-tool="pencil"]').wait_for(state="visible")
        await page.locator('[data-tool="pencil"]').click()
        await page.locator("#custom-color").evaluate("""el => {
            el.value = "#ff0000";
            el.dispatchEvent(new Event("input", { bubbles: true }));
        }""")
        bounds = await canvas.bounding_box()
        if not bounds or bounds["width"] <= 0 or bounds["height"] <= 0:
            raise AssertionError("pixel canvas has no visible browser bounds")
        await canvas.click(position={"x": bounds["width"] / 2, "y": bounds["height"] / 2}, timeout=10000)
        try:
            await page.wait_for_function("""() => {
                const value = document.getElementById("pixel-count")?.textContent || "";
                return value && !value.startsWith("0");
            }""", timeout=5000)
        except Exception:
            diagnostics = await page.evaluate("""() => ({
                pixelCount: document.getElementById("pixel-count")?.textContent,
                pencilPressed: document.querySelector('[data-tool="pencil"]')?.getAttribute("aria-pressed"),
                canvasBounds: (() => { const r=document.getElementById("pixel-canvas").getBoundingClientRect(); return {x:r.x,y:r.y,width:r.width,height:r.height}; })(),
                canvasPointerEvents: getComputedStyle(document.getElementById("pixel-canvas")).pointerEvents,
                centerElement: document.elementFromPoint(innerWidth/2, innerHeight/2)?.id || document.elementFromPoint(innerWidth/2, innerHeight/2)?.tagName
            })""")
            await page.screenshot(path="svg-download-failure.png", full_page=True)
            raise AssertionError("pixel drawing did not update counter: " + repr(diagnostics))
        await page.locator("#tab-export").evaluate("el => el.click()")
        await page.locator("#studio-dock").evaluate("""el => {
            el.style.display = "block";
            el.style.visibility = "visible";
            el.style.opacity = "1";
        }""")
        await page.locator("#panel-export").evaluate("el => { el.hidden = false; }")
        results = []
        with tempfile.TemporaryDirectory(prefix="nugs-svg-") as folder:
            for mode in ("contours", "runs"):
                await page.locator("#vector-mode").evaluate("(el, value) => { el.value = value; el.dispatchEvent(new Event('change', {bubbles:true})); }", mode)
                async with page.expect_download(timeout=15000) as pending:
                    await page.locator("#adv-svg").evaluate("el => el.click()")
                download = await pending.value
                path = Path(folder) / f"sample-{mode}.svg"
                await download.save_as(path)
                data = path.read_bytes()
                if not data or b"<svg" not in data or not data.rstrip().endswith(b"</svg>"):
                    raise AssertionError(f"{mode}: downloaded file is empty or structurally incomplete")
                root = ET.fromstring(data)
                if not root.tag.endswith("svg"):
                    raise AssertionError(f"{mode}: downloaded XML root is not SVG")
                if root.attrib.get("viewBox") != "0 0 32 32":
                    raise AssertionError(f"{mode}: unexpected SVG viewBox")
                if b"data:image/" in data:
                    raise AssertionError(f"{mode}: SVG unexpectedly embeds a raster image")
                results.append({"mode": mode, "bytes": len(data), "xml": "well-formed"})
        if errors:
            raise AssertionError("browser JavaScript errors: " + " | ".join(errors[:3]))
        print("PASS: browser SVG download and XML validation " + repr(results))
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
