(() => {
  "use strict";
  const mount = document.getElementById("nu-pack-gate-mount");
  const home = document.getElementById("home-view");
  const calibrationNotice = document.getElementById("intro");
  const topbar = document.querySelector(".topbar");
  if (!mount || !home) return;
  const syncHomeVisibility = () => {
    const activeViews = Array.from(document.querySelectorAll(".view.active"));
    const calibrationDismissed = !calibrationNotice ||
      calibrationNotice.hidden ||
      calibrationNotice.classList.contains("hidden") ||
      getComputedStyle(calibrationNotice).display === "none" ||
      getComputedStyle(calibrationNotice).visibility === "hidden";
    const onHome = activeViews.length === 1 &&
      activeViews[0] === home &&
      home.classList.contains("active") &&
      !document.body.classList.contains("article-mode") &&
      calibrationDismissed;
    if (onHome && topbar) {
      const topbarBottom = topbar.getBoundingClientRect().bottom;
      mount.style.top = `${Math.ceil(Math.max(136, topbarBottom + 12))}px`;
    }
    mount.hidden = !onHome;
    mount.inert = !onHome;
    mount.setAttribute("aria-hidden", String(!onHome));
    if (!onHome) mount.classList.remove("nu-pack-identity-revealed");
  };
  const visibilityObserver = new MutationObserver(syncHomeVisibility);
  [document.body, ...document.querySelectorAll(".view"), calibrationNotice].filter(Boolean).forEach(element => {
    const attributeFilter = element === calibrationNotice ? ["class", "hidden", "style"] : ["class"];
    visibilityObserver.observe(element, { attributes: true, attributeFilter });
  });
  syncHomeVisibility();
  window.addEventListener("resize", syncHomeVisibility, { passive: true });
  const emergencyPath = window.location.pathname.indexOf("/emergency/") !== -1;
  const SESSION_KEY = "nu.emergency.session.v1";
  let ttlMs = 24 * 60 * 60 * 1000, lastWrite = 0, holdTimer = 0, dialog = null;

  function clearEmergencyMemory() {
    for (const storage of [localStorage, sessionStorage]) {
      for (let i = storage.length - 1; i >= 0; i--) {
        const key = storage.key(i);
        if (key && (key.startsWith("nu-emergency-") || key.startsWith("nu.emergency."))) storage.removeItem(key);
      }
    }
  }
  function readSession() {
    let session = null;
    try { session = JSON.parse(localStorage.getItem(SESSION_KEY) || "null"); } catch (_) {}
    const now = Date.now();
    if (!session || !Number.isFinite(session.lastActivity) || now - session.lastActivity > ttlMs) {
      clearEmergencyMemory();
      session = { startedAt: now, lastActivity: now };
    }
    localStorage.setItem(SESSION_KEY, JSON.stringify(session));
    return session;
  }
  function touchSession() {
    if (!emergencyPath || Date.now() - lastWrite < 30000) return;
    const session = readSession();
    session.lastActivity = Date.now();
    localStorage.setItem(SESSION_KEY, JSON.stringify(session));
    lastWrite = Date.now();
  }
  function closeDialog() {
    if (!dialog) return;
    dialog.remove(); dialog = null;
    mount.classList.remove("nu-pack-identity-revealed");
    document.body.classList.remove("nu-pack-gate-open");
    window.dispatchEvent(new Event("nu:gateway-close"));
    document.getElementById("nu-pack-gate")?.focus();
  }
  function openDialog() {
    if (dialog) return;
    window.dispatchEvent(new Event("nu:gateway-open"));
    document.body.classList.add("nu-pack-gate-open");
    dialog = document.createElement("div");
    dialog.className = "nu-pack-gate-backdrop";
    dialog.innerHTML = '<section class="nu-pack-gate-dialog" role="dialog" aria-modal="true" aria-labelledby="nu-pack-gate-question"><p class="nu-pack-gate-eyebrow">N.U · PACK TRANSITION</p><p id="nu-pack-gate-current" class="nu-pack-gate-current" role="status" aria-live="polite"></p><h2 id="nu-pack-gate-question"></h2><p class="nu-pack-gate-detail">Your current pack stays active unless you confirm this change.</p><div class="nu-pack-gate-actions"><button type="button" class="nu-pack-gate-confirm"></button><button type="button" class="nu-pack-gate-stay">Stay here</button></div></section>';
    const identity = document.getElementById("nu-pack-identity");
    dialog.querySelector("#nu-pack-gate-current").textContent = identity?.textContent?.trim() || "PACK IDENTITY UNVERIFIED";
    dialog.querySelector("#nu-pack-gate-question").textContent = emergencyPath ? "Do you want to return to the Live Pack?" : "Do you want to test the Emergency Pack?";
    const confirm = dialog.querySelector(".nu-pack-gate-confirm");
    confirm.textContent = emergencyPath ? "Return to Live Pack" : "Test Emergency Pack";
    dialog.querySelector(".nu-pack-gate-stay").addEventListener("click", closeDialog);
    confirm.addEventListener("click", () => {
      if (emergencyPath) {
        clearEmergencyMemory();
        window.top.location.replace("../main/index.html");
      } else {
        const now = Date.now();
        localStorage.setItem(SESSION_KEY, JSON.stringify({ startedAt: now, lastActivity: now }));
        window.top.location.replace("../emergency/emergency-demo.html");
      }
    });
    dialog.addEventListener("keydown", event => { if (event.key === "Escape") { event.preventDefault(); closeDialog(); } });
    document.body.appendChild(dialog);
    dialog.querySelector(".nu-pack-gate-stay").focus();
  }
  function startHold(event) {
    if (event && event.button !== undefined && event.button !== 0) return;
    if (event && (event.pointerType === "touch" || event.pointerType === "pen")) {
      mount.classList.add("nu-pack-identity-revealed");
    }
    if (event) event.preventDefault();
    clearTimeout(holdTimer);
    holdTimer = window.setTimeout(openDialog, 500);
  }
  function endHold(event) { clearTimeout(holdTimer); holdTimer = 0; if (event && (event.pointerType === "touch" || event.pointerType === "pen")) mount.classList.remove("nu-pack-identity-revealed"); }
  Promise.all([
    fetch("../pack-registry.json", { cache: "no-store", credentials: "same-origin" }).then(r => { if (!r.ok) throw new Error("registry unavailable"); return r.json(); }),
    fetch("./pack-passport.json", { cache: "no-store", credentials: "same-origin" }).then(r => { if (!r.ok) throw new Error("current pack passport unavailable"); return r.json(); })
  ]).then(async ([registry, currentPassport]) => {
    const candidate = registry?.packs?.emergency;
    let emergencyPassport = currentPassport;
    if (!emergencyPath) {
      const response = await fetch("../emergency/pack-passport.json", { cache: "no-store", credentials: "same-origin" });
      if (!response.ok) throw new Error("candidate passport unavailable");
      emergencyPassport = await response.json();
    }
    const active = !!candidate && candidate.availabilityStatus === "ACTIVE_TEST_CANDIDATE" &&
      candidate.packCommit === emergencyPassport.packCommit && candidate.machineQaStatus === "PASS" && candidate.integrityStatus === "PASS";
    if (!active) { if (emergencyPath) window.top.location.replace("../main/index.html"); return; }
    ttlMs = Math.max(1, Number(candidate.sessionIdleTtlHours) || 24) * 3600000;
    if (emergencyPath) {
      readSession();
      ["pointerdown","keydown","input","change","scroll"].forEach(name => window.addEventListener(name, touchSession, { passive: true }));
    }
    const currentPack = registry?.packs?.[emergencyPath ? "emergency" : "main"];
    const identity = document.createElement("div");
    identity.id = "nu-pack-identity";
    identity.className = "nu-pack-identity";
    identity.setAttribute("role", "status");
    identity.setAttribute("aria-live", "polite");
    const identityMatches = !!currentPack && currentPack.packCommit === currentPassport.packCommit;
    identity.textContent = identityMatches
      ? (emergencyPath ? "YOU ARE TESTING · EMERGENCY LIVE-PACK" : "YOU ARE PLAYING · MAIN LIVE-PACK") + "\n" + (currentPack.version || "VERSION UNKNOWN") + " · SHA " + currentPassport.packCommit.slice(0, 12)
      : "PACK IDENTITY UNVERIFIED";
    identity.dataset.packId = identityMatches ? currentPack.id : "UNVERIFIED";
    identity.dataset.packCommit = identityMatches ? currentPassport.packCommit : "";
    mount.appendChild(identity);
    const button = document.createElement("button");
    button.type = "button"; button.id = "nu-pack-gate"; button.className = "nu-pack-gate";
    button.setAttribute("aria-haspopup","dialog");
    button.setAttribute("aria-label", emergencyPath ? "Hold to return to the Live Pack" : "Hold to test the Emergency Pack");
    button.innerHTML = '<span class="nu-pack-gate-portal" aria-hidden="true"><span class="nu-pack-gate-portal-core"></span></span>';
    mount.appendChild(button);
    document.addEventListener("pointerdown", event => {
      if (!mount.contains(event.target)) mount.classList.remove("nu-pack-identity-revealed");
    }, true);
    button.addEventListener("pointerdown", startHold);
    ["pointerup","pointercancel","pointerleave"].forEach(name => button.addEventListener(name, endHold));
    button.addEventListener("keydown", event => { if (event.code === "Space" && !event.repeat) startHold(event); });
    button.addEventListener("keyup", event => { if (event.code === "Space") endHold(); });
    window.addEventListener("blur", endHold);
  }).catch(() => { if (emergencyPath) window.top.location.replace("../main/index.html"); });
})();
