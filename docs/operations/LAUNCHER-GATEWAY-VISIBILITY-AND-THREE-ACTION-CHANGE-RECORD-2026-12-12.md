# Launcher Gateway visibility and three-action contract — correction dossier

- Record ID: NUGS-LAUNCHER-GATEWAY-20261212-01
- Date: 2026-12-12
- Status: SOURCE-CORRECTED / MACHINE-QA-PASS / DEPLOYMENT-PENDING / HUMAN-QA-PENDING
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

## 9. Applied source correction

- Product launcher.html: 0efbad80d7ff6a1ad8fe1fce492e0cb242b36c8f.
- Main Live-Pack launcher.html: 5f735f1cc65be4a6eb11d0a3be54b6d586f7f3b5.
- Emergency Live-Pack launcher.html: 58ced0db1cbc5f9e82b5ba6772f98d3370f6dbcd.
- All three corrected launcher.html files now have the same Git blob SHA: 79509be839c00027635351b2723a6e9782728714.
- The body now declares both nu-launcher-page and nu-gateway-utility-active, so the Gateway has its utility-page scope before JavaScript initialization.
- Source Gateway actions are now exactly profile → menu → back. Their labels are 👤 PROFILE, 📋 MENU, 🏠 HOME, each with a concise accessible label.
- Product build normalizer emits the same three child-readable options and explicit aria-labels: builder commit 751b1f89e2c60c177a4ad0a27d5c277a41227c59 (blob 1ecf7e1aabc5f27708efeb57bcb792e4398911fd).
- Source contract test: Product commit edc2889dacb073c86a00479cd573444492a511d7 (blob c2e459ff794cc216fd422f4769b04964d3818b0f).
- Build fixture test: Product commit 831fe19cc6d25011ab8527a18e67d8449b7f4190 (blob c406f0ddf8c63fdc18c7ca8de7a48dfd28e44c40).
- Dual-pack browser test now checks the Main Launcher visible state and exact child-readable labels, and exercises the Emergency Launcher Profile and Menu routes in the Emergency runtime: Product commit 213c659d0a2b59f6cb8e1f8b0e5d7a37fe4f9b99 (blob 77d9f7d513483e1d06d20515cdcc512b7b2c36d6).
- No Gateway controller, pause/resume, pointer translation, page route implementation, or gameplay state code was changed. No Gate Pack, Home, Casino, Pixel Studio, HUD, XP, Mana, wallet, or save-state code was changed by this correction.
- Exact pre-change launcher.html blob ce30287efeed3bba4fbe044c0d0103850882a8a8 remains the per-repository recovery target. No branches were created.

## 10. Verification and deployment gate

- Source changes are committed sequentially in the existing default branches.
- Product pre-transfer machine gate, Main Live-Pack validation, Emergency candidate machine QA/integrity and the dual-pack browser smoke must pass on these exact new source SHAs before deployment.
- The Pages deploy workflow is workflow_dispatch-only. The connected GitHub actions available in this session do not include workflow dispatch; therefore no live deployment is claimed.
- Owner retest remains required after the corrected build is served. A successful source commit or machine test is not human approval.

## 11. Required Emergency integrity-manifest dependency — pre-change archived

- Emergency Machine QA run 49006402067 and Candidate Integrity run 49006402121 failed only at the declared launcher.html hash/byte-size check; the run logs identify `launcher.html` specifically. No other manifest entry was reported mismatched.
- Exact pre-change Emergency manifest blob: 7795b60a1f0b7b64bf9c00c9d61b180e44c371c6.
- Exact pre-change manifest entry:
```json
{"path":"launcher.html","gitBlobSha":"ce30287efeed3bba4fbe044c0d0103850882a8a8","bytes":11792,"verify":true}
```
- The source correction is already recorded in section 9. The manifest update is a required same-file integrity dependency, not an expansion into another runtime subsystem.
- New launcher.html blob: 79509be839c00027635351b2723a6e9782728714; exact UTF-8 byte size: 11214.
- Only this Emergency manifest entry is authorized to change. Every other manifest entry and all candidate admission / publication permissions remain unchanged.

## 12. Pack identity pin dependency — pre-change archived

- The corrected Launcher source changes the exact Main and Emergency pack commits. The dual-pack manifest must pin those new commits and their successful machine evidence before any QA deployment can be built.
- Exact pre-change Product manifest blob: eadcc7c4d09255fbc99b2dba770af494db8eadcb.
- Pre-change Main pin: commit 566ff20d252c89ab1df18478996e181cd674f369; machine evidence 48771885047.
- Pre-change Emergency pin: commit 22289050ff6c1dffd42846738fb2d9c6ad8891fd; machine QA 48770697003; integrity 48770697166.
- New Main commit: 5f735f1cc65be4a6eb11d0a3be54b6d586f7f3b5; exact Main push validation run 49006389448 is SUCCESS.
- New Emergency commit: 13d7e2fff4f72b3796c97733a92ba1659d4101f1; exact Emergency Candidate Machine QA run 49006661123 is SUCCESS; exact Emergency Candidate Integrity run 49006661114 is SUCCESS.
- Only these existing pin/evidence fields in dual-pack-manifest.json may change: main.packCommit, main.machineQaRunId, emergency.packCommit, emergency.machineQaRunId, emergency.integrityRunId. Candidate status, release status, file counts, runtime policy, QA-only mode, owner-scope evidence and TTL remain unchanged.

