"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const { test } = require("node:test");

const root = path.resolve(__dirname, "..");
const html = fs.readFileSync(path.join(root, "pack-hub/gate-pack-surgery.html"), "utf8");

test("Gate Pack remains local-only and closes controls on non-local hosts", () => {
  assert.match(html, /host==="localhost"/);
  assert.match(html, /if\(!local\)/);
  assert.match(html, /outer\.remove\(\)/);
  assert.match(html, /el\.disabled=true/);
  assert.match(html, /هیچ مسیر عمومی یا Pages برای آن فعال نیست/);
});

test("Sky isolation includes the canonical SVG background without freezing shared runtime APIs", () => {
  assert.match(html, /nu-gp-sky #nu-background-image/);
  assert.match(html, /nu-gp-sky \.nu-world-background/);
  assert.doesNotMatch(html, /NUBackgroundEngine\.setFrozen/);
  assert.doesNotMatch(html, /call\("background"/);
});

test("Renderer isolation is explicitly visual-only and does not change renderer runtime state", () => {
  assert.match(html, /nu-gp-renderers #pixel-world/);
  assert.match(html, /nu-gp-renderers #world-canvas/);
  assert.match(html, /جداسازی بصری/);
  assert.doesNotMatch(html, /NUPixelWorld\.setEnabled/);
});

test("Dynamic Layers targets the actual canvas and restores its captured initial frozen state", () => {
  assert.match(html, /nu-gp-dynamic #nu-dynamic-layers/);
  assert.match(html, /dynamicInitialFrozen/);
  assert.match(html, /NUDynamicLayers/);
  assert.match(html, /typeof api\.getState==="function"/);
  assert.match(html, /if\(dynamicInitialFrozen!==null\)setDynamicFrozen\(dynamic\)/);
  assert.match(html, /safe isolation is unavailable/);
});

test("Layer instructions require one-at-a-time testing and restore all clears controls", () => {
  assert.match(html, /هر لایه را جداگانه فعال کن/);
  assert.match(html, /چند لایه را هم‌زمان ایزوله نکن/);
  assert.match(html, /function restore\(\)\{checks\.forEach\(x=>x\.checked=false\);apply\(\)/);
});

test("Inline Gate Pack JavaScript parses", () => {
  const scripts = [...html.matchAll(/<script>([\s\S]*?)<\/script>/g)].map((match) => match[1]);
  assert.equal(scripts.length, 1);
  assert.doesNotThrow(() => new vm.Script(scripts[0]));
});
