"use strict";
const test=require("node:test");
const assert=require("node:assert/strict");
const fs=require("node:fs");
const games=fs.readFileSync(require.resolve("../nu-games.js"),"utf8");

test("a full Mana capsule stays full instead of wrapping to zero",()=>{
 assert.match(games,/mana=Math\.min\(10,state\.save\.mana\)/);
 assert.doesNotMatch(games,/mana=state\.save\.mana%10/);
});

test("zero-value Mana bars and empty capsules are hidden until positive",()=>{
 assert.match(games,/manaWrap\.hidden=mana<=0/);
 assert.match(games,/filter\(slot=>slot\.amount>0\)/);
 assert.match(games,/manaCapsules\.hidden=visibleManaCapsules\.length===0/);
 assert.match(games,/manaCapsules\.innerHTML=visibleManaCapsules\.map/);
});

test("the drain animation follows a successful, persisted N-BI shot",()=>{
 const start=games.indexOf("const shot=NUWallet.fireNbiShot");
 const persisted=games.indexOf("if(!persistWalletState(shot.state))",start);
 const drain=games.indexOf("animateManaContainerDrain()",persisted);
 assert.ok(start>=0&&persisted>start&&drain>persisted);
});

test("the drain animation follows a successful, persisted shield charge",()=>{
 const start=games.indexOf("const result=NUWallet.chargeArcaneShield");
 const persisted=games.indexOf("if(!persistWalletState(result.state))",start);
 const drain=games.indexOf("animateManaContainerDrain()",persisted);
 assert.ok(start>=0&&persisted>start&&drain>persisted);
});
