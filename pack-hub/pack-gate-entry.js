(() => {
  "use strict";
  if(!/\/emergency\//.test(location.pathname)||/\/emergency\/qa\//.test(location.pathname))return;
  document.documentElement.setAttribute("data-nu-gate-pending","true");
  const root=new URL("../",location.href),mainUrl=new URL("index.html",root),sessionKey="nu.emergency.session.v1",day=86400000;
  const text=async(u)=>{const r=await fetch(u,{cache:"no-store",credentials:"same-origin"});if(!r.ok)throw Error("registry unavailable");return r.text();};
  const json=async(u)=>JSON.parse(await text(u));
  const digest=async(s)=>{if(!window.crypto?.subtle||!window.TextEncoder)throw Error("integrity API unavailable");const b=await window.crypto.subtle.digest("SHA-256",new TextEncoder().encode(s));return [...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,"0")).join("");};
  async function clear(reg){const e=reg?.emergency||{},keys=new Set([...(e.storageKeys||[]),sessionKey]),prefixes=e.storagePrefixes||["nu-emergency-","nu_emergency_","nu.emergency."];for(const store of [localStorage,sessionStorage])for(let i=store.length-1;i>=0;i--){const k=store.key(i);if(k&&(keys.has(k)||prefixes.some(p=>k.startsWith(p)))&&k!=="nu.emergency.returnNotice")store.removeItem(k);}if("caches"in window)for(const n of await caches.keys())if((e.cachePrefixes||["nu-emergency-"]).some(p=>n.startsWith(p)))await caches.delete(n);if(navigator.serviceWorker?.getRegistrations){const prefix=new URL("emergency/",root).pathname;for(const r of await navigator.serviceWorker.getRegistrations())if(new URL(r.scope).pathname.startsWith(prefix))await r.unregister();}}
  (async()=>{let reg=null;try{
    reg=await json(new URL("qa-pack-registry.json",root));const e=reg.emergency||{};
    if(reg.schema!=="NUGS-QA-PACK-REGISTRY/1"||reg.status!=="ACTIVE"||reg.gatePack?.status!=="ACTIVE"||e.status!=="ACTIVE"||e.machineQa?.status!=="PASS"||e.integrity?.status!=="PASS"||e.noDeployGuard?.status!=="PASS")throw Error("candidate inactive");
    if(!/^[0-9a-f]{40}$/.test(e.packCommit||""))throw Error("candidate SHA invalid");
    const s=JSON.parse(localStorage.getItem(sessionKey)||"null");
    if(!s||s.candidateId!==e.candidateId||s.candidateCommit!==e.packCommit||!Number.isFinite(s.lastActivity)||Date.now()-s.lastActivity>=day)throw Error("no active Gate Pack session");
    const mt=await text(new URL("emergency/emergency-pack-manifest.json",root)),hash=await digest(mt);
    if(hash!==e.manifestSha256)throw Error("manifest digest mismatch");
    const m=JSON.parse(mt);
    if(m.candidateIdentityId!==e.candidateId||m.runtimeRefreshSourceCommit!==e.sourceRuntimeCommit||m.publicGatePackAllowed!==true||m.publicTesterRouteAllowed!==true||m.localOnlyGatePackAllowed!==false||m.deployment?.publicDeploymentAllowed!==false||m.deployment?.productCanonicalGatePack?.allowed!==true||m.candidateLifecycle?.promotionEligible!==false)throw Error("manifest policy mismatch");
    const p=await json(new URL("emergency/pack-passport.json",root));if(p.candidateId!==e.candidateId||p.candidateCommit!==e.packCommit||p.packCommit!==e.packCommit||p.manifestSha256!==hash)throw Error("passport mismatch");
    const main=await json(new URL("build-info.json",root));if(main.packCommit!==reg.main?.packCommit||main.runtimeMachineQa?.status!=="PASS"||main.runtimeMachineQa?.commit!==reg.main.packCommit)throw Error("Main identity mismatch");
    document.documentElement.removeAttribute("data-nu-gate-pending");
    let last=0;const touch=()=>{const now=Date.now();if(now-last<15000)return;last=now;try{const cur=JSON.parse(localStorage.getItem(sessionKey)||"null");if(cur&&cur.candidateCommit===e.packCommit){cur.lastActivity=now;localStorage.setItem(sessionKey,JSON.stringify(cur));}}catch(_){}};
    ["pointerdown","keydown","touchstart","input","change","scroll"].forEach(n=>window.addEventListener(n,touch,{passive:true}));
  }catch(_){try{await clear(reg);}catch(__){}try{sessionStorage.setItem("nu.emergency.returnNotice","Emergency entry was blocked because Gate Pack verification failed.");}catch(__){}location.replace(mainUrl.href);}})();
})();
