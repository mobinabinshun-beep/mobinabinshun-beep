"use strict";
const test=require("node:test");
const assert=require("node:assert/strict");
const wallet=require("../nu-wallet.js");

test("HP pill purchase deducts exactly 10 XP and adds exactly one capsule",()=>{
  const before={xp:25,hp:4,hpPills:0};
  const result=wallet.buyHpPill(before,{id:"purchase-1",at:"2026-11-12T00:00:00.000Z"});
  assert.equal(result.ok,true);
  assert.equal(result.state.xp,15);
  assert.equal(result.state.hpPills,1);
  assert.deepEqual(result.transactions.map(entry=>entry.deltas),[{xp:-10},{hpPills:1}]);
  assert.equal(before.xp,25);
  assert.equal(before.hpPills,0);
});
test("purchase fails without enough XP and does not mutate balances",()=>{
  const before={xp:9,hpPills:2};
  const result=wallet.buyHpPill(before,{id:"purchase-fail"});
  assert.equal(result.ok,false);
  assert.equal(result.reason,"INSUFFICIENT_XP");
  assert.equal(result.state.xp,9);
  assert.equal(result.state.hpPills,2);
  assert.equal(result.state.transactions.length,0);
});
test("one capsule heals by at most 10 HP and is consumed once",()=>{
  const result=wallet.useHpPill({hp:3,hpPills:2},{id:"use-1"});
  assert.equal(result.ok,true);
  assert.equal(result.restored,7);
  assert.equal(result.state.hp,10);
  assert.equal(result.state.hpPills,1);
  assert.deepEqual(result.transactions.map(entry=>entry.deltas),[{hp:7},{hpPills:-1}]);
});
test("consumption fails when inventory is empty",()=>{
  const result=wallet.useHpPill({hp:3,hpPills:0},{id:"use-empty"});
  assert.equal(result.ok,false);
  assert.equal(result.reason,"NO_HP_CAPSULE");
  assert.equal(result.state.hp,3);
});
test("consumption fails at full HP without spending a capsule",()=>{
  const result=wallet.useHpPill({hp:10,hpPills:1},{id:"use-full"});
  assert.equal(result.ok,false);
  assert.equal(result.reason,"HP_FULL");
  assert.equal(result.state.hpPills,1);
});
test("normalization clamps HP, Mana and upgrade to their supported ranges",()=>{
  const s=wallet.normalizeSave({hp:18,hpPills:-2,mana:99,manaCapsules:2,upgrade:20,xp:4});
  assert.equal(s.hp,10);
  assert.equal(s.hpPills,0);
  assert.equal(s.mana,20);
  assert.equal(s.upgrade,9);
  assert.equal(s.xp,4);
});
test("wallet save normalization preserves the existing local Player ID",()=>{
  const existingId="NU-ABCDEF012345";
  const normalized=wallet.normalizeSave({playerId:existingId,displayName:"Explorer"});
  assert.equal(normalized.playerId,existingId);
  assert.equal(normalized.displayName,"Explorer");
});
test("wallet lists only implemented assets and excludes undefined Lore",()=>{
  const rows=wallet.assetRows({xp:14,level:2,mana:3,hp:6,hpPills:1,manaCapsules:2,xCredits:0,nCredits:0,upgrade:0});
  assert.ok(rows.some(row=>row.key==="hpPills"&&row.value===1));
  assert.ok(!rows.some(row=>["xCredits","nCredits","upgrade","lore"].includes(row.key)));
});
test("zero-balance assets stay hidden and appear after the first earned unit",()=>{
  const empty=wallet.assetRows({xp:0,mana:0,hp:0,hpPills:0,manaCapsules:0,casinoCredits:0,xCredits:0,nCredits:0,assets:{nuTestShard:0}});
  assert.deepEqual(empty,[]);
  assert.equal(wallet.registerAsset({key:"nuTestShard",label:"N.U Test Shard",group:"game"}),true);
  const before=wallet.assetRows({xp:0,mana:0,hp:0,hpPills:0,manaCapsules:0,casinoCredits:0,xCredits:0,nCredits:0,assets:{nuTestShard:0}});
  assert.deepEqual(before,[]);
  const after=wallet.assetRows({xp:0,mana:0,hp:0,hpPills:0,manaCapsules:0,casinoCredits:0,xCredits:0,nCredits:0,assets:{nuTestShard:1}});
  assert.deepEqual(after.map(row=>[row.key,row.value]),[["nuTestShard",1]]);
});
test("transaction history remains bounded",()=>{
  const s=wallet.normalizeSave({transactions:Array.from({length:50},(_,i)=>({id:String(i)}))});
  assert.equal(wallet.MAX_TRANSACTIONS,24);
  assert.equal(s.transactions.length,24);
  assert.equal(s.transactions[0].id,"26");
});
test("new transaction writes also keep the stored ledger capped at 24",()=>{
  let save={xp:0,level:1};
  for(let i=0;i<35;i++)save=wallet.grantXP(save,1,{id:"cap-"+i}).state;
  assert.equal(save.transactions.length,24);
  assert.equal(save.transactions[0].id,"cap-11");
});
test("studio XP reward consumes each 100 XP threshold and records the conversion",()=>{
  const result=wallet.grantXP({xp:98,level:1},5,{id:"studio-art-1",title:"Studio export"});
  assert.equal(result.ok,true);
  assert.equal(result.state.xp,3);
  assert.equal(result.state.level,2);
  assert.equal(result.levelUps,1);
  assert.equal(result.convertedXP,100);
  assert.equal(result.transaction.earnedXP,5);
  assert.equal(result.transaction.convertedXP,100);
  assert.deepEqual(result.transaction.deltas,{xp:-95,level:1});
});
test("exactly 100 XP advances one level and resets XP to zero",()=>{
  const result=wallet.grantXP({xp:0,level:1},100,{id:"xp-exact-100"});
  assert.equal(result.state.level,2);
  assert.equal(result.state.xp,0);
  assert.equal(result.levelUps,1);
});
test("99 plus 2 XP preserves only the one-point overflow",()=>{
  const result=wallet.grantXP({xp:99,level:1},2,{id:"xp-overflow-1"});
  assert.equal(result.state.level,2);
  assert.equal(result.state.xp,1);
});
test("large XP rewards process every crossed level threshold",()=>{
  const result=wallet.grantXP({xp:99,level:1},201,{id:"xp-multi-level"});
  assert.equal(result.state.level,4);
  assert.equal(result.state.xp,0);
  assert.equal(result.levelUps,3);
  assert.equal(result.convertedXP,300);
});
test("legacy cumulative XP is normalized to progress without lowering level",()=>{
  const migrated=wallet.normalizeSave({xp:203,level:3});
  assert.equal(migrated.xp,3);
  assert.equal(migrated.level,3);
  const persisted=wallet.normalizeSave(migrated);
  assert.equal(persisted.xp,3);
  assert.equal(persisted.level,3);
});
test("gameplay XP rewards consume thresholds and write an auditable conversion",()=>{
  const started=wallet.beginWave({xp:98,level:1},"bubble");
  const reward=wallet.recordWaveDelta(started.state,"xp",5,"GAME_REWARD",{successfulInteraction:true});
  assert.equal(reward.state.xp,3);
  assert.equal(reward.state.level,2);
  assert.equal(reward.levelUps,1);
  const settled=wallet.settleWave(reward.state,"completed");
  assert.equal(settled.ok,true);
  const xpEntries=settled.transactions.filter(entry=>entry.asset==="xp");
  assert.ok(xpEntries.some(entry=>entry.direction==="INCOMING"&&entry.signedAmount===5));
  assert.ok(xpEntries.some(entry=>entry.direction==="OUTGOING"&&entry.signedAmount===-100&&entry.category==="LEVEL_UP_CONVERSION"));
});
test("negative XP adjustments never produce a negative balance or lower level",()=>{
  const started=wallet.beginWave({xp:3,level:2},"bubble");
  const result=wallet.recordWaveDelta(started.state,"xp",-10,"XP_PENALTY");
  assert.equal(result.state.xp,0);
  assert.equal(result.state.level,2);
});
test("casino XP payout applies level conversion and records all three ledger legs",()=>{
  const result=wallet.settleWalletBet({xp:95,level:1},"xp",10,25,{roundId:"xp-casino-level-up"});
  assert.equal(result.ok,true);
  assert.equal(result.state.xp,10);
  assert.equal(result.state.level,2);
  assert.equal(result.levelUps,1);
  assert.equal(result.convertedXP,100);
  assert.equal(result.net,15);
  assert.equal(result.walletDelta,-85);
  assert.equal(result.transactions.length,3);
  assert.deepEqual(result.transactions.map(entry=>entry.deltas),[{xp:-10},{xp:25},{xp:-100,level:1}]);
});
test("the same studio export reward cannot be claimed twice",()=>{
  const first=wallet.grantXP({xp:10},7,{id:"studio-fingerprint"});
  const second=wallet.grantXP(first.state,7,{id:"studio-fingerprint"});
  assert.equal(first.ok,true);
  assert.equal(second.ok,false);
  assert.equal(second.reason,"DUPLICATE_REWARD");
  assert.equal(second.state.xp,17);
});
test("game asset projections show only relevant owned assets",()=>{
  const save={xp:20,mana:4,hp:6,hpPills:2,manaCapsules:1};
  assert.deepEqual(wallet.gameAssetRows(save,"bubble").map(x=>x.key),["xp","hp","hpPills"]);
  assert.deepEqual(wallet.gameAssetRows(save,"mana").map(x=>x.key),["mana","hp","manaCapsules"]);
  assert.deepEqual(wallet.gameAssetRows(save,"chaos").map(x=>x.key),["xp","mana","hp","hpPills","manaCapsules"]);
});

