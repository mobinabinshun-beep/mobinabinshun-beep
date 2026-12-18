"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { test } = require("node:test");

const root = path.resolve(__dirname, "..");
const html = fs.readFileSync(path.join(root, "pack-hub/gate-pack-surgery.html"), "utf8");
const doc = fs.readFileSync(path.join(root, "pack-hub/GATE-PACK-SURGERY-LOCAL-ONLY.fa.md"), "utf8");

test("local Emergency surgery console is retired and has no executable or interactive surface", () => {
  assert.match(html, /RETIRED/);
  assert.match(html, /INACTIVE/);
  assert.match(html, /DO NOT USE/);
  assert.doesNotMatch(html, /<script\b/i);
  assert.doesNotMatch(html, /<iframe\b/i);
  assert.doesNotMatch(html, /<(?:button|input|select|textarea)\b/i);
  assert.doesNotMatch(html, /Emergency-Live-Pack|localhost:8000/i);
});

test("retirement record distinguishes layer surgery from the real Gate Pack transition contract", () => {
  assert.match(doc, /RETIRED \/ INACTIVE/);
  assert.match(doc, /Gate Pack.*ورود، خروج و جابه/);
  assert.match(doc, /دو پک موقت QA/);
  assert.match(doc, /Hex Gateway/);
  assert.match(doc, /Gate Pack صحیح هنوز.*پیاده/);
});
