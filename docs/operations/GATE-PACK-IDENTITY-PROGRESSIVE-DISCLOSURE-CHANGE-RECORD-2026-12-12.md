# Gate Pack identity — progressive disclosure change record

- Record ID: NUGS-GATE-PACK-IDENTITY-DISCLOSURE-20261212-01
- Date: 2026-12-12
- Status: SOURCE-CORRECTION-COMMITTED / MACHINE-QA-PASS / DEMO-QA-DEPLOYED / HUMAN-QA-PENDING
- Authority: direct owner request to remove the permanently visible information/description card and reveal it only after hover or touch.
- Working line: existing Product default branch; no new branch created.

## 1. Observed defect

The active Gate Pack script appended `#nu-pack-identity` beside the portal, and the stylesheet had no hidden default state. The pack/version/SHA identity therefore remained visible continuously and occupied visual space beside the portal.

This conflicted with the owner's text-free portal presentation contract and the request that supporting information be progressive disclosure rather than permanent UI.

## 2. Baseline and recovery

- Product branch head before this correction: `a078da96bd4f3a8613b27de5a0a70eeee3097f5e`.
- The current served runtime was the exact Product source parent `f1659665e587f44ad924ea2cf2b1ed4e06201136`; the intervening Product commit was documentation-only.
- The deployed source's Gate Pack CSS, JS and browser-smoke test blob SHAs were independently read back and matched the pre-change branch:
  - CSS: `cbaf9362c0a1662f96a584604c1bf753a1a2e50b`
  - JS: `4e6ec496beee57d1bbae1bfd4e2777768ac4e762`
  - Browser smoke: `368c17d5cbdac1ed6515544ee2bbe81214cf24ee`
- Current QA deployment and archive evidence: [dual-pack deployment run 48914779978](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/48914779978), SUCCESS; the deployment record reports exact Main/Emergency passport verification and pre/post deployment archive read-back. Browser artifact ID: `16590539349`.
- Exact pre-change Product commit and the above file blobs are the recovery targets. No tag or backup branch is claimed.

## 3. Authorized scope

**Changed paths**
- `pack-hub/pack-gate.css`
- `pack-hub/pack-gate.js`
- `tests/dual_pack_hub_browser_smoke.py`
- This change record.

**Explicitly unchanged**
- Gate Pack's candidate admission checks, registry/passport identity matching, 500 ms hold gesture, dialog wording, confirm/decline behavior and transition destinations.
- Main/Emergency memory separation, Emergency idle expiry and cleanup.
- Gateway, game runtime, HUD, pack registry, manifests, deployment workflows, permissions and release policy.

## 4. Correction

- The identity card is hidden by default with opacity and visibility, so it no longer creates a permanent visual panel.
- It is positioned outside the flex layout while hidden, so the portal stays anchored and does not reserve a blank card-sized area.
- Desktop hover reveals the identity with a short opacity/position transition.
- Keyboard focus-visible reveals it for accessible discovery.
- Touch/pen press reveals it; a touch outside the Gate Pack dismisses it. The existing press-and-hold action is unchanged.
- Closing the transition dialog clears the touch-reveal state.
- Reduced-motion preferences disable the reveal transition.
- The portal itself remains text-free and retains its accessible name.

## 5. Regression coverage added

The dual-pack browser smoke now checks:
- Main and Emergency identity content remains available to the runtime but is visually hidden by default.
- Hover reveals the identity and leaving the portal hides it again.
- Mobile touch reveals the identity and tapping elsewhere dismisses it.
- Existing hold-to-open, confirm/decline, both transition directions, pack memory behavior and Gateway checks remain in the same smoke path.

## 6. Verification and delivery status

- Source writes were committed sequentially on the existing default branch.
- The push-triggered pre-transfer machine gate and publication-security contract must pass on the exact final Product SHA before a QA deployment is eligible.
- The dual-pack Pages deployment is a separate manual workflow. It has not been dispatched from this connection; therefore this source correction is **not yet claimed live**.
- Human QA and owner acceptance remain pending until the exact corrected build is served and retested.

