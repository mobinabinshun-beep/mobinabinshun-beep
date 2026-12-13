"use strict";
const test=require("node:test");
const assert=require("node:assert/strict");
const fs=require("node:fs");
const games=fs.readFileSync(require.resolve("../nu-games.js"),"utf8");
const html=fs.readFileSync(require.resolve("../index.html"),"utf8");
const css=fs.readFileSync(require.resolve("../nu-world.css"),"utf8");
const wallet=require("../nu-wallet.js");

test("HP capsule uses a direct native click listener for pointer, touch and keyboard activation",()=>{
  assert.ok(games.includes('function bindHpPillButton(){const button=$("hp-pill-use");if(!button)return;button.addEventListener("click",e=>{e.preventDefault();e.stopPropagation();if(button.hidden)return;if(state.save.hpPills<1){announceTransaction('));
  assert.ok(games.includes("useHpPill(e);});}"));
  assert.match(games,/renderWallet\(\);bindHpPillButton\(\);bindGameAssetProfiles\(\)/);
  assert.doesNotMatch(games,/document\.addEventListener\("pointerup",handleHpPillPointerUp/);
  assert.doesNotMatch(games,/document\.addEventListener\("click",handleHpPillKeyboardClick/);
});

test("successful HUD use captures the icon position before wallet rerender can hide it",()=>{
  assert.match(games,/const anchor=button&&button\.id==="hp-pill-use"\?button\.getBoundingClientRect\(\):null/);
  const useStart=games.indexOf('const isStoreUse=!!(button&&button.matches("[data-use-hp-pill]"))');
  const persisted=games.indexOf("if(!persistWalletState(result.state))return;",useStart);
  const healthRecorded=games.indexOf("window.NUHealth.recordMedicationUse",persisted);
  const storeRefresh=games.indexOf('if(isStoreUse)renderShop()',persisted);
  assert.ok(useStart>=0&&persisted>useStart&&healthRecorded>persisted&&storeRefresh>healthRecorded);
});

test("HP pill interaction pop uses viewport coordinates and cannot be clipped by game-stage overflow",()=>{
  assert.match(games,/function showHpPillInteraction\(anchor\)/);
  assert.match(games,/el\.style\.left=\(anchor\.left\+anchor\.width\/2\)\+"px"/);
  assert.match(games,/document\.body\.appendChild\(el\)/);
  assert.match(css,/#game-view\.active \.hp-bar\{pointer-events:auto!important/);
  assert.match(css,/#game-view\.active \.hp-bar #hp-pill-use\{[^}]*pointer-events:auto!important/);
  assert.match(css,/\.hp-pill-hit-progress\{position:fixed!important/);
});

test("HUD markup is a native button and uses the current generation 1.29 assets",()=>{
  assert.match(html,/<button class="hp-pill-use" id="hp-pill-use" type="button"/);
  assert.match(html,/nu-games\.js\?v=[^"]+/);
  assert.match(html,/nu-world\.css\?v=[^"]+/);
});

test("HP capsule wallet rules consume exactly one capsule and cap healing at 10 HP",()=>{
  const result=wallet.useHpPill({hp:4,hpPills:2},{id:"hud-interaction-test"});
  assert.equal(result.ok,true);assert.equal(result.restored,6);
  assert.equal(result.state.hp,10);assert.equal(result.state.hpPills,1);
  const full=wallet.useHpPill({hp:10,hpPills:1},{id:"hud-full-test"});
  assert.equal(full.ok,false);assert.equal(full.reason,"HP_FULL");assert.equal(full.state.hpPills,1);
});


test("HP HUD shows a zero-count capsule only when purchase is affordable and keeps the click meaningful",()=>{
  assert.ok(games.includes('const shouldShow=next<10&&(state.save.hpPills>0||state.save.xp>=NUWallet.HP_PILL_COST);'));
  assert.ok(games.includes('pill.classList.toggle("is-purchasable",state.save.hp<10&&empty&&affordable)'));
  assert.ok(games.includes("0 HP CAPSULES · BUY FOR 10 XP IN STORE"));
  assert.ok(games.includes("0 HP CAPSULES · EARN 10 XP TO UNLOCK"));
  assert.doesNotMatch(games,/value:0,unit:""\}\)/);
  assert.match(games,/gameAssetRows\(state\.save,state\.game\)\.filter\(row=>Number\(row\.value\)>0\)/);
  assert.ok(css.includes(".hp-pill-use.is-purchasable{"));
  assert.ok(css.includes("#game-view.active .hp-bar #hp-pill-use.unavailable{"));
});


test("successful HP capsule use emits a radial interaction burst anchored to the HUD icon",()=>{
  assert.match(games,/function showHpPillInteraction\(anchor\)\{[\s\S]*?hp-pill-interaction-burst/);
  assert.match(games,/hp-pill-burst-ring/);
  assert.match(games,/for\(let i=0;i<8;i\+\+\)/);
  assert.match(games,/hp-pill-burst-particle/);
  assert.doesNotMatch(games,/hp-pill-burst-label/);
  assert.match(games,/showHpPillInteraction\(anchor\)/);
  assert.match(css,/@keyframes nu-hp-burst-ring/);
  assert.match(css,/@keyframes nu-hp-burst-particle/);
  assert.match(css,/@media\(prefers-reduced-motion:reduce\)\{\.hp-pill-interaction-burst/);
  assert.match(css,/\.hp-pill-interaction-burst\{position:fixed/);
});

test("HP capsule travel enters from the inside-right corner and returns along the same reversible path",()=>{
  assert.ok(games.includes("function animateHpPillTravel(direction)"));
  assert.ok(games.includes("function syncHpPillDock()"));
  assert.ok(games.includes("const corner={x:barRect.width-4"));
  assert.ok(games.includes("const dock=mobileDock?"));
  assert.ok(games.includes("hpPillTravelAnimation.reverse()"));
  assert.ok(games.includes("ghost.animate("));
  assert.ok(css.includes(".hp-pill-travel-layer{position:absolute;inset:0"));
  assert.ok(css.includes("@media(prefers-reduced-motion:reduce){.hp-pill-travel-ghost"));
});

test("HP capsule is absent at full HP and remains hidden until its arrival animation finishes",()=>{
  assert.match(html,/<button class="hp-pill-use" id="hp-pill-use" type="button"[^>]*hidden/);
  assert.ok(games.includes("lastPillDockVisible=false;"));
  assert.ok(games.includes("const finishedDirection=hpPillTravelDirection;"));
  assert.ok(games.includes('button.hidden=finishedDirection==="out"'));
  assert.ok(games.includes("if(lastPillDockVisible!==shouldShow)"));
  assert.ok(css.includes("#game-view.active .hp-bar #hp-pill-use[hidden]{display:none!important}"));
});

test("Generation 1.26 widens the HP frame and keeps the pill dock inside its right edge",()=>{
  assert.ok(css.includes("#game-view.active .hp-bar{\n width:min(340px,calc(100vw - 20px));"));
  assert.ok(css.includes("#game-view.active .hp-bar #hp-pill-use{\n position:absolute;"));
  assert.ok(css.includes("right:8px;"));
  assert.ok(css.includes("padding:9px 60px 9px 14px"));
  assert.ok(games.includes("const corner={x:barRect.width-4"));
  assert.ok(games.includes("const dock=mobileDock?"));
  assert.match(html,/nu-games\.js\?v=[^"]+/);
});

test("HP pill stays hidden during repeated damage and reverses the same in-flight animation when HP recovers",()=>{
  assert.ok(games.includes("hpPillTravelDirection=null"));
  assert.ok(games.includes("hpPillTravelAnimation.reverse()"));
  assert.ok(games.includes('hpPillTravelAnimation.playState==="running"?true:!shouldShow'));
  assert.ok(games.includes('button.hidden=finishedDirection==="out"'));
  assert.ok(games.includes("if(direction!==hpPillTravelDirection){hpPillTravelDirection=direction;hpPillTravelAnimation.reverse();}"));
});

test("Generation 1.26 reserves a responsive HP frame and an internal 42px capsule dock",()=>{
  assert.ok(css.includes("width:42px;"));
  assert.ok(css.includes("min-width:72px"));
  assert.ok(css.includes("width:calc(100vw - 16px)"));
  assert.match(html,/nu-games\.js\?v=[^"]+/);
});


test("Generation 1.27 Store has one HP capsule row with isolated icon-use and Buy actions",()=>{
  assert.match(games,/shop-hp-pill-item/);
  assert.match(games,/<button class="shop-hp-pill-use" type="button" data-use-hp-pill/);
  assert.match(games,/<span class="shop-hp-pill-count" aria-live="polite">×'\+state\.save\.hpPills/);
  assert.match(games,/<button class="btn primary shop-hp-pill-buy" data-buy-hp-pill/);
  assert.doesNotMatch(games,/Use owned capsule<\/strong>|shop-use-item/);
  assert.match(games,/b\.addEventListener\("click",e=>\{\s*e\.preventDefault\(\);e\.stopPropagation\(\);\s*if\(b\.disabled\)return;\s*useHpPill\(e\);/);
  assert.match(css,/\.shop-hp-pill-use \.hp-pill-icon\.is-owned\{[^}]*filter:drop-shadow/);
  assert.match(css,/\.shop-hp-pill-buy\{min-width:112px/);
});


test("Generation 1.28 makes the HP HUD frame visibly more compact on phone screens",()=>{
  assert.match(css,/@media\(max-width:520px\)\{\s*#game-view\.active \.hp-bar\{\s*width:min\(286px,calc\(100vw - 28px\)\);\s*min-width:0;\s*min-height:44px;/);
  assert.match(css,/#game-view\.active \.hp-bar #hp-pill-use\{right:5px;width:34px;height:34px/);
  assert.match(css,/#game-view\.active \.hp-bar #hp-pill-use img\{width:24px;height:24px/);
  assert.match(html,/nu-games\.js\?v=[^"]+/);
});


test("phone HP capsule stays beside the HP rail and animation targets the visible right-side dock",()=>{
  const dockStart=css.lastIndexOf("Owner-scoped HP rail correction");
  assert.ok(dockStart>=0);
  const dockCss=css.slice(dockStart);
  assert.match(dockCss,/#game-view\.active \.hp-bar #hp-pill-use\{[\s\S]*?right:5px;[\s\S]*?top:50%;[\s\S]*?bottom:auto/);
  assert.ok(games.includes('const mobileDock=window.matchMedia&&window.matchMedia("(max-width:520px)").matches;'));
  assert.ok(games.includes("x:barRect.width-23,y:barRect.height/2"));
  assert.ok(!games.includes("y:barRect.height-21"));
  assert.match(html,/nu-games\.js\?v=[^"]+/);
});


test("Generation 1.30 refreshes the Store count immediately after Store-side capsule use",()=>{
  assert.match(games,/const isStoreUse=!!\(button&&button\.matches\("\[data-use-hp-pill\]"\)\)/);
  const useStart=games.indexOf('const isStoreUse=!!(button&&button.matches("[data-use-hp-pill]"))');
  const persisted=games.indexOf("if(!persistWalletState(result.state))return;",useStart);
  const healthRecorded=games.indexOf("window.NUHealth.recordMedicationUse",persisted);
  const storeRefresh=games.indexOf('if(isStoreUse)renderShop()',persisted);
  assert.ok(useStart>=0&&persisted>useStart&&healthRecorded>persisted&&storeRefresh>healthRecorded);
  assert.match(games,/function renderShop\(feedback=""\)/);
  const result=wallet.useHpPill({hp:3,hpPills:3},{id:"store-refresh-test"});
  assert.equal(result.ok,true);
  assert.equal(result.state.hpPills,2);
  assert.equal(result.state.hp,10);
});

test("Generation 1.30 HUD-side capsule use keeps the shared wallet count in sync",()=>{
  assert.match(games,/const count=pill\.querySelector\("#hp-pill-count"\);\s*if\(count\)count\.textContent="×"\+state\.save\.hpPills/);
  assert.match(games,/if\(anchor\)showHpPillInteraction\(anchor\)/);
});

test("HP capsule success uses two concise floating deltas and a non-duplicating accessible status",()=>{
  assert.match(games,/showFloatingChange\("\+"\+result\.restored\+" HP","hp"\)/);
  assert.match(games,/showFloatingChange\("−1 Capsule","loss"\)/);
  assert.ok(games.includes('announceTransaction("HP CAPSULE USED","success")'));
  assert.doesNotMatch(games,/HP CAPSULE USED · \+/);
  assert.doesNotMatch(games,/label\.textContent="\+"\+amount\+" HP"/);
  assert.doesNotMatch(games,/el\.className="hp-gain"/);
  assert.ok(games.includes('if(isStoreUse)renderShop()'));
});

test("successful resource actions announce the action without repeating values already shown by resource feedback",()=>{
  for(const message of [
    'announceTransaction("BUBBLE HUNT · XP COLLECTED","success")',
    'announceTransaction("MANA COLLECTED","success")',
    'announceTransaction("N-BI FIRED","success")',
    'announceTransaction("PURCHASE COMPLETE","success")',
    'announceTransaction("ARCANE SHIELD CHARGED","success")',
    'announceTransaction("CAPACITY UPGRADED","success")'
  ]) assert.ok(games.includes(message),message);
  assert.doesNotMatch(games,/announceTransaction\("[^"]*(?:\+1 XP|−1 CAPSULE|−10 MANA|\+10 MANA GRANT|−10 XP)[^"]*","success"\)/);
  assert.ok(games.includes('announceTransaction("PURCHASE FAILED · NOT ENOUGH XP","warning")'));
  assert.ok(games.includes('announceTransaction("MANA STORAGE FULL · UPGRADE OR SPEND A CAPSULE","warning")'));
});

test("store success feedback uses one live status channel instead of duplicate shop text and toast",()=>{
  assert.ok(games.includes("if(isStoreUse)renderShop();"));
  assert.doesNotMatch(games,/renderShop\("(?:Purchase complete|Arcane Shield charged|Capacity upgraded)[^"]*"\)/);
  assert.ok(games.includes('announceTransaction("PURCHASE COMPLETE","success")'));
  assert.ok(games.includes('announceTransaction("ARCANE SHIELD CHARGED","success")'));
  assert.ok(games.includes('showFloatingChange("−10 Mana","loss");showFloatingChange("+10 Defense","gain")'));
  assert.ok(games.includes('announceTransaction("CAPACITY UPGRADED","success")'));
});
