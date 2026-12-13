"use strict";
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

const gamesSource = fs.readFileSync("nu-games.js", "utf8");
const html = fs.readFileSync("index.html", "utf8");
const shieldCss = fs.readFileSync("nu-arcane-shield.css", "utf8");
const worldCss = fs.readFileSync("nu-world.css", "utf8");

function makeElement() {
  const attributes = {};
  const classes = new Set();
  return {
    hidden: false,
    disabled: false,
    textContent: "",
    innerHTML: "",
    title: "",
    attributes,
    style: {
      width: "",
      values: {},
      setProperty(name, value) { this.values[name] = value; }
    },
    children: [],
    queries: {},
    classList: {
      toggle(name, force) {
        const enabled = force === undefined ? !classes.has(name) : !!force;
        if (enabled) classes.add(name); else classes.delete(name);
        return enabled;
      },
      contains(name) { return classes.has(name); }
    },
    setAttribute(name, value) { attributes[name] = String(value); },
    querySelector(selector) { return this.queries[selector] || null; }
  };
}

function makeHarness(overrides = {}) {
  const save = Object.assign({
    hp: 10, hpPills: 1, xp: 10, level: 1,
    mana: 10, manaCapsules: 1,
    arcaneShieldCharge: 0, arcaneShieldLevel: 1,
    activeWave: null, arcaneShieldUsedWaveIds: []
  }, overrides);
  const state = { save, game: "chaos" };
  const elements = {};
  const add = id => (elements[id] = makeElement());

  const xpWrap = add("xp-wrap"), manaWrap = add("mana-wrap");
  const xpFill = add("xp-fill"), manaFill = add("mana-fill"), hpFill = add("hp-fill");
  xpFill.parentElement = xpWrap;
  manaFill.parentElement = manaWrap;
  const hpBar = add("hp-bar"); hpBar.hidden = true;
  let hpBarVisibleDuringPillSync = false;
  const hpLabel = makeElement(), hpTrack = makeElement();
  hpBar.children = [hpLabel];
  hpBar.queries[".hp-track"] = hpTrack;
  const hpValue = add("hp-value");
  const pill = add("hp-pill-use");
  const pillCount = makeElement();
  pill.queries["#hp-pill-count"] = pillCount;
  const panel = add("arcane-shield-panel");
  const heading = makeElement(), shieldTrack = makeElement(), status = add("arcane-shield-status");
  const shieldValue = add("arcane-shield-value"), shieldButton = add("arcane-shield-charge");
  const footer = makeElement(), shieldFill = add("arcane-shield-fill");
  panel.queries[".nu-arcane-shield-heading"] = heading;
  panel.queries['[role="progressbar"]'] = shieldTrack;
  panel.queries[".nu-arcane-shield-footer"] = footer;
  const manaCapsules = add("mana-capsules");
  add("xp-value"); add("mana-value");
  const gameView = add("game-view");
  gameView.classList.contains = name => name === "active";
  const levelChip = add("level-chip");
  const $ = id => elements[id] || null;

  const startWallet = gamesSource.indexOf("function renderWallet(){");
  const endWallet = gamesSource.indexOf("\n\nfunction animateManaContainerDrain", startWallet);
  const startShield = gamesSource.indexOf("function renderArcaneShield(){");
  const endShield = gamesSource.indexOf("\nfunction chargeArcaneShieldInGame", startShield);
  assert.ok(startWallet >= 0 && endWallet > startWallet);
  assert.ok(startShield >= 0 && endShield > startShield);

  const context = {
    state, $, NUWallet: { HP_PILL_COST: 10 },
    syncHpPillDock() {
      hpBarVisibleDuringPillSync = !hpBar.hidden;
      pill.hidden = !(save.hp < 10 && (save.hpPills > 0 || save.xp >= 10));
    },
    renderGameAssetProfile() {}
  };
  vm.runInNewContext(
    gamesSource.slice(startWallet, endWallet) + "\n" + gamesSource.slice(startShield, endShield),
    context
  );
  return { context, save, elements, xpWrap, manaWrap, hpBar, hpBarVisibleDuringPillSync: () => hpBarVisibleDuringPillSync, hpLabel, hpTrack, hpValue,
    pill, panel, heading, shieldTrack, status, shieldValue, shieldButton, footer, manaCapsules };
}

test("zero XP and Mana meters and empty Mana capsules leave no layout nodes", () => {
  const h = makeHarness({ hp: 0, hpPills: 0, xp: 0, mana: 0, manaCapsules: 2 });
  h.context.renderWallet();
  assert.equal(h.xpWrap.hidden, true, "XP progress is zero at a level boundary");
  assert.equal(h.manaWrap.hidden, true);
  assert.equal(h.manaCapsules.hidden, true);
  assert.equal(h.manaCapsules.innerHTML, "");
  assert.equal(h.hpBar.hidden, true);
  assert.equal(h.hpLabel.hidden, true);
  assert.equal(h.hpTrack.hidden, true);
  assert.equal(h.hpValue.hidden, true);
});