## 7. Commit trail

- CSS initial progressive-disclosure rule: `0dfad14b88b4f40918ce726397f5607158fd9ecc`.
- CSS layout-safe positioning: `c2d8e98ee005ce85859385bb362ec07b52e4871d`.
- JS touch reveal and dismissal behavior: `9e1d9816bc9e16b992b465c2502b0f5756574050`, refined so the outside-tap listener is initialized only after a valid active candidate: `b0b1132174a3bf28a2e82bf4a177a35c854592c3`.
- Browser smoke coverage: `d18f33d808c3e6fe5767daeeb4040ecbeb97788e`, refined to read hidden text without making it visible: `18167d0566171b7e26b5b5d2ff913432c199de1f`.

No other runtime surface was changed.

- Home-exit state cleanup: `550009b8f74e46b3e7cbaa7522400c847533fe33` clears the touch-reveal state whenever Gate Pack leaves Home.
- Mobile navigation regression assertion: `d4ca12f5e01aa86b7560fab34bd74b7949dcd03e` verifies that leaving and returning to Home does not leave the identity card exposed.

## 8. Final machine verification and public QA deployment

- Final Product source SHA: `165e63c4637f82730b6b6149892a5777c30b134d`.
- Final Gate Pack CSS commit: `f0ffc6ded23436d094d5b91aec45db44d45659bb`; final CSS blob: `220c1c1202ccfd816d9f44117c0aec953a3291e4`.
- Final Gate Pack JS commit: `550009b8f74e46b3e7cbaa7522400c847533fe33`; final JS blob: `3b4a685af1c89339a655e6566b406867cb0e4d67`.
- Final browser-smoke test commit: `165e63c4637f82730b6b6149892a5777c30b134d`; final test blob: `f3de67bb9a59caab23ffaebdb17bbdec956c873d`.
- Exact-source baseline capture: [run 48921603516](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/48921603516), SUCCESS.
- Exact-source pre-transfer machine gate: [run 48921603554](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/48921603554), SUCCESS; runtime regression suite and Chromium desktop/mobile smoke passed.
- Publication security contract: [run 48921603570](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/48921603570), SUCCESS.
- Final dual-pack QA deployment: [run 48921781528](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/48921781528), SUCCESS.
- The final dual-pack browser smoke passed on the exact staged candidate, including Main/Emergency identity hidden by default, desktop hover reveal, touch reveal and outside dismissal, Home-exit reset, and the existing hold/transition/memory/Gateway regressions.
- Pre-deployment archive/read-back and post-deployment archive/read-back: PASS.
- Served hub, Main and Emergency routes, registry identity and both exact pack passport SHAs: PASS.
- Main Live-Pack SHA: `566ff20d252c89ab1df18478996e181cd674f369`.
- Emergency Live-Pack SHA: `22289050ff6c1dffd42846738fb2d9c6ad8891fd`.
- Browser evidence artifact: `nugs-dual-pack-browser-smoke`, ID `16593179826`.
- Pages artifact ID: `16594276197`.
- QA URL: https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html
- Promotion/handoff workflow: [run 48921757897](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/48921757897), SUCCESS; exact dual-pack QA handoff recorded in Product automation log Issue 285.

## 9. Preserved failed candidates and correction

- Dual-pack candidate Product SHA `812df09355b2c2036c0873e1f699fe3c4e69fbc7`, deployment run `48921372383`: browser smoke correctly rejected the candidate because a touch browser retained a sticky CSS `:hover` state after returning to Home.
- Candidate Product SHA `9420231fe6b5b126bee54b1b27935d7f3b75a8ad`, deployment run `48921498893`: the same mobile sticky-hover regression remained; deployment did not proceed.
- Root cause was the unconditional CSS hover selector matching touch-emulated hover. The final correction limits CSS hover reveal to `(hover:hover) and (pointer:fine)`; touch/pen uses its explicit pointer path. The exact final candidate then passed the full dual-pack browser smoke and was deployed.
- These failed runs remain preserved as evidence; neither was treated as a successful deployment or owner acceptance.

