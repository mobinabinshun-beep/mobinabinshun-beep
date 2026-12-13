from __future__ import annotations

import subprocess
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class HumanQARegressionTests(unittest.TestCase):
    def read(self, path: str) -> str:
        return (ROOT / path).read_text(encoding="utf-8")

    def test_pixel_studio_svg_vectorizer_emits_parseable_svg(self):
        script = r"""
const vectorizer = require("./nu-svg-vectorizer.js");
const pixels = Array(16).fill(null);
pixels[0] = "#ff0000";
pixels[1] = "#ff0000";
pixels[4] = "#ff0000";
pixels[5] = "#ff0000";
pixels[10] = "#00ff00";
const result = vectorizer.vectorize(pixels, 4, 4, { mode: "contours" });
if (!result || !result.source || result.pathCount < 2) {
  throw new Error("Vectorizer did not produce the expected editable paths");
}
process.stdout.write(result.source);
"""
        result = subprocess.run(
            ["node", "-e", script],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        svg = ET.fromstring(result.stdout)
        self.assertEqual(svg.tag, "{http://www.w3.org/2000/svg}svg")
        paths = svg.findall(".//{http://www.w3.org/2000/svg}path")
        self.assertGreaterEqual(len(paths), 2)

    def test_pixel_studio_download_fallback_targets_visible_panel(self):
        source = self.read("nu-pixel-art-studio.js")
        self.assertIn("function download(blob,name,fallbackId)", source)
        self.assertIn('const fallback=$(fallbackId||"export-download-fallback")', source)
        self.assertIn('download(new Blob([r.source],{type:"image/svg+xml;charset=utf-8"}),name,"adv-export-downloads")', source)
        self.assertIn('$("export-ico").onclick=()=>exportIco("export-download-fallback")', source)
        self.assertIn("if(details)details.open=true", source)

    def test_arcane_shield_panel_is_nested_in_hp_frame(self):
        html = self.read("index.html")
        hp_start = html.index('<div class="hp-bar" id="hp-bar">')
        panel_start = html.index('<div id="arcane-shield-panel"', hp_start)
        hp_close = html.index('</div><div class="bars">', panel_start)
        self.assertLess(hp_start, panel_start)
        self.assertLess(panel_start, hp_close)
        self.assertEqual(html.count('id="arcane-shield-panel"'), 1)

        game = self.read("nu-games.js")
        self.assertIn('hpBar.classList.toggle("has-arcane-shield",visible)', game)
        self.assertIn("panel.hidden=!visible", game)
        self.assertIn('panel.classList.toggle("charge-only",chargeOnly)', game)
        self.assertIn("button.hidden=!canCharge", game)

        css = self.read("nu-arcane-shield.css")
        self.assertIn("#game-view.active .hp-bar.has-arcane-shield .nu-arcane-shield", css)
        self.assertIn("@media(max-width:520px)", css)

    def test_xp_hud_hides_zero_progress_after_level_up(self):
        game = self.read("nu-games.js")
        profile = self.read("nu-player-ui.js")
        self.assertIn("xpWrap.hidden=xp<=0", game)
        self.assertIn('$("xp-fill").setAttribute("aria-valuenow",String(xp))', game)
        self.assertIn('$("xp-value").textContent=state.save.xp+" / 100"', game)
        self.assertIn('$("level-chip").textContent="LV "+state.save.level', game)
        self.assertIn('$("player-xp").parentElement.hidden=false', profile)
        self.assertIn('$("player-xp").textContent=s.xp+" / 100 XP"', profile)

    def test_exchange_transfer_lock_is_explained_as_read_only_scope(self):
        page = self.read("exchange.html")
        core = self.read("nu-exchange-core.js")
        self.assertIn("READ-ONLY QA PREVIEW", page)
        self.assertIn("CROSS_GAME_SETTLEMENT_DISABLED", core)
        self.assertIn("No game adapters have registered transfer-ready assets yet", page)


if __name__ == "__main__":
    unittest.main()
