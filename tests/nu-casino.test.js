"use strict";
const test=require("node:test"),assert=require("node:assert/strict"),wallet=require("../nu-wallet.js");
test("Generation 1.31 starts a separate casino wallet without changing XP or Mana",()=>{const s=wallet.normalizeSave({xp:27,mana:4});assert.equal(s.casinoCredits,100);assert.equal(s.xp,27);assert.equal(s.mana,4);});
test("casino settlement deducts the wager and adds the payout exactly once",()=>{const r=wallet.settleCasinoRound({casinoCredits:100,xp:20,mana:3},10,20,{id:"casino-win"});assert.equal(r.ok,true);assert.equal(r.state.casinoCredits,110);assert.equal(r.net,10);assert.equal(r.state.xp,20);assert.equal(r.state.mana,3);assert.equal(r.state.transactions.at(-1).deltas.casinoCredits,10);});
test("casino losses deduct only the wager and preserve other wallet balances",()=>{const r=wallet.settleCasinoRound({casinoCredits:100,xp:20,mana:3},5,0,{id:"casino-loss"});assert.equal(r.ok,true);assert.equal(r.state.casinoCredits,95);assert.equal(r.state.xp,20);assert.equal(r.state.mana,3);});
test("casino rejects wagers larger than available virtual credits",()=>{const r=wallet.settleCasinoRound({casinoCredits:4},5,100,{id:"casino-block"});assert.equal(r.ok,false);assert.equal(r.reason,"INSUFFICIENT_CREDITS");assert.equal(r.state.casinoCredits,4);});
test("casino rejects invalid zero wagers",()=>{const r=wallet.settleCasinoRound({casinoCredits:100},0,100);assert.equal(r.ok,false);assert.equal(r.reason,"INVALID_WAGER");});
test("casino module contains all three playable games and virtual-only guardrails",()=>{const fs=require("node:fs"),html=fs.readFileSync(require.resolve("../casino.html"),"utf8"),js=fs.readFileSync(require.resolve("../nu-casino.js"),"utf8");for(const id of ["coin-play","dice-play","slot-play"])assert.ok(html.includes(id));assert.match(js,/Math\.random\(\)/);assert.match(html,/No deposits, payments, cash prizes or cash-out/);});

test("casino rejects fractional wagers instead of rounding them up",()=>{const r=wallet.settleCasinoRound({casinoCredits:100},1.5,10);assert.equal(r.ok,false);assert.equal(r.reason,"INVALID_WAGER");assert.equal(r.state.casinoCredits,100);});

test("casino reports XP level conversion separately from the wager result",()=>{
 const fs=require("node:fs"),js=fs.readFileSync(require.resolve("../nu-casino.js"),"utf8");
 assert.match(js,/if\(result\.convertedXP>0\)message\+=.*Level up!/);
});