Human QA and owner product approval remain PENDING. This is a public QA candidate, not a production release.

---
## 10. Owner live retest — identity disappears at the moment of transition (2026-12-12)

- **Status update:** OWNER-RETEST-FAILED / CORRECTION-OPEN. The prior successful machine/browser deployment remains historical evidence; it does not override this direct owner finding.
- **Original owner finding:** «گیت پک هیچ اعلان و اطلاعیه ای نشون نمیده که بشه فهمید داخل کدوم پک زنده ای».
- **Exact live source baseline:** Product 165e63c4637f82730b6b6149892a5777c30b134d; pack-hub/pack-gate.js blob 3b4a685af1c89339a655e6566b406867cb0e4d67; pack-hub/pack-gate.css blob 220c1c1202ccfd816d9f44117c0aec953a3291e4.
- **Root cause confirmed:** the runtime identity is correctly fetched from a matching registry/passport and attached beside the text-free portal, but it is hidden by default. When the 500 ms hold opens the full-screen transition backdrop (z-index 10000), the identity remains behind that backdrop (mount z-index 9998). The tester therefore loses the identity at the exact moment the transition question appears.
- **Allowed point:** Gate Pack transition dialog identity disclosure only. Preserve text-free portal, progressive disclosure, hold duration, registry/passport matching, candidate admission, memory rules, dialog choices, and both transition destinations.
- **Forbidden:** no Gateway changes, no Home layout changes, no pack memory or wallet changes, no pack registry/passport/deployment-policy changes.
- **Pre-change source extract — exact existing dialog markup and identity question setup:**

```javascript
function openDialog() {
  if (dialog) return;
  window.dispatchEvent(new Event("nu:gateway-open"));
  document.body.classList.add("nu-pack-gate-open");
  dialog = document.createElement("div");
  dialog.className = "nu-pack-gate-backdrop";
  dialog.innerHTML = '<section class="nu-pack-gate-dialog" role="dialog" aria-modal="true" aria-labelledby="nu-pack-gate-question"><p class="nu-pack-gate-eyebrow">N.U · PACK TRANSITION</p><h2 id="nu-pack-gate-question"></h2><p class="nu-pack-gate-detail">Your current pack stays active unless you confirm this change.</p><div class="nu-pack-gate-actions"><button type="button" class="nu-pack-gate-confirm"></button><button type="button" class="nu-pack-gate-stay">Stay here</button></div></section>';
  dialog.querySelector("#nu-pack-gate-question").textContent = emergencyPath ? "Do you want to return to the Live Pack?" : "Do you want to test the Emergency Pack?";
}
```

- **Required replacement:** add a dedicated identity line inside the dialog itself, populated with textContent from the already-verified #nu-pack-identity element. It must state Main Live-Pack or Emergency Live-Pack, version and the same 12-character SHA already shown by the passport. If the identity element is missing, show PACK IDENTITY UNVERIFIED; never infer identity from URL alone.
- **Acceptance:** both Main→Emergency and Emergency→Main dialogs visibly show the current pack name, version and SHA before confirmation; Stay/Escape leaves the current pack unchanged; the portal remains text-free; memory behavior is unchanged.
- **Recovery:** exact pre-change Product commit and JS/CSS blob SHAs above. The previous dialog code is preserved in this dossier before replacement.

## 11. Surgical replacement — verified identity inside the transition dialog

- Replaced only the Gate Pack dialog template in pack-hub/pack-gate.js and appended a dedicated identity style in pack-hub/pack-gate.css.
- The dialog now reads the already-created, registry/passport-matched #nu-pack-identity element and copies its textContent into a visible role=status line inside the modal. Missing identity is explicitly shown as PACK IDENTITY UNVERIFIED.
- The portal remains text-free. No registry/passport matching, candidate gate, hold timing, confirm/decline route, emergency TTL, or storage key was changed.
- Exact replacement logic:

