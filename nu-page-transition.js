(() => {
  "use strict";
  if (window.__NUPageTransition) return;
  window.__NUPageTransition = true;

  const root = document.documentElement;
  const body = document.body;
  if (!body) return;

  const theme = getComputedStyle(root);
  const metaTheme = document.querySelector('meta[name="theme-color"]')?.content;
  const primary = theme.getPropertyValue("--accent").trim()
    || theme.getPropertyValue("--cyan").trim()
    || theme.getPropertyValue("--gold").trim()
    || metaTheme || "#65dcff";
  const secondary = theme.getPropertyValue("--gold").trim()
    || theme.getPropertyValue("--cyan").trim()
    || metaTheme || primary;
  root.style.setProperty("--nu-page-loader-accent", primary);
  root.style.setProperty("--nu-page-loader-accent-2", secondary);

  const overlay = document.createElement("div");
  overlay.id = "nu-page-transition";
  overlay.className = "is-loading";
  overlay.setAttribute("role", "status");
  overlay.setAttribute("aria-live", "polite");
  overlay.setAttribute("aria-label", "Loading page");
  overlay.innerHTML = '<svg class="nu-page-transition-frame" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true" focusable="false"><path class="nu-frame-trace nu-frame-trace-a" pathLength="400" d="M100 0 H0 V100 H100"/><path class="nu-frame-trace nu-frame-trace-b" pathLength="400" d="M100 100 H0 V0 H100"/></svg><span class="nu-page-transition-label" aria-hidden="true">LOADING</span>';
  body.appendChild(overlay);

  const priorInert = new Map();
  function lockPage() {
    for (const child of body.children) {
      if (child === overlay || priorInert.has(child)) continue;
      priorInert.set(child, !!child.inert);
      child.inert = true;
    }
    body.classList.add("nu-page-loading");
  }
  function unlockPage() {
    for (const [element, wasInert] of priorInert) {
      if (element.isConnected) element.inert = wasInert;
    }
    priorInert.clear();
    body.classList.remove("nu-page-loading");
  }
  lockPage();

  let leaving = false;
  function showLeavingState() {
    if (leaving) return;
    leaving = true;
    lockPage();
    overlay.classList.add("is-leaving");
    overlay.classList.remove("is-ready");
    overlay.hidden = false;
  }

  function internalDestination(anchor) {
    if (!anchor || anchor.hasAttribute("download")) return null;
    const target = (anchor.getAttribute("target") || "").toLowerCase();
    if (target && target !== "_self") return null;
    const href = anchor.getAttribute("href");
    if (!href || href.startsWith("#") || /^(mailto:|tel:|javascript:|data:)/i.test(href)) return null;
    let url;
    try { url = new URL(anchor.href, location.href); } catch (_) { return null; }
    if (url.origin !== location.origin) return null;
    if (url.pathname === location.pathname && url.search === location.search) return null;
    return url;
  }

  document.addEventListener("click", event => {
    if (event.defaultPrevented || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    const anchor = event.target instanceof Element ? event.target.closest("a[href]") : null;
    const destination = internalDestination(anchor);
    if (!destination) return;
    event.preventDefault();
    showLeavingState();
    window.setTimeout(() => location.assign(destination.href), 170);
  }, true);

  window.addEventListener("beforeunload", showLeavingState);
  window.addEventListener("pagehide", showLeavingState);

  async function finishWhenReady() {
    if (leaving) return;
    const elapsed = performance.now();
    const fontReady = document.fonts?.ready || Promise.resolve();
    await Promise.race([fontReady.catch(() => {}), new Promise(resolve => window.setTimeout(resolve, 1400))]);
    await new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve)));
    const remaining = Math.max(0, 220 - (performance.now() - elapsed));
    if (remaining) await new Promise(resolve => window.setTimeout(resolve, remaining));
    if (leaving) return;
    overlay.classList.add("is-ready");
    await new Promise(resolve => window.setTimeout(resolve, 360));
    overlay.classList.add("is-hidden");
    unlockPage();
    window.setTimeout(() => { overlay.remove(); }, 320);
  }

  if (document.readyState === "complete") {
    finishWhenReady();
  } else {
    window.addEventListener("load", finishWhenReady, { once: true });
  }
})();