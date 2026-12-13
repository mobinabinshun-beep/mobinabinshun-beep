"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");

const root = path.resolve(__dirname, "..");
const read = file => fs.readFileSync(path.join(root, file), "utf8");
const html = read("index.html");
const css = read("nu-world.css");
const engine = read("nu-background-engine.js");
const runtime = read("nu-graphics-runtime.js");

test("public runtime targets the documented SVG and validates its exact source bytes", () => {
  assert.match(engine, /const ASSET="\.\/assets\/nu-world-background\.svg"/);
  const assetPath = path.join(root, "assets/nu-world-background.svg");
  assert.ok(fs.existsSync(assetPath), "canonical SVG must be present in the candidate");
  const bytes = fs.readFileSync(assetPath);
  assert.ok(bytes.length > 0, "canonical SVG must not be empty");
  const gitBlobSha = crypto.createHash("sha1")
    .update(Buffer.from("blob " + bytes.length + "\0"))
    .update(bytes)
    .digest("hex");
  assert.equal(gitBlobSha, "e2d6e7cd48f32a45b6fd80e7d613f5805b2c79ad");
  assert.equal(crypto.createHash("sha256").update(bytes).digest("hex"), "af78c5174d5ed65e8a00bfcd9c091c091545294e1306b028da9843e8190a767b");
});
test("demo page loads the image-first engine and the engine points to the local public asset", () => {
  assert.match(html, /<script src="\.\/nu-background-engine\.js(?:\?[^"]*)?"><\/script>/);
  assert.match(engine, /const ASSET="\.\/assets\/nu-world-background\.svg"/);
  assert.match(engine, /img\.onload=/);
  assert.match(engine, /nu-image-scene-active/);
  assert.match(engine, /img\.onerror=/);
  assert.match(engine, /world\.classList\.add\("calibrated"\)/);
  assert.match(css, /\.world\{opacity:0/);
  assert.match(css, /\.world\.calibrated\{opacity:1/);
});

test("background image is the deepest world layer while scene layers remain available above it", () => {
  assert.match(engine, /z-index:var\(--nu-layer-world-background,0\);overflow:hidden/);
  assert.match(engine, /world\.insertBefore\(node,world\.firstChild\)/);
  assert.match(engine,/className="nu-world-background"/);
  assert.match(css, /world>\.sky\{position:absolute;z-index:var\(--nu-layer-world-atmosphere,1\)!important/);
  assert.match(html, /<div class="sky"><\/div>/);
  assert.doesNotMatch(css, /world\.nu-image-scene-active[\s\S]{0,180}display:none!important/);
});

test("SVG-only policy keeps the canonical background and quarantines procedural renderers", () => {
  assert.match(runtime, /if\(!status\.loaded\)/);
  assert.match(runtime, /world\.style\.background="radial-gradient/);
  assert.match(runtime, /NUDynamicLayers&&g\.NUDynamicLayers\.stop&&g\.NUDynamicLayers\.stop\(\)/);
  assert.match(runtime, /NUPixelWorld&&g\.NUPixelWorld\.setEnabled&&g\.NUPixelWorld\.setEnabled\(false\)/);
  assert.match(runtime, /visualOverlays:"svg-only"/);
  assert.doesNotMatch(runtime, /NUDynamicLayers&&g\.NUDynamicLayers\.apply/);
});


test("pixel-faithful review mode shows the full artwork and bounds camera exploration", () => {
  assert.match(engine, /object-fit:contain/);
  assert.match(engine, /fit:"contain"/);
  assert.match(engine, /cameraZoom=Math\.max\(1,Math\.min\(3/);
  assert.match(engine, /artworkWidth=\(img\.naturalWidth\|\|width\)\*fit/);
  assert.match(css, /object-fit:contain!important/);
  assert.match(css, /#nu-background-image:after\{display:none!important\}/);
  assert.match(css, /--nu-camera-zoom/);
});

test("public demo exposes runtime diagnostics for the world background",()=>{
 assert.match(engine,/dataset.state="loading"/);
 assert.match(engine,/dataset.state="loaded"/);
 assert.match(engine,/dataset.state="error"/);
 assert.match(engine,/naturalWidth:img/);
 assert.doesNotMatch(html,/id="nu-background-diagnostics"/);
});

test("interactive page content is stacked above the isolated world background", () => {
  assert.match(css, /\.world>\.nu-world-background\{[\s\S]*?z-index:var\(--nu-layer-world-background,0\)!important/);
  assert.match(css, /\.world>\.shell\{position:relative!important;z-index:var\(--nu-layer-world-content\)!important/);
  assert.match(css, /\.world>\.nu-world-background\{[^}]*pointer-events:none!important/);
});