test("asset history reconstructs the recorded balance path from signed deltas",()=>{
  const save={xp:18,transactions:[
    {id:"a",at:"2026-11-13T10:00:00.000Z",title:"Reward",deltas:{xp:10}},
    {id:"b",at:"2026-11-13T11:00:00.000Z",title:"Purchase",deltas:{xp:-2}}
  ]};
  const points=wallet.assetHistory(save,"xp");
  assert.deepEqual(points.map(p=>p.balance),[10,20,18]);
  assert.deepEqual(points.map(p=>p.delta),[0,10,-2]);
});
test("asset history excludes unimplemented assets and never fabricates rates",()=>{
  assert.deepEqual(wallet.assetHistory({xp:10,transactions:[]},"xCredits"),[]);
  assert.equal(wallet.assetHistory({xp:10,transactions:[]},"xp").at(-1).balance,10);
});
test("casino credits are included as an owned Generation 1 wallet asset",()=>{
  const rows=wallet.assetRows({casinoCredits:77});
  assert.ok(rows.some(row=>row.key==="casinoCredits"&&row.value===77));
});

test("store-purchased assets remain owned in the wallet but are excluded from Exchange",()=>{
  const purchase=wallet.buyHpPill({xp:25,hpPills:0},{id:"shop-capsule"});
  assert.equal(purchase.ok,true);
  assert.ok(wallet.assetRows(purchase.state).some(row=>row.key==="hpPills"&&row.value===1));
  assert.ok(!wallet.exchangeAssetRows(purchase.state).some(row=>row.key==="hpPills"));
  assert.equal(wallet.isExchangeableAsset(purchase.state,"hpPills"),false);
  assert.equal(wallet.isExchangeableAsset(purchase.state,"xp"),true);
});
test("legacy purchase ledger entries also exclude their acquired asset from Exchange",()=>{
  const save={xp:20,hpPills:2,transactions:[{kind:"purchase",title:"Old shop item",deltas:{xp:-5,hpPills:2}}]};
  assert.ok(wallet.assetRows(save).some(row=>row.key==="hpPills"));
  assert.ok(!wallet.exchangeAssetRows(save).some(row=>row.key==="hpPills"));
});

