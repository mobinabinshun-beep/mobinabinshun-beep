"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");

const html = fs.readFileSync("index.html", "utf8");
const css = fs.readFileSync("nu-world.css", "utf8");
const games = fs.readFileSync("nu-games.js", "utf8");

test("game interaction toast is polite, non-blocking and reduced-motion safe", () => {
  assert.match(html, /id="transaction-toast" class="transaction-toast" role="status" aria-live="polite" aria-atomic="true"/);
  assert.match(css, /\.transaction-toast\{[^}]*pointer-events:none/);
  assert.match(css, /\.transaction-toast\{transition:none;transform:translate\(-50%,0\)\}/);
});

test("HP capsule icon announces concise success and detailed unavailable actions", () => {
  assert.match(html, /id="hp-pill-use"[^>]*aria-label="Use HP pill"/);
  assert.match(games, /announceTransaction\("HP CAPSULE USED","success"\)/);
  assert.match(games, /announceTransaction\(message,"warning"\)/);
  assert.match(games, /showFloatingChange\("\+"\+result\.restored\+" HP","hp"\)/);
  assert.match(games, /showFloatingChange\("−1 Capsule","loss"\)/);
});

test("store and shield interactions reuse one concise transaction toast", () => {
  assert.match(games, /announceTransaction\("PURCHASE COMPLETE","success"\)/);
  assert.match(games, /announceTransaction\("ARCANE SHIELD CHARGED","success"\)/);
  assert.match(games, /announceTransaction\("CAPACITY UPGRADED","success"\)/);
  assert.match(games, /function announceTransaction\(message,tone="success"\)/);
  assert.doesNotMatch(games, /announceTransaction\("[^"]*(?:−10 XP|−10 MANA|\+10 MANA GRANT|−1 CAPSULE)[^"]*","success"\)/);
});

test("game target interactions announce successful actions without duplicating resource deltas", () => {
  assert.match(games, /announceTransaction\("BUBBLE HUNT · XP COLLECTED","success"\)/);
  assert.match(games, /announceTransaction\("MANA COLLECTED","success"\)/);
  assert.match(games, /announceTransaction\("N-BI FIRED","success"\)/);
  assert.match(games, /announceTransaction\("MANA STORAGE FULL · UPGRADE OR SPEND A CAPSULE","warning"\)/);
  assert.match(games, /announceTransaction\("N-BI UNAVAILABLE · NEED 10 MANA","warning"\)/);
});

test("Arcane Shield failure paths retain explicit non-blocking feedback", () => {
  assert.match(games, /announceTransaction\(notice,"warning"\)/);
  assert.match(games, /announceTransaction\("ARCANE SHIELD CHARGE FAILED","warning"\)/);
});