## 13. Exact replacement source and verification

### Corrected Launcher source

```html
<body class="nu-launcher-page nu-gateway-utility-active">
<nav id="nu-hex-gateway" aria-label="N.U quick navigation">
  <button class="nu-gateway-trigger" type="button" aria-expanded="false" aria-label="Open N.U navigation gateway">
    <svg viewBox="0 0 58 58" role="img" aria-hidden="true"><polygon class="hex-core" points="16,3 42,3 55,29 42,55 16,55 3,29"/><polygon class="hex-inner" points="18,9 40,9 49,29 40,49 18,49 9,29"/><text class="hex-mark" x="29" y="32" text-anchor="middle">N.U</text></svg>
  </button>
  <span class="nu-gateway-hint">MOVE TO NAVIGATE · TAP TO ENTER</span>
  <div class="nu-gateway-items">
    <button class="nu-gateway-item" type="button" data-action="profile" aria-label="Profile"><span>👤 PROFILE</span></button>
    <button class="nu-gateway-item" type="button" data-action="menu" aria-label="List / Menu"><span>📋 MENU</span></button>
    <button class="nu-gateway-item" type="button" data-action="back" aria-label="Home"><span>🏠 HOME</span></button>
  </div>
</nav>
```

### Corrected build-normalizer output

The Product builder emits the same three destinations and labels with explicit accessible names:
```html
<button class="nu-gateway-item" type="button" data-action="profile" aria-label="Profile"><span>👤 PROFILE</span></button>
<button class="nu-gateway-item" type="button" data-action="menu" aria-label="List / Menu"><span>📋 MENU</span></button>
<button class="nu-gateway-item" type="button" data-action="back" aria-label="Home"><span>🏠 HOME</span></button>
```

### Manifest dependency replacement

- Emergency integrity manifest correction commit: 13d7e2fff4f72b3796c97733a92ba1659d4101f1; manifest blob b45ae118737e2b371bc39d7d6d45b773d18fbe49. Only launcher.html entry changed to blob 79509be839c00027635351b2723a6e9782728714, 11214 bytes.
- Product dual-pack pin commit: a7c442c900d9b31a4279313391bbd5bf799b08be; manifest blob ef199237e64fe70ff8570643059f7ca2ebefafca. Main and Emergency source SHAs and their exact successful QA run IDs are pinned.

### Exact-source machine verification

- Product code candidate SHA: c22846bd559ff2c7d131b75ddcca2d72811851c0.
- Product pre-transfer machine gate: [run 49006817653](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49006817653) — SUCCESS; runtime regression suite and Chromium desktop/mobile smoke both passed.
- Arcane Shield/Mana regression: [run 49006817727](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49006817727) — SUCCESS.
- Main Live-Pack validation: [run 49006389448](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49006389448) — SUCCESS.
- Emergency Candidate Machine QA: [run 49006661123](https://github.com/mobinabinshun-beep/Emergency-Live-Pack/actions/runs/49006661123) — SUCCESS.
- Emergency Candidate Integrity: [run 49006661114](https://github.com/mobinabinshun-beep/Emergency-Live-Pack/actions/runs/49006661114) — SUCCESS.
- The dual-pack Pages workflow is workflow_dispatch-only and no dispatch action is exposed in this connection. The source candidate is **not deployed**; no live build identity or owner Human QA is claimed.
- Final state: SOURCE-CORRECTED / MACHINE-QA-PASS / READY-FOR-QA-DEPLOY / HUMAN-QA-PENDING.

## 14. Corrected verification boundary — built dual-pack smoke pending

- The Product pre-transfer runs `49006817653` and `49008643054` execute the Product-root regression/browser suite. They do not execute `tests/dual_pack_hub_browser_smoke.py` against the generated Main/Emergency site.
- The new Main and Emergency Launcher Gateway assertions (visibility, exact Profile → Menu → Home actions/labels, and same-pack Profile/Menu navigation) are in `tests/dual_pack_hub_browser_smoke.py`. They run in the manual dual-pack Pages workflow after the exact site is built and before the Pages write.
- The prior dual-pack smoke run `48760618404` predates the 2026-12-12 Launcher correction and is not evidence for the current candidate.
- Latest Product source candidate: `e7b495ebf49ba86018395b89c713da38cae8f43e`; exact Product pre-transfer gate [49008643054](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49008643054) — SUCCESS.
- Main validation [49006389448](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49006389448), Emergency Machine QA [49006661123](https://github.com/mobinabinshun-beep/Emergency-Live-Pack/actions/runs/49006661123), and Emergency Integrity [49006661114](https://github.com/mobinabinshun-beep/Emergency-Live-Pack/actions/runs/49006661114) — SUCCESS.
- **Current Launcher Gateway status:** SOURCE-CORRECTED / PRODUCT-MACHINE-QA-PASS / BUILT-DUAL-PACK-SMOKE-PENDING / NOT-DEPLOYED / HUMAN-QA-PENDING.
- Do not claim the corrected Main/Emergency Launcher Gateway passed built-site browser QA until the manual dual-pack workflow runs the new assertions. No deployment is claimed.
