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
        await page.mouse.click(bounds["x"] + bounds["width"] / 2, bounds["y"] + bounds["height"] / 2)
        await page.wait_for_function("""() => {
            const value = document.getElementById("pixel-count")?.textContent || "";
            return value && !value.startsWith("0");
        }""")
        results = []
        with tempfile.TemporaryDirectory(prefix="nugs-svg-") as folder:
            for mode in ("contours", "runs"):
                await page.locator("#vector-mode").select_option(mode)
                async with page.expect_download(timeout=15000) as pending:
                    await page.locator("#export-svg").click()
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
