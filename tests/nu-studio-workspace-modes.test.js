"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");

const html = fs.readFileSync(path.join(__dirname, "../pixel-art-studio.html"), "utf8");
const mode = fs.readFileSync(path.join(__dirname, "../nu-studio-workspace-modes.js"), "utf8");

test("workspace mode layer loads after the existing editor and before shared navigation", () => {
  assert.ok(html.indexOf("nu-pixel-art-studio.js") < html.indexOf("nu-studio-workspace-modes.js"));
  assert.ok(html.indexOf("nu-studio-workspace-modes.js") < html.indexOf("nu-interaction-core.js"));
});

test("beginner, visual creator and professional modes are exposed; beginner is the default", () => {
  assert.match(mode, /data-workspace-mode="beginner" aria-pressed="true"/);
  assert.match(mode, /data-workspace-mode="creator" aria-pressed="false"/);\n  assert.match(mode, /data-workspace-mode="professional" aria-pressed="false"/);\n  assert.match(mode, /data-creator-detail/);\n  assert.match(mode, /min="1" max="5" step="1"/);\n  assert.match(mode, /applyCreatorDetail/);
  assert.match(mode, /setMode\("beginner"\)/);
  assert.match(mode, /body\[data-nu-studio-mode=beginner\]/);
});

test("beginner mode keeps core drawing tools while hiding advanced panels", () => {
  assert.match(mode, /data-tool\]:nth-child\(n\+5\)/);
  assert.match(mode, /#studio-tabs\{display:none/);
  assert.match(mode, /#studio-properties-panel\{display:none/);
  assert.match(mode, /#panel-palette/);
});

test("visual guide connects to existing pencil, palette, canvas and PNG export", () => {
  for (const action of ["pencil", "color", "export"]) assert.ok(mode.includes('data-guide-action="' + action + '"'));
  assert.match(mode, /\[data-tool="pencil"\]/);
  assert.match(mode, /data-tab="palette"/);
  assert.match(mode, /getElementById\("export-png"\)/);
  assert.match(mode, /canvas\.addEventListener\("pointerdown"/);
});

test("workspace mode is presentation-only and does not replace project state or runtime", () => {
  assert.doesNotMatch(mode, /localStorage|sessionStorage|nu-engine\.js|NUWallet|fetch\s*\(/);
  assert.match(mode, /presentation only/i);
});
