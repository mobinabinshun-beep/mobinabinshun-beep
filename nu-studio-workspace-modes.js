/* N.U WorldCraft workspace modes — beginner-first layer over the existing Pixel Art Studio.
 * This module changes presentation only. It does not replace editor tools, artwork state,
 * import/export code, the adaptive runtime, game simulation, wallet, or saves.
 */
(function () {
  "use strict";

  function init() {
    const dock = document.getElementById("studio-dock");
    const canvas = document.getElementById("pixel-canvas");
    if (!dock || !canvas || document.getElementById("nu-workspace-mode-panel")) return;

    const style = document.createElement("style");
    style.textContent = [
      "#nu-workspace-mode-panel{display:grid;gap:12px;margin:0 0 12px;padding:14px;border:1px solid #65dcff55;border-radius:14px;background:linear-gradient(135deg,#102b3c,#0a1724);box-shadow:0 12px 32px #0003}",
      "#nu-workspace-mode-panel .mode-head{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}",
      "#nu-workspace-mode-panel .mode-title{font-size:14px;font-weight:800;color:#eaf6ff}",
      "#nu-workspace-mode-panel .mode-subtitle{font-size:11px;color:#a9bdcb}",
      "#nu-workspace-mode-panel .mode-switch{display:flex;gap:7px;flex-wrap:wrap}",
      "#nu-workspace-mode-panel button{border:1px solid #65dcff66;background:#0b1c2a;color:#eaf6ff;border-radius:9px;padding:9px 13px;font:inherit;font-size:12px;cursor:pointer}",
      "#nu-workspace-mode-panel button[aria-pressed=true]{background:#24465b;border-color:#ffc86b;color:#fff0c8;box-shadow:inset 0 0 0 1px #ffc86b55}",
      "#nu-workspace-mode-panel button:focus-visible{outline:3px solid #ffc86b;outline-offset:3px}",
      "#nu-workspace-mode-panel .guide-steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}",
      "#nu-workspace-mode-panel .guide-step{display:flex;align-items:center;gap:9px;text-align:left;min-height:62px;background:#0b1c2a}",
      "#nu-workspace-mode-panel .guide-step .step-icon{font-size:22px;flex:none}",
      "#nu-workspace-mode-panel .guide-step small{display:block;color:#9bb1c3;font-size:10px;margin-top:3px}",
      "#nu-workspace-mode-panel .guide-step[data-done=true]{border-color:#a7ff62;color:#d9ffd0}",
      "#nu-workspace-mode-panel .guide-foot{font-size:10px;color:#9bb1c3}",
      "body[data-nu-studio-mode=beginner] #studio-tabs{display:none!important}",
      "body[data-nu-studio-mode=beginner] #studio-tabpanels>section:not(#panel-palette){display:none!important}",
      "body[data-nu-studio-mode=beginner] #studio-properties-panel{display:none!important}",
      "body[data-nu-studio-mode=beginner] #studio-brush>*:not(:first-child){display:none!important}",
      "body[data-nu-studio-mode=beginner] #studio-quick-tools [data-tool]:nth-child(n+5){display:none!important}",
      "body[data-nu-studio-mode=beginner] #studio-quick-tools .tool{min-width:76px;min-height:58px;font-size:13px}",
      "body[data-nu-studio-mode=beginner] #studio-dock .dock-head span{display:none}",
      "body[data-nu-studio-mode=beginner] #studio-tabpanels{padding-top:6px}",
      "body[data-nu-studio-mode=beginner] #panel-palette .dock-note{display:none}",
      "@media(max-width:640px){#nu-workspace-mode-panel{padding:10px}#nu-workspace-mode-panel .guide-steps{grid-template-columns:1fr}#nu-workspace-mode-panel .guide-step{min-height:52px}}"
    ].join("\n");
    document.head.append(style);

    const panel = document.createElement("section");
    panel.id = "nu-workspace-mode-panel";
    panel.setAttribute("aria-label", "Workspace mode and visual guide");
    panel.innerHTML =
      '<div class="mode-head">' +
        '<div><div class="mode-title">میزکار خلاقیت · Creative Workspace</div>' +
        '<div class="mode-subtitle">از ساده شروع کن؛ هر زمان خواستی ابزارهای حرفه‌ای را باز کن.</div></div>' +
        '<div class="mode-switch" role="group" aria-label="Workspace mode">' +
          '<button type="button" data-workspace-mode="beginner" aria-pressed="true">🌱 ساده و آموزشی</button>' +
          '<button type="button" data-workspace-mode="professional" aria-pressed="false">🛠 حرفه‌ای</button>' +
        '</div>' +
      '</div>' +
      '<div class="guide-steps" aria-label="شروع سریع">' +
        '<button class="guide-step" type="button" data-guide-action="pencil"><span class="step-icon">✏️</span><span>۱. نقاشی را شروع کن<small>قلم را انتخاب کن و روی بوم بکش</small></span></button>' +
        '<button class="guide-step" type="button" data-guide-action="color"><span class="step-icon">🎨</span><span>۲. رنگت را انتخاب کن<small>از پالت رنگ استفاده کن</small></span></button>' +
        '<button class="guide-step" type="button" data-guide-action="export"><span class="step-icon">📦</span><span>۳. نتیجه را ذخیره کن<small>یک تصویر PNG خروجی بگیر</small></span></button>' +
      '</div>' +
      '<div class="guide-foot" aria-live="polite">راهنما اختیاری است؛ می‌توانی هر زمان آزادانه طراحی کنی یا به میزکار حرفه‌ای بروی.</div>';

    dock.parentNode.insertBefore(panel, dock);

    const modeButtons = Array.from(panel.querySelectorAll("[data-workspace-mode]"));
    const steps = Array.from(panel.querySelectorAll("[data-guide-action]"));
    const guideFoot = panel.querySelector(".guide-foot");

    function setMode(mode) {
      const professional = mode === "professional";
      document.body.dataset.nuStudioMode = professional ? "professional" : "beginner";
      modeButtons.forEach(button => {
        button.setAttribute("aria-pressed", String(button.dataset.workspaceMode === (professional ? "professional" : "beginner")));
      });
      guideFoot.textContent = professional
        ? "میزکار حرفه‌ای فعال است؛ تمام ابزارها، لایه‌ها و تنظیمات پیشرفته در دسترس‌اند."
        : "راهنما اختیاری است؛ می‌توانی هر زمان آزادانه طراحی کنی یا به میزکار حرفه‌ای بروی.";
    }

    function completeStep(action) {
      const button = steps.find(item => item.dataset.guideAction === action);
      if (button) button.dataset.done = "true";
    }

    modeButtons.forEach(button => button.addEventListener("click", () => setMode(button.dataset.workspaceMode)));

    steps.forEach(button => button.addEventListener("click", () => {
      const action = button.dataset.guideAction;
      if (action === "pencil") {
        const pencil = document.querySelector('#studio-quick-tools [data-tool="pencil"]');
        if (pencil) pencil.click();
        canvas.focus();
        guideFoot.textContent = "قلم انتخاب شد؛ روی بوم کلیک یا لمس کن و نقاشی را شروع کن.";
      } else if (action === "color") {
        const paletteTab = document.querySelector('#studio-tabs [data-tab="palette"]');
        if (paletteTab) paletteTab.click();
        const colorInput = document.getElementById("custom-color");
        if (colorInput) colorInput.focus();
        guideFoot.textContent = "یک رنگ از پالت انتخاب کن؛ سپس دوباره روی بوم نقاشی کن.";
      } else if (action === "export") {
        const png = document.getElementById("export-png");
        if (png) {
          png.click();
          guideFoot.textContent = "درخواست خروجی PNG ارسال شد؛ پیام آماده‌شدن فایل را در پایین میزکار ببین.";
        } else {
          guideFoot.textContent = "ابزار خروجی PNG در این نسخه پیدا نشد؛ میزکار حرفه‌ای را باز کن و بخش فایل‌ها را ببین.";
        }
      }
    }));

    canvas.addEventListener("pointerdown", () => completeStep("pencil"), { passive: true });
    panel.addEventListener("click", event => {
      if (event.target.closest("#panel-palette .swatch")) completeStep("color");
    });

    setMode("beginner");
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init, { once: true });
  else init();
})();
