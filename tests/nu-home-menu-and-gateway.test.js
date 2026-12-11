"use strict";
const test=require("node:test");
const assert=require("node:assert/strict");
const fs=require("node:fs");
const home=fs.readFileSync(require.resolve("../index.html"),"utf8");
const gateway=fs.readFileSync(require.resolve("../nu-hex-gateway.js"),"utf8");
const playerUi=fs.readFileSync(require.resolve("../nu-player-ui.js"),"utf8");
const gate=fs.readFileSync(require.resolve("../pack-hub/pack-gate.js"),"utf8");
const gateCss=fs.readFileSync(require.resolve("../pack-hub/pack-gate.css"),"utf8");

test("Launcher, Casino and Library are menu destinations, not hero calls-to-action",()=>{
 assert.match(home,/aria-label="World"[\s\S]*href="#library-section"[\s\S]*href="\.\/launcher\.html"[\s\S]*href="\.\/casino\.html"/);
 assert.doesNotMatch(home,/class="actions"[\s\S]{0,800}OPEN LAUNCHER/);
});

test("menu choices combine recognizable visual cues and short labels",()=>{
 for(const cue of ["🛍️ STORE","👤 PROFILE","🎨 PAINTING","🏙️ SIM PIXEL · TEST SLICE","🗺️ GAME LIBRARY","⚙️ LAUNCHER","🎲 N.U CASINO"])assert.ok(home.includes(cue),"missing menu cue "+cue);
});

test("Launcher Gateway returns to the real Menu and Profile views within the same pack",()=>{
 assert.match(gateway,/openMenu=1/);
 assert.match(gateway,/openProfile=1/);
 assert.match(playerUi,/params\.get\("openMenu"\)==="1"/);
 assert.match(playerUi,/params\.get\("openProfile"\)==="1"/);
});

test("Gate Pack identity is separate from the text-free portal and anchored right",()=>{
 assert.match(gate,/nu-pack-identity/);
 assert.match(gate,/currentPassport\.packCommit/);
 assert.match(gate,/currentPack\.packCommit\\s*===\\s*currentPassport\.packCommit/);
 assert.match(gateCss,/#nu-pack-gate-mount\{position:fixed;right:/);
});