test("positive XP, Mana, HP and Shield meters return with only positive Mana capsules", () => {
  const h = makeHarness({
    hp: 4, hpPills: 1, xp: 101, mana: 15, manaCapsules: 3,
    arcaneShieldCharge: 6, arcaneShieldLevel: 2,
    activeWave: { id: "wave-1", gameId: "chaos" }
  });
  h.context.renderWallet();
  assert.equal(h.xpWrap.hidden, false);
  assert.equal(h.manaWrap.hidden, false);
  assert.equal(h.manaCapsules.hidden, false);
  assert.match(h.manaCapsules.innerHTML, /10\/10/);
  assert.match(h.manaCapsules.innerHTML, /5\/10/);
  assert.doesNotMatch(h.manaCapsules.innerHTML, /Mana capsule \\d+ · 0\\/10/);
  assert.equal(h.hpBar.hidden, false);
  assert.equal(h.hpLabel.hidden, false);
  assert.equal(h.hpTrack.hidden, false);
  assert.equal(h.hpValue.hidden, false);
  assert.equal(h.panel.hidden, false);
  assert.equal(h.shieldTrack.hidden, false);
  assert.equal(h.shieldValue.hidden, false);
  assert.equal(h.shieldButton.hidden, true);
});

test("zero HP hides only the meter while an owned HP capsule remains actionable", () => {
  const h = makeHarness({ hp: 0, hpPills: 1, xp: 0, mana: 0, manaCapsules: 1 });
  h.context.renderWallet();
  assert.equal(h.hpBar.hidden, false);
  assert.equal(h.hpBarVisibleDuringPillSync(), true, "the HP container is measurable before the capsule travel animation starts");
  assert.equal(h.hpLabel.hidden, true);
  assert.equal(h.hpTrack.hidden, true);
  assert.equal(h.hpValue.hidden, true);
  assert.equal(h.pill.hidden, false);
  assert.equal(h.panel.hidden, true);
});

test("zero Shield shows only the actionable Level-2 charge control", () => {
  const h = makeHarness({
    hp: 0, hpPills: 0, xp: 0, mana: 10, manaCapsules: 1,
    arcaneShieldCharge: 0, arcaneShieldLevel: 2,
    activeWave: { id: "wave-2", gameId: "chaos" }
  });
  h.context.renderWallet();
  assert.equal(h.hpBar.hidden, false);
  assert.equal(h.hpBar.classList.contains("shield-charge-only"), true);
  assert.equal(h.panel.hidden, false);
  assert.equal(h.panel.classList.contains("charge-only"), true);
  assert.equal(h.heading.hidden, true);
  assert.equal(h.shieldTrack.hidden, true);
  assert.equal(h.status.hidden, true);
  assert.equal(h.shieldValue.hidden, true);
  assert.equal(h.shieldButton.hidden, false);
  assert.equal(h.shieldButton.disabled, false);
});

test("zero Shield hides its panel when the charge control is not actionable", () => {
  const h = makeHarness({
    hp: 0, hpPills: 0, xp: 0, mana: 0, manaCapsules: 1,
    arcaneShieldCharge: 0, arcaneShieldLevel: 2,
    activeWave: { id: "wave-3", gameId: "chaos" }
  });
  h.context.renderWallet();
  assert.equal(h.panel.hidden, true);
  assert.equal(h.shieldButton.hidden, true);
  assert.equal(h.hpBar.hidden, true);
});

test("positive-to-zero transitions hide immediately and zero-to-positive restores meters", () => {
  const h = makeHarness({
    hp: 3, hpPills: 0, xp: 5, mana: 4, manaCapsules: 1,
    arcaneShieldCharge: 2, arcaneShieldLevel: 2,
    activeWave: { id: "wave-4", gameId: "chaos" }
  });
  h.context.renderWallet();
  assert.equal(h.xpWrap.hidden, false);
  assert.equal(h.manaWrap.hidden, false);
  assert.equal(h.hpBar.hidden, false);
  h.save.hp = 0; h.save.xp = 100; h.save.mana = 0; h.save.arcaneShieldCharge = 0;
  h.save.arcaneShieldLevel = 1; h.save.activeWave = null;
  h.context.renderWallet();
  assert.equal(h.xpWrap.hidden, true);
  assert.equal(h.manaWrap.hidden, true);
  assert.equal(h.manaCapsules.hidden, true);
  assert.equal(h.hpBar.hidden, false, "an affordable HP capsule control remains available at the XP level boundary");
  assert.equal(h.hpLabel.hidden, true);
  assert.equal(h.pill.hidden, false);
  h.save.hp = 2; h.save.xp = 101; h.save.mana = 3;
  h.context.renderWallet();
  assert.equal(h.xpWrap.hidden, false);
  assert.equal(h.manaWrap.hidden, false);
  assert.equal(h.manaCapsules.hidden, false);
  assert.equal(h.hpBar.hidden, false);
  assert.equal(h.hpLabel.hidden, false);
});

test("hidden HUD nodes are removed from layout without changing the existing HUD order", () => {
  assert.match(shieldCss, /\.bar-wrap\[hidden\][\s\S]*?display:none!important/);
  assert.match(shieldCss, /\.hp-bar\[hidden\][\s\S]*?display:none!important/);
  assert.match(shieldCss, /hp-meter-empty/);
  assert.match(shieldCss, /shield-charge-only/);
  assert.ok(html.includes('<div class="bars"><span class="hud-chip" id="level-chip">LV 1</span>'));
  assert.ok(html.indexOf('id="level-chip"') < html.indexOf('bar-label">XP CAPSULE'));
  assert.ok(html.indexOf('bar-label">XP CAPSULE') < html.indexOf('bar-label">MANA CAPSULE'));
  assert.match(worldCss, /\.bar-wrap:focus-visible/);
});