test("store-purchased asset exclusion survives the rolling 24-transaction ledger",()=>{
  let save=wallet.buyHpPill({xp:25,hpPills:0},{id:"durable-shop-purchase"}).state;
  for(let i=0;i<30;i++)save=wallet.grantXP(save,1,{id:"later-reward-"+i}).state;
  assert.equal(save.transactions.length,wallet.MAX_TRANSACTIONS);
  assert.ok(!save.transactions.some(tx=>tx.id==="durable-shop-purchase"));
  assert.ok(save.nonExchangeableAssets.includes("hpPills"));
  assert.ok(!wallet.exchangeAssetRows(save).some(row=>row.key==="hpPills"));
});

test("inventory projection includes owned item groups and excludes currencies, progression, vitals and HP",()=>{
  wallet.registerAsset({key:"nbiCharge",label:"N-BI Arcane Charge",group:"equipment"});
  wallet.registerAsset({key:"moonRelic",label:"Moon Relic",group:"collectibles"});
  wallet.registerAsset({key:"manaShard",label:"Mana Shard",group:"resources"});
  const rows=wallet.inventoryRows({
    xp:40,mana:5,hp:7,hpPills:2,manaCapsules:2,casinoCredits:20,
    xCredits:3,nCredits:4,
    assets:{nbiCharge:1,moonRelic:2,manaShard:8}
  });
  assert.deepEqual(rows.map(row=>[row.key,row.value]),[["hpPills",2],["manaCapsules",2],["nbiCharge",1],["moonRelic",2]]);
  assert.ok(!rows.some(row=>["xp","mana","hp","casinoCredits","xCredits","nCredits","manaShard"].includes(row.key)));
});
test("inventory hides unowned items and does not invent empty entries",()=>{
  assert.deepEqual(wallet.inventoryRows({hpPills:0,manaCapsules:1,mana:0,assets:{nbiCharge:0}}),[]);
});

// Keep the Exchange wallet-reader and protocol lifecycle covered by the canonical wallet CI run.
require("./nu-exchange-engines.test.js");

test("all HP and Health assets are excluded from Exchange even in legacy or dynamic saves",()=>{
  const save=wallet.normalizeSave({
    xp:20,mana:4,hp:8,hpPills:1,
    assets:{hpShield:3,hpCapsules:2,healthReserve:5}
  });
  const forbidden=/^(?:hp|health)/i;
  assert.ok(!wallet.exchangeAssetRows(save).some(row=>forbidden.test(row.key)));
  for(const key of ["hp","hpPills","hpShield","hpCapsules","healthReserve"])
    assert.equal(wallet.isExchangeableAsset(save,key),false,key+" must never be exchangeable");
  assert.ok(!wallet.casinoSpendableAssets(save).some(row=>forbidden.test(row.key)));
});