```javascript
dialog.innerHTML = '<section class="nu-pack-gate-dialog" role="dialog" aria-modal="true" aria-labelledby="nu-pack-gate-question"><p class="nu-pack-gate-eyebrow">N.U · PACK TRANSITION</p><p id="nu-pack-gate-current" class="nu-pack-gate-current" role="status" aria-live="polite"></p><h2 id="nu-pack-gate-question"></h2><p class="nu-pack-gate-detail">Your current pack stays active unless you confirm this change.</p><div class="nu-pack-gate-actions"><button type="button" class="nu-pack-gate-confirm"></button><button type="button" class="nu-pack-gate-stay">Stay here</button></div></section>';
const identity = document.getElementById("nu-pack-identity");
dialog.querySelector("#nu-pack-gate-current").textContent = identity?.textContent?.trim() || "PACK IDENTITY UNVERIFIED";
```

- Regression smoke now requires the dialog identity text to equal the exact identity text already sourced from the active pack passport for both Main and Emergency.
- Product JS commit: 115e6234531b5bcff455079b26aeecb585f365c0 (blob 8d5f708879d41851b686353bac192d0895965cd0).
- Product CSS commit: a147939f3f9d0657e25af0a92cdb086cb99e6843 (blob 9fdfe7b8a3c0c220d189700c688160a725859843).
- Browser-smoke assertion commit: efd2cf5afc7239612d1bb3ef086678d8c4a682ed (blob 7397bc43bcf9e89c39aaca1146b7803ff8b9ce8f).
- Verification status at record time: source and tests committed; exact-source machine and Chromium run pending. No new branch or tag created. The previous immutable commit/blob remains the recovery target.

## 12. Exact-source machine verification

