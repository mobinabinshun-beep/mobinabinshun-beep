# Launcher Gateway visibility and three-action contract — correction dossier

- Record ID: NUGS-LAUNCHER-GATEWAY-20261212-01
- Date: 2026-12-12
- Status: OWNER-REPORTED / PRE-CHANGE-SOURCE-ARCHIVED / IMPLEMENTATION-PENDING
- Authority: direct repository-owner live test.
- Working lines: existing default branches only; no new branch.
- Parent owner report: docs/operations/OWNER-QA-2026-12-11-RUNTIME-IDENTITY-MANA-MENU-AND-GAME-SCOPE.md

## 1. Original human finding

«داخل صفحه لانچر + شناسنامه پک در حال اجرا در رانتایم هم گتیت وی اش پاک شده و برای برگشت به فهرست و یا هوم گیت وی نداریم»

The owner contract defines the Gateway's only three destinations, in order:
1. Profile
2. List / Menu
3. Home

## 2. Baseline and exact source identities

- Product source commit: 165e63c4637f82730b6b6149892a5777c30b134d
- Main Live-Pack commit: 566ff20d252c89ab1df18478996e181cd674f369
- Emergency Live-Pack commit: 22289050ff6c1dffd42846738fb2d9c6ad8891fd
- The three pre-change launcher.html files have the same blob SHA: ce30287efeed3bba4fbe044c0d0103850882a8a8.
- Product branch currently includes documentation-only descendant cad8d8b75d21d8c685f1b7781832b7bad3a930db.
- Recovery targets are the immutable source commit/blob identities above. The available GitHub connection does not expose a tag-creation action; no new branch or substitute branch will be created.

## 3. Source inspection and root-cause status

- launcher.html contains the Gateway scrim, trigger, navigation node and loads nu-hex-gateway.js.
- nu-hex-gateway.js computes standalone utility-page scope and toggles body.nu-gateway-utility-active; nu-hex-gateway.css uses that class to reveal the Gateway.
- The body initially declares only nu-launcher-page, so initial visibility depends on the JavaScript scope initializer running successfully. The owner's live failure is authoritative; static inspection alone cannot establish why that runtime initialization did not become visible in the tested session.
- The source HTML contains nine legacy actions. The dual-pack builder normalizes the published Launcher Gateway to three actions, but the source remains misleading and can drift.
- Correction strategy: declare the utility-active class on the Launcher body as a safe first-paint fallback, reduce the source navigation to the exact three owner-authorized actions, and retain the shared runtime's existing Profile/Menu/Home route behavior. The builder will continue to normalize the generated output.

## 4. Allowed scope

- Product: launcher.html, scripts/build_dual_pack_site.py, tests/nu-home-menu-and-gateway.test.js, tests/dual_pack_hub_browser_smoke.py, and this dossier.
- Main Live-Pack: launcher.html only.
- Emergency Live-Pack: launcher.html only.
- Build output: generated Launcher Gateway only.
- Explicitly forbidden: nu-hex-gateway.js, nu-hex-gateway.css, controller/input translators, Gateway pause ownership, gameplay HUD, XP/Mana economy, wallet/save data, unrelated page navigation, Home Gate Pack, and product runtime behavior outside Launcher Gateway.
- The normalized Gateway labels may gain recognizable emoji cues while preserving the three concise names and existing route IDs.

## 5. Exact pre-change code extract — Launcher body

```html
<body class="nu-launcher-page">
```

## 6. Exact pre-change code extract — legacy Launcher Gateway actions

```html
<nav id="nu-hex-gateway" aria-label="N.U quick navigation">
  <button class="nu-gateway-trigger" type="button" aria-expanded="false" aria-label="Open N.U navigation gateway">
    <svg viewBox="0 0 58 58" role="img" aria-hidden="true"><polygon class="hex-core" points="16,3 42,3 55,29 42,55 16,55 3,29"/><polygon class="hex-inner" points="18,9 40,9 49,29 40,49 18,49 9,29"/><text class="hex-mark" x="29" y="32" text-anchor="middle">N.U</text></svg>
  </button>
  <span class="nu-gateway-hint">MOVE TO NAVIGATE · TAP TO ENTER</span>
  <div class="nu-gateway-items">
    <button class="nu-gateway-item" type="button" data-action="back"><span>BACK<br>HOME</span></button>
    <button class="nu-gateway-item" type="button" data-action="library"><span>GAME<br>LIBRARY</span></button>
    <button class="nu-gateway-item" type="button" data-action="store"><span>N.U<br>STORE</span></button>
    <button class="nu-gateway-item" type="button" data-action="wallet"><span>WALLET</span></button>
    <button class="nu-gateway-item" type="button" data-action="profile"><span>PLAYER<br>PROFILE</span></button>
    <button class="nu-gateway-item" type="button" data-action="launcher"><span>LAUNCHER<br>SETTINGS</span></button>
    <button class="nu-gateway-item" type="button" data-action="studio"><span>CREATIVE<br>STUDIO</span></button>
    <button class="nu-gateway-item" type="button" data-action="casino"><span>N.U<br>CASINO</span></button>
    <button class="nu-gateway-item" type="button" data-action="resume"><span>RETURN<br>TO GAME</span></button>
  </div>
</nav>
```

## 7. Expected replacement and acceptance

- Body declares both nu-launcher-page and nu-gateway-utility-active.
- Exactly three action IDs remain: profile, menu, back. Their labels use recognizable emoji plus short words: 👤 PROFILE, 📋 MENU, 🏠 HOME.
- The build normalizer emits the same three options with explicit accessible labels.
- Gateway is visible on Main and Emergency Launcher pages, not merely present in the DOM.
- Profile opens the same pack's Profile view; Menu opens the same pack's Home Menu; Home opens the same pack's Home page.
- No Gateway or Gate Pack rules change on Home.
- Machine tests assert the body scope class, exact action order, visible rendering, and route destinations on both packs.

## 8. Recovery

Restore only the affected launcher.html file(s) from the exact per-repository pre-change commit/blob above. Restore the Product builder/test files from the recorded Product baseline. Do not reset a repository or pack. Re-run the Launcher Gateway smoke after any point-scoped recovery.
