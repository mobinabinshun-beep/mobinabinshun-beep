(() => {
  "use strict";
  const mount=document.getElementById("nu-pack-gate-mount");
  const home=document.getElementById("home-view");
  if(!mount||!home)return;
  mount.classList.add("nu-pack-identity");
  const emergency=/\/emergency\//.test(location.pathname);
  const root=new URL(emergency?"../":"./",location.href);
  const mainUrl=new URL("index.html",root);
  const emergencyUrl=new URL("emergency/index.html",root);
  const sessionKey="nu.emergency.session.v1";
  const day=86400000, holdMs=550;
  let registry=null, verified=false, timer=null, dialog=null, lastWrite=0;
  const at=(p)=>new URL(p,root);
  const getText=async(u)=>{const r=await fetch(u,{cache:"no-store",credentials:"same-origin"});if(!r.ok)throw Error("registry unavailable");return r.text();};
  const getJson=async(u)=>JSON.parse(await getText(u));
  const digest=async(s)=>{if(!window.crypto?.subtle||!window.TextEncoder)throw Error("integrity API unavailable");const b=await window.crypto.subtle.digest("SHA-256",new TextEncoder().encode(s));return [...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,"0")).join("");};
  const sha=(s)=>/^[0-9a-f]{40}$/.test(String(s||""));
  const homeActive=()=>home.classList.contains("active");
  async function verify(){
    const r=await getJson(at("qa-pack-registry.json")),e=r.emergency||{},m=r.main||{};
    if(r.schema!=="NUGS-QA-PACK-REGISTRY/1"||r.status!=="ACTIVE"||r.gatePack?.status!=="ACTIVE")throw Error("Gate Pack inactive");
    if(e.status!=="ACTIVE"||!e.candidateId||!sha(e.packCommit)||!sha(m.packCommit))throw Error("candidate identity invalid");
    for(const k of ["machineQa","integrity","noDeployGuard"]){if(e[k]?.status!=="PASS"||!Number(e[k]?.runId))throw Error("candidate QA evidence incomplete");}
    const mt=await getText(at("emergency/emergency-pack-manifest.json"));
    const hash=await digest(mt);
    if(hash!==e.manifestSha256)throw Error("manifest digest mismatch");
    const manifest=JSON.parse(mt);
    if(manifest.candidateIdentityId!==e.candidateId||manifest.runtimeRefreshSourceCommit!==e.sourceRuntimeCommit||
       manifest.publicGatePackAllowed!==true||manifest.publicTesterRouteAllowed!==true||manifest.localOnlyGatePackAllowed!==false||
       manifest.deployment?.publicDeploymentAllowed!==false||manifest.deployment?.productCanonicalGatePack?.allowed!==true||
       manifest.deployment?.productCanonicalGatePack?.route!=="SAME_ORIGIN_PRODUCT_CANONICAL_HOME_ONLY"||
       manifest.candidateLifecycle?.promotionEligible!==false)throw Error("candidate policy mismatch");
    const p=await getJson(at("emergency/pack-passport.json"));
    if(p.candidateId!==e.candidateId||p.candidateCommit!==e.packCommit||p.packCommit!==e.packCommit||p.manifestSha256!==hash)throw Error("passport mismatch");
    const b=await getJson(at("build-info.json"));
    const currentPack=emergency?e:m.main;
    const currentPassport=emergency?p:b;
    if(!currentPack)throw Error("current pack object missing; registry keys="+Object.keys(m).join(",")+"; main keys="+Object.keys(m.main||{}).join(","));
    if(!currentPassport)throw Error("current passport object missing; emergency="+emergency);
    if(!currentPack.packCommit||!currentPassport.packCommit)throw Error("packCommit missing; pack keys="+Object.keys(currentPack).join(",")+"; passport keys="+Object.keys(currentPassport).join(","));
    if(currentPack.packCommit!==currentPassport.packCommit)throw Error("current pack passport mismatch");
    if(b.packCommit!==m.main.packCommit||b.runtimeMachineQa?.status!=="PASS"||b.runtimeMachineQa?.commit!==m.main.packCommit)throw Error("Main identity mismatch");
    registry=r;verified=true;return r;
  }
  const session=()=>{try{return JSON.parse(localStorage.getItem(sessionKey)||"null");}catch(_){return null;}};
  const validSession=()=>{const s=session();return !!(s&&registry&&s.candidateId===registry.emergency.candidateId&&s.candidateCommit===registry.emergency.packCommit&&Number.isFinite(s.lastActivity)&&Date.now()-s.lastActivity<day);};
  function touch(){if(!emergency||!verified||Date.now()-lastWrite<20000)return;const s=session();if(!s)return;s.lastActivity=Date.now();localStorage.setItem(sessionKey,JSON.stringify(s));lastWrite=Date.now();}
  async function clearEmergency(){
    const e=registry?.emergency||{},keys=new Set([...(e.storageKeys||[]),sessionKey]),prefixes=e.storagePrefixes||["nu-emergency-","nu_emergency_","nu.emergency."];
    for(const store of [localStorage,sessionStorage])for(let i=store.length-1;i>=0;i--){const k=store.key(i);if(k&&(keys.has(k)||prefixes.some(p=>k.startsWith(p))))store.removeItem(k);}
    if("caches"in window)for(const n of await caches.keys())if((e.cachePrefixes||["nu-emergency-"]).some(p=>n.startsWith(p)))await caches.delete(n);
    if(navigator.serviceWorker?.getRegistrations){const scope=new URL("emergency/",root).pathname;for(const reg of await navigator.serviceWorker.getRegistrations())if(new URL(reg.scope).pathname.startsWith(scope))await reg.unregister();}
  }
  function link(parent,label,href){if(!href)return;const a=document.createElement("a");a.textContent=label;a.href=/^https?:/.test(href)?href:at(href).href;a.target="_blank";a.rel="noopener noreferrer";parent.append(a);}
  function close(){if(dialog){dialog.remove();dialog=null;mount.querySelector("button")?.focus();}}
  function open(){
    if(!verified||!registry||dialog)return;
    const e=registry.emergency,back=document.createElement("div"),box=document.createElement("section");
    back.className="nu-pack-dialog-backdrop";box.className="nu-pack-dialog";box.setAttribute("role","dialog");box.setAttribute("aria-modal","true");box.setAttribute("aria-labelledby","nu-pack-dialog-title");
    const h=document.createElement("h2");h.id="nu-pack-dialog-title";h.textContent=emergency?"Return to Live-Pack?":"Switch to Emergency Live-Pack?";
    const p=document.createElement("p");p.textContent=emergency?"Only Emergency data and its isolated cache will be cleared after confirmation. Main data remains untouched.":"Emergency is a temporary QA space. Main remains the default and its saved data stays separate.";
    const toggle=document.createElement("button");toggle.type="button";toggle.className="nu-pack-details-toggle";toggle.textContent="Test details";
    const details=document.createElement("div");details.className="nu-pack-details";details.hidden=true;
    for(const value of ["Candidate: "+e.candidateId+" · SHA: "+e.packCommit,"Runtime source: "+e.sourceRuntimeCommit,"Machine QA: PASS · Integrity: PASS · No-Deploy: PASS"]){const row=document.createElement("p");row.textContent=value;details.append(row);}
    link(details,"Change summary",e.changeSummaryUrl);link(details,"Human QA checklist",e.checklistUrl);link(details,"Machine QA evidence",e.machineQa.url);link(details,"Integrity evidence",e.integrity.url);link(details,"No-Deploy evidence",e.noDeployGuard.url);link(details,"Tester report",e.reportUrl);
    const actions=document.createElement("div");actions.className="nu-pack-dialog-actions";
    const yes=document.createElement("button");yes.type="button";yes.className="nu-pack-confirm";yes.textContent=emergency?"Return to Live-Pack":"Enter Emergency Live-Pack";
    const no=document.createElement("button");no.type="button";no.className="nu-pack-cancel";no.textContent="Cancel";
    actions.append(yes,no);box.append(h,p,toggle,details,actions);back.append(box);document.body.append(back);dialog=back;
    toggle.addEventListener("click",()=>details.hidden=!details.hidden);no.addEventListener("click",close);back.addEventListener("click",ev=>{if(ev.target===back)close();});
    box.addEventListener("keydown",ev=>{if(ev.key==="Escape"){ev.preventDefault();close();}if(ev.key==="Tab"){const fs=[...box.querySelectorAll("button,a[href]")].filter(x=>!x.disabled);if(fs.length){const first=fs[0],last=fs[fs.length-1];if(ev.shiftKey&&document.activeElement===first){ev.preventDefault();last.focus();}else if(!ev.shiftKey&&document.activeElement===last){ev.preventDefault();first.focus();}}}});
    yes.addEventListener("click",async()=>{yes.disabled=true;no.disabled=true;try{if(emergency){await clearEmergency();sessionStorage.setItem("nu.emergency.returnNotice","Returned to Live-Pack. Emergency-only state was cleared.");location.replace(mainUrl.href);}else{const now=Date.now();localStorage.setItem(sessionKey,JSON.stringify({candidateId:e.candidateId,candidateCommit:e.packCommit,startedAt:now,lastActivity:now}));location.replace(emergencyUrl.href);}}catch(_){yes.disabled=false;no.disabled=false;const warn=document.createElement("p");warn.className="nu-pack-error";warn.textContent="Safe transition failed. Current pack was not changed; retry or cancel.";box.append(warn);}});
    yes.focus();
  }
  function render(){
    if(!verified||!homeActive()){mount.hidden=true;return;}
    mount.hidden=false;
    let button=mount.querySelector("button.nu-pack-gate-button");
    if(!button){button=document.createElement("button");button.type="button";button.className="nu-pack-gate-button";button.innerHTML='<span class="nu-pack-gate-mark" aria-hidden="true">◈</span><span class="nu-pack-gate-label"></span>';button.setAttribute("aria-haspopup","dialog");button.addEventListener("pointerdown",start);button.addEventListener("pointerup",stop);button.addEventListener("pointerleave",stop);button.addEventListener("pointercancel",stop);button.addEventListener("keydown",ev=>{if((ev.code==="Space"||ev.code==="Enter")&&!ev.repeat)start(ev);});button.addEventListener("keyup",ev=>{if(ev.code==="Space"||ev.code==="Enter")stop(ev);});button.addEventListener("click",ev=>ev.preventDefault());mount.append(button);}
    button.setAttribute("aria-label",emergency?"Gate Pack. Current pack Emergency Live-Pack. Press and hold to return to Live-Pack.":"Gate Pack. Current pack Live-Pack. Press and hold to enter Emergency Live-Pack.");
    button.querySelector(".nu-pack-gate-label").textContent=emergency?"Gate Pack · Emergency Live-Pack":"Gate Pack · Live-Pack";
  }
  function start(ev){if(!verified||!homeActive()||timer)return;if(ev.type==="pointerdown"&&ev.button!==0)return;ev.preventDefault();const b=mount.querySelector("button");b?.classList.add("is-holding");timer=setTimeout(()=>{timer=null;b?.classList.remove("is-holding");open();},holdMs);}
  function stop(ev){if(ev)ev.preventDefault();if(timer)clearTimeout(timer);timer=null;mount.querySelector("button")?.classList.remove("is-holding");}
  async function boot(){
    try{
      await verify();
      if(emergency&&!validSession())throw Error("Emergency session missing or expired");
      if(emergency){touch();["pointerdown","keydown","touchstart","input","change","scroll"].forEach(n=>window.addEventListener(n,touch,{passive:true}));}
      const notice=sessionStorage.getItem("nu.emergency.returnNotice");
      if(notice&&!emergency){const p=document.createElement("p");p.className="nu-pack-notice";p.setAttribute("role","status");p.textContent=notice;mount.append(p);sessionStorage.removeItem("nu.emergency.returnNotice");}
      render();new MutationObserver(render).observe(document.body,{subtree:true,attributes:true,attributeFilter:["class","hidden"]});
      if(emergency)setInterval(async()=>{try{await verify();if(!validSession())throw Error("session expired");}catch(_){try{await clearEmergency();}catch(__){}sessionStorage.setItem("nu.emergency.returnNotice","Emergency candidate is no longer active. Main remains available.");location.replace(mainUrl.href);}},30000);
    }catch(error){console.error("Gate Pack verification failed:",error);mount.dataset.error=String(error?.message||error);mount.hidden=true;if(emergency){try{await clearEmergency();}catch(__){}sessionStorage.setItem("nu.emergency.returnNotice","Emergency entry was blocked because candidate verification failed.");location.replace(mainUrl.href);}}
  }
  boot();
})();