- Exact Product candidate SHA: c22846bd559ff2c7d131b75ddcca2d72811851c0.
- Exact-source pre-transfer gate: [run 49006817653](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49006817653) — SUCCESS.
- Runtime integrity and complete regression suite: SUCCESS.
- Product-root Chromium desktop/mobile smoke: SUCCESS. It does NOT run the built dual-pack smoke; therefore it does not verify Main→Emergency or Emergency→Main dialog identity equality on this candidate.
- Arcane Shield/Mana regression on the same Product SHA: [run 49006817727](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49006817727) — SUCCESS.
- Graphics preview smoke: [run 49006817616](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49006817616) — SUCCESS.
- Studio export regression: [run 49006817598](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49006817598) — SUCCESS.
- Public runtime baseline capture: [run 49006817668](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49006817668) — SUCCESS.
- Main pack source validation: [run 49006389448](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49006389448) — SUCCESS.
- Emergency candidate machine QA: [run 49006661123](https://github.com/mobinabinshun-beep/Emergency-Live-Pack/actions/runs/49006661123) — SUCCESS.
- Emergency candidate integrity: [run 49006661114](https://github.com/mobinabinshun-beep/Emergency-Live-Pack/actions/runs/49006661114) — SUCCESS.
- The earlier Emergency failure on run 49006402067 was caused by the old manifest hash/size for launcher.html; the exact manifest entry was corrected and the new exact-source QA/integrity runs above passed.
- **Deployment status:** NOT DEPLOYED. The canonical Pages workflow is workflow_dispatch-only; this GitHub connection exposes no workflow-dispatch action. Do not treat machine PASS as a live deployment or human acceptance.
- **Current status:** MACHINE-QA-PASS / READY-FOR-OWNER-APPROVED-QA-DEPLOY / HUMAN-QA-PENDING.

## 13. Corrected verification boundary — built dual-pack smoke pending

A previous wording in section 12 overstated what the Product pre-transfer browser job exercised. Correction:

- Product pre-transfer run `49006817653` and the later exact candidate run `49008643054` execute the Product-root Chromium smoke. They do not build the dual-pack site and do not execute `tests/dual_pack_hub_browser_smoke.py`.
- The new Main→Emergency and Emergency→Main dialog identity assertions live in `tests/dual_pack_hub_browser_smoke.py`. They run only in `.github/workflows/deploy-dual-live-pack-pages.yml` after the exact dual-pack site is built and before the Pages write.
- The prior dual-pack smoke run `48760618404` belongs to the previous candidate; it is not evidence for the 2026-12-12 identity-dialog correction.
- Latest Product source candidate: `e7b495ebf49ba86018395b89c713da38cae8f43e`.
- Exact Product pre-transfer gate for that candidate: [run 49008643054](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49008643054) — SUCCESS. This validates Product source/regression, not the built dual-pack dialog.
- Main source validation [49006389448](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49006389448), Emergency Machine QA [49006661123](https://github.com/mobinabinshun-beep/Emergency-Live-Pack/actions/runs/49006661123), and Emergency Integrity [49006661114](https://github.com/mobinabinshun-beep/Emergency-Live-Pack/actions/runs/49006661114) remain SUCCESS.
- **Current Gate Pack identity-dialog status:** SOURCE-CORRECTED / PRODUCT-MACHINE-QA-PASS / BUILT-DUAL-PACK-SMOKE-PENDING / NOT-DEPLOYED / HUMAN-QA-PENDING.
- Do not claim the corrected dialog was browser-verified on the built dual-pack candidate until the manual deployment workflow runs its pre-deploy smoke. That workflow is not dispatched from this connection.


## 14. Owner follow-up — transient identity card, menu clearance and exact QA deployment (2026-12-12)

This section supersedes the older `NOT-DEPLOYED` / `BUILT-DUAL-PACK-SMOKE-PENDING` status in sections 12–13 for the final candidate recorded below. Earlier failed candidates remain preserved; they are not erased or reclassified as successful.

### Owner requirements understood
- Identity/details card is hidden in the normal state and remains readable when revealed.
- Desktop mouse hover and active touch may reveal it; on touch/pen release it must close again. It must not stay open after the finger is removed.
- Gate button and its revealed card must sit below the Home MENU control and must not obstruct the MENU click.
- Gate remains conditional on a real, exact, active Emergency QA candidate; no candidate or failed evidence means no Gate.
- A confirmed Gate action must change the active pack, not merely animate a decorative selector.
- Future Generation 2 Gate role and cross-generation shared-service continuity are preserved in the existing Generation 2 inventory; they are not activated by this UI correction.

### Root causes found and surgical changes
1. The touch handler added `nu-pack-identity-revealed` on pointerdown, but the prior `endHold()` only cleared the hold timer. It did not remove the reveal class on pointerup/pointercancel/pointerleave. Updated `endHold(event)` to clear the class for touch/pen release.
2. The Gate mount was positioned at the top edge of the page, level with the Home top bar. Moved only the Gate mount to `top:clamp(88px,11vh,118px)` on desktop and `top:clamp(82px,10vh,96px)` on mobile.
3. The identity card had a max-width but no explicit width while absolutely positioned next to a narrow mount. Browser measurement showed it could shrink below a readable width. Added an explicit responsive width: `min(420px, calc(100vw - 112px))` on desktop and `calc(100vw - 94px)` on mobile.
4. The browser test was corrected to assert actual menu/profile state rather than transient URL query parameters that the app intentionally removes; the first-visit intro is closed before the independent MENU click check; the Emergency Launcher test no longer nests the same `#nu-hex-gateway` selector twice; and the mobile test now requires dismissal on touch release instead of incorrectly expecting a persistent card after a tap.

### Exact changed Product paths
Only these Product files changed for this correction:
- `pack-hub/pack-gate.css` — final blob `87c58b1ba1c05a7fb3e9734f4891f51a50544b60`.
- `pack-hub/pack-gate.js` — final blob `12c0c463ea9a0f792dcbfdc359116ae9f10e959b`.
- `tests/dual_pack_hub_browser_smoke.py` — final blob `d03309ad7d354db4058b75ad233f0b8da1b86be5`.

No Main or Emergency game/runtime source, Launcher source, renderer source, calibration engine, economy, wallet, store, exchange, profile, storage schema, pack manifest, pack SHA, Pages settings or route implementation was changed by this UI correction.

### Archive and recovery
- Exact pre-change Product CSS/JS/test and pre-change documents are preserved under `04-OPERATIONAL-EVIDENCE/2026-12-12/NU-GATE-PACK-UI-CHANGE-001/pre-change/` and `documentation-pre-change/`.
- Failed machine candidates 1–5 are preserved individually under the same archive record; each has its own source manifest and exact read-back verification.
- Final post-change Product CSS/JS/test are preserved under `04-OPERATIONAL-EVIDENCE/2026-12-12/NU-GATE-PACK-UI-CHANGE-001/post-change/`, with exact Product source SHA `43bcb28c2ebc7449508b9d0ed3116b44e325bf74`.
- Served public runtime baseline: run `49011220099`, captured `140/140` paths, zero HTTP 404, zero hash mismatches, zero unresolved local references; archive SHA-256 `09ade07ac0ca14fdfc4862f12957aec0f0e48e5a6e18075454fd06436e80e4c5`.
- Dual-pack deployment archive: `03-PROJECT-ARCHIVES/NUGS/2026/DUAL-PACK-QA-DEPLOY-49012443768/`. Pre-deploy Main archive SHA-256 `7e03a8ed42cdfe702c6b092d52c329381dd20dc3f8245b896d201d303bc5d2bd`; Emergency archive SHA-256 `cb532bd5963e20c40af0633ca92da5174eef8b6402806875238d44cb7229556e`; staged site SHA-256 `7ff600157f2cc7ce22393df9166950aa086790c1c66971768c12407df4d06782`. Post-deploy site was read back and matched the same SHA-256.

### Exact-source machine QA and deployment
- Product source SHA: `43bcb28c2ebc7449508b9d0ed3116b44e325bf74`.
- Main Live-Pack SHA: `5f735f1cc65be4a6eb11d0a3be54b6d586f7f3b5`.
- Emergency candidate SHA: `13d7e2fff4f72b3796c97733a92ba1659d4101f1`.
- Product pre-transfer machine gate: [run 49012329487](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49012329487) — SUCCESS.
- Dual-pack real-browser smoke and Pages deployment: [run 49012443768](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49012443768) — SUCCESS.
- Browser evidence artifact: `nugs-dual-pack-browser-smoke`, artifact ID `16633645522`.
- Pages artifact: `github-pages`, artifact ID `16633431149`.
- Served hub, Main route, Emergency route and pack registry returned HTTP 200; served pack-registry exact SHA checks passed.
- Promotion/handoff workflow: [run 49012420074](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49012420074) — SUCCESS; exact handoff recorded in Product automation log Issue 285.
- QA URL: https://mobinabinshun-beep.github.io/mobinabinshun-beep/

### Current status and remaining architecture boundary
- **Gate UI correction:** DEPLOYED TO PUBLIC QA PREVIEW / MACHINE-BROWSER-PASS.
- **Human QA:** PENDING. Owner production acceptance: PENDING. This is not a production release.
- The Gate performs a real transition: Main navigates to the Emergency demo wrapper, the wrapper verifies the Emergency manifest and starts the Emergency runtime; the reverse Gate returns to Main. Current Emergency entry still uses an iframe and the Gate bypasses the standalone Launcher calibration page. The game page performs its own runtime calibration; the separate Launcher calibration state is pack-specific but is not yet wired into the game/render loop.
- The full-page/no-iframe transition and Launcher-to-runtime calibration integration remain architecture work. Repository issue #99 and protocol amendment PR #3 remain the governance path; the amendment is still draft and the active single-Live-Pack protocol remains in force. Do not change production topology, pack runtime routes or Pages configuration until that amendment is explicitly approved and activated.
- The owner requirements for per-pack entry announcement, calibration actually applied to the selected renderer, exclusive renderer lifecycle, and cross-generation Launcher/calibration/renderer continuity are recorded in `Repository/Operations/2026-12-09/NUGS-DUAL-LIVE-PACK-AND-MACHINE-HUMAN-DELIVERY-ARCHITECTURE-001-fa.md`. The future Generation 2 continuity and Gate role are recorded in `Repository/PARKED/GENERATION-2/GEN2-PRESERVATION-INVENTORY-2026-11-11.md`.


## 15. Owner amendment — Home-only Gate, minimal menu and universal page loading (2026-12-12)

**Authority:** direct owner instruction in the current conversation.  
**Working line:** existing Product default branch only. No branch is created.  
**Baseline Product SHA:** 994ca82da0205ea0d384f9db9077942b9c5d269b.  
**Pinned source baselines:** Main Live-Pack 5f735f1cc65be4a6eb11d0a3be54b6d586f7f3b5; Emergency Live-Pack 13d7e2fff4f72b3796c97733a92ba1659d4101f1.  
**Pre-change archive:** [HOME-GATE-AND-ALL-PAGE-NEON-TRANSITION-001](https://github.com/mobinabinshun-beep/N.U-Game-Studio-Archive/tree/main/04-OPERATIONAL-EVIDENCE/2026-12-12/HOME-GATE-AND-ALL-PAGE-NEON-TRANSITION-001/pre-change/). All seven source snapshots were read back after archival.

### Binding owner decisions
1. Gate Pack belongs only to the Home / Game Library view. It is not mounted on Launcher, Store, Wallet, Profile, Exchange, Casino, Studio, standalone game pages, or other routes. Within the Home document it is visible only while Home is the sole active view; any other active view or article overlay hides it and removes its hit area.
2. The Menu must not contain a separate Game Library destination. The Home/Gateway route already provides the return path; a second library link is redundant and is removed from the generated Main and Emergency Home menus. The existing Menu open/close control remains the only control for closing a Menu opened from Home.
3. Every generated HTML page in the dual-pack QA site receives the same shared full-page loading transition. The two neon traces begin at the upper-right and lower-right frame corners, travel in opposite directions around the viewport edges, and complete the frame only after the destination document's load/readiness gate succeeds. The accent colors are read from each page's own theme variables, with a safe fallback.
4. While loading, page controls are unavailable. Navigation remains full-page; no background pack runtime, iframe preloading or concurrent renderer is introduced. Reduced-motion and high-contrast preferences must remain usable.
5. The classic LV/XP/Mana HUD, game rules, wallet/save namespaces, Gateway controller semantics and unrelated modules are excluded.

### Implementation scope
- Product dual-pack builder: inject shared transition assets into every generated HTML page and apply the Game Library menu removal to both generated Home pages.
- Dual-pack manifest: declare HOME_ONLY Gate visibility, no duplicate Game Library menu destination, and the all-page neon transition contract.
- Gate script/style: fail closed outside the sole active Home view; keep the Gate mount hidden and non-interactive elsewhere.
- Focused builder, browser and regression tests must prove page coverage, menu absence, and Gate visibility only on Home.

### Acceptance and delivery boundary
- Build output must show transition assets on the hub, Main and Emergency HTML pages; page-specific accent values must be resolved from each page theme.
- Browser checks must verify Gate is absent/hidden on non-Home views and other routes, and the Menu has no Game Library option.
- All existing pack identity, QA, exact-SHA, archive, rollback and human acceptance gates remain in force. No deployment, protocol activation, Pages settings, DNS, permissions or secrets are changed by this record alone.
- Status remains IMPLEMENTATION-IN-PROGRESS until exact-head machine tests and a verified post-change archive pass; deployment/human QA are separate states.
