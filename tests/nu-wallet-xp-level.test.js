"use strict";
const assert = require("node:assert/strict");
const test = require("node:test");
const wallet = require("../nu-wallet.js");

test("100 XP converts into one level and leaves a visible zero-progress state", () => {
  const started = wallet.beginWave(
    wallet.normalizeSave({ xp: 99, level: 1 }),
    "bubble-hunt",
    { id: "human-qa-xp-threshold" }
  );
  assert.equal(started.ok, true);

  const awarded = wallet.recordWaveDelta(
    started.state,
    "xp",
    1,
    "BUBBLE_HUNT_REWARD",
    { successfulInteraction: true, rate: 1 }
  );

  assert.equal(awarded.ok, true);
  assert.equal(awarded.levelUps, 1);
  assert.equal(awarded.convertedXP, 100);
  assert.equal(awarded.state.xp, 0);
  assert.equal(awarded.state.level, 2);
  assert.equal(awarded.state.activeWave.successfulInteractions, 1);

  const next = wallet.recordWaveDelta(
    awarded.state,
    "xp",
    1,
    "BUBBLE_HUNT_REWARD",
    { successfulInteraction: true, rate: 1 }
  );
  assert.equal(next.ok, true);
  assert.equal(next.state.level, 2);
  assert.equal(next.state.xp, 1);
});
