# Launcher identity tab and public UI decluttering — 2026-11-29

## Request
Remove persistent candidate/management banners from public-facing pages. Add a compact Launcher → Identities tab, styled like a wallet section, where users can copy exact build/module identity for their own reports.

## Scope
- Remove persistent candidate strip from `index.html`.
- Remove persistent candidate strip from `pixel-art-studio.html`.
- Add a lazy-loaded Identities tab to `launcher.html` with concise cards and copy action.
- Store build and candidate identity in `build-info.json`; public entries are shown only when `liveDeploymentVerified: true`.
- Keep candidate, machine QA, human QA and owner-approval status inside the tab, not as permanent page chrome.
- Preserve calibration behavior, game runtime, Wallet, protected HUD and Studio tools.

## Baseline and recovery
- Source repository: `mobinabinshun-beep/mobinabinshun-beep`.
- Pre-change source ref: `b4ab34d6801a970a50c1abded2c77f71987b9c9c`.
- Pre-change recovery ref: `backup/pre-launcher-identity-tab-2026-11-29`.
- Implementation branch: `feat/launcher-identity-wallet-tab-2026-11-29`.
- Source-only pre-change snapshot: [Archive snapshot](https://github.com/mobinabinshun-beep/N.U-Game-Studio-Archive/tree/main/03-PROJECT-ARCHIVES/LAUNCHER-IDENTITY-TAB-PRECHANGE-2026-11-29).
- Snapshot limitation: live deployment identity was not independently retrievable; snapshot is marked SOURCE-ONLY / PARTIAL RUNTIME BASELINE, not a complete live runtime capture.

## Identity semantics
- Public identity list is empty until exact live deployment and build identity are independently verified.
- Current package source identity and the Fading + Color-Mixing Brush candidate remain copyable under Current candidates.
- Brush candidate SHA: `2b80544b35e2be4145c6b696521859fcc46399d6`.
- Machine QA: PASS, 10/10 jobs, run [46232246972](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46232246972).
- Human QA: PENDING. Owner approval: PENDING. Live deployment: UNVERIFIED.
- Feature-introduction commit remains `UNKNOWN_NOT_INFERRED`; do not infer it from the build anchor.

## Implementation candidate
- Pull request: [#252](https://github.com/mobinabinshun-beep/mobinabinshun-beep/pull/252).
- Code candidate SHA: `bdb2d3d43f84614c13ae1dcbde3f19b1ba649dec`.
- Launcher manifest: `0.1.1-preview`.
- Launcher identity: `NU-LAUNCHER-IDENTITY-TAB-2026-11-29`.
- Machine validation: 10/10 workflows passed; pre-transfer gate and desktop/mobile identity browser smoke passed in run [46247995551](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46247995551).
- Human QA and owner approval remain pending. Public Live-Pack transfer/deployment remains unverified and was not performed.

## Verification
- Required: `node --check nu-launcher.js`.
- Required: `node --test tests/nu-launcher-identities.test.js tests/nu-studio-advanced-tools.test.js tests/nu-launcher-background.test.js`.
- Required: full `node --test tests/*.test.js` and browser smoke through the pre-transfer machine gate.
- Deployment is not claimed until the candidate is transferred to the canonical Live-Pack, the public URL/build identity is checked, and post-deploy smoke is recorded.

## Post-merge status
- Source PR [#252](https://github.com/mobinabinshun-beep/mobinabinshun-beep/pull/252) merged as `eadcb82ef0c414c5290389daf8e5e34b85a31ef1`.
- Pre-release candidate recovery ref: `backup/pre-release-launcher-identity-tab-2026-11-29` at the exact tested source candidate `df8cc03cd1e8a875aec18d9d8d7ea785965e6546`; read-back of `launcher.html` matches the candidate blob.
- Pre-change recovery ref remains `backup/pre-launcher-identity-tab-2026-11-29`; archived source snapshot file hashes were verified by read-back.
- The PR candidate's 10 workflow checks passed, including the pre-transfer Node regression suite and Chromium desktop/mobile Launcher identity browser smoke.
- The canonical `Live-Pack` was not modified or deployed. Its current `launcher.html`, `index.html` and Studio page still match the pre-change pack. The public live build could not be independently fetched, so a complete live-runtime baseline and live deployment verification remain unavailable.
- Result: source implementation merged; public deployment remains `UNVERIFIED / NOT DEPLOYED`. Do not represent the live website as updated until the canonical pack is transferred and the deployed build is verified.

## Owner live retest follow-up — 2026-12-12

### Owner finding

The owner directly reported that Launcher → Identities does not identify the pack currently running. This is separate from the Home Gate Pack passport disclosure and separate from Launcher Gateway navigation. Tracking issue: [#329](https://github.com/mobinabinshun-beep/mobinabinshun-beep/issues/329), parent #187.

### Pre-change runtime source — unchanged

Current `nu-launcher.js` already contains a runtime identity resolver. It loads the Product build identity, then fetches the generated root pack registry and the per-pack passport, selects Main/Emergency from the current path, and refuses to show a verified current identity unless the exact pack commit matches:

```javascript
const [packResponse,passportResponse]=await Promise.all([
 fetch("../pack-registry.json?identity="+Date.now(),{cache:"no-store"}),
 fetch("./pack-passport.json?identity="+Date.now(),{cache:"no-store"})
]);
if(!packResponse.ok||!passportResponse.ok)throw new Error("active pack identity unavailable");
const [packRegistry,passport]=await Promise.all([packResponse.json(),passportResponse.json()]);
const emergency=window.location.pathname.indexOf("/emergency/")!==-1;
const pack=packRegistry.packs&&packRegistry.packs[emergency?"emergency":"main"];
if(!pack||!passport.packCommit||pack.packCommit!==passport.packCommit)throw new Error("pack passport mismatch");
const runtimeIdentity={
 id:pack.id,title:pack.name+" · current runtime",product:"N.U Interactive World",
 version:pack.version||"UNKNOWN",buildSha:passport.packCommit,packCommit:passport.packCommit,
 productSourceSha:passport.productSourceSha||packRegistry.productSourceSha||"UNKNOWN",
 sourceRepository:pack.repository,sourceCommitUrl:"https://github.com/"+pack.repository+"/commit/"+passport.packCommit,
 displayStatus:emergency?"EMERGENCY TEST PACK · RUNNING":"MAIN LIVE-PACK · RUNNING",
 machineQaStatus:pack.machineQaStatus||"UNKNOWN",humanQaStatus:pack.humanQaStatus||"PENDING",
 ownerApprovalStatus:pack.ownerApprovalStatus||"PENDING",deploymentStatus:pack.releaseStatus||"QA ONLY · NOT PRODUCTION"
};
runtimeHost.appendChild(createIdentityCard(runtimeIdentity));runtimeEmpty.hidden=true;
```

On mismatch/fetch failure, the code intentionally shows a neutral unverified message rather than inferring a pack identity. No `nu-launcher.js` runtime code was changed in this follow-up.

### Pre-change test gap — archived

- `nu-launcher.js` baseline blob: `7862fba63c356a3c3c6fbf746cb1bfa923d540bc`.
- `tests/nu-launcher-identities-browser-smoke.py` baseline blob: `b6f90de7ee870e63ab6ac2a9aa074c3dc2274336`. It opened Product-root `/launcher.html` and tested candidate cards/copy; it did not test a generated Main/Emergency current-runtime passport.
- `tests/dual_pack_hub_browser_smoke.py` baseline blob: `77d9f7d513483e1d06d20515cdcc512b7b2c36d6`. It tested Home passport disclosure and Gate Pack switching but did not visit either pack's Launcher → Identities tab.
- The dual-pack builder generates `/pack-registry.json` and separate `/main/pack-passport.json` and `/emergency/pack-passport.json`; these are deployment artifacts and are not present in the Product source tree.

### Focused browser-test correction

The dual-pack browser smoke now reads the exact Main/Emergency pins from `dual-pack-manifest.json` and asserts:
- Main Launcher → Identities renders a Current runtime card with `MAIN LIVE-PACK · RUNNING` and the exact Main pack SHA.
- Emergency Launcher → Identities renders a Current runtime card with `EMERGENCY TEST PACK · RUNNING` and the exact Emergency pack SHA.
- The unverified/empty message is hidden only after a matching passport is verified.
- Main Launcher Gateway is visible and exposes exactly Profile → Menu → Home; Profile, Menu and Home routes remain inside Main.
- Emergency Launcher Gateway is independently checked in its own frame and its Profile/Menu routes remain inside Emergency.

Core test helper:

```python
async def assert_runtime_identity(scope, expected_status, expected_sha, label):
    await scope.locator("#tab-identities").click()
    card=scope.locator("#runtime-identity-list .identity-card").first
    await card.wait_for(state="visible",timeout=20000)
    text=(await card.inner_text()).strip()
    if expected_status not in text:
        raise RuntimeError(f"{label} Launcher Identity tab does not identify the active pack: {text}")
    if expected_sha not in text:
        raise RuntimeError(f"{label} Launcher Identity tab has the wrong pack SHA: {text}")
    if await scope.locator("#runtime-identity-empty").is_visible():
        raise RuntimeError(f"{label} Launcher reports that the active pack identity is unverified")
```

Exact assertions:
```python
await assert_runtime_identity(page,"MAIN LIVE-PACK · RUNNING",main_pack_sha,"Main")
await assert_runtime_identity(emergency_frame,"EMERGENCY TEST PACK · RUNNING",emergency_pack_sha,"Emergency")
```

- Test correction commit: `e7b495ebf49ba86018395b89c713da38cae8f43e`.
- Test file blob: `e713c16aa104933a8074b6910e70592b74c5b479`.
- Machine verification status: PENDING at record time. No live root cause or public fix is claimed until the built-site browser test passes and the candidate is deployed/owner-retested.

## Exact-source Product gate — 2026-12-12

- Product source candidate with the new built-dual-pack Identity assertions: `e7b495ebf49ba86018395b89c713da38cae8f43e`.
- Product pre-transfer machine gate: [run 49008643054](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49008643054) — SUCCESS.
- Runtime integrity and complete regression suite: SUCCESS.
- Chromium desktop/mobile Product-root smoke: SUCCESS, including the existing Launcher candidate identity/copy checks and Studio browser checks.
- Important distinction: this pre-transfer run serves the Product source root; it does not create the generated Main/Emergency pack registry/passports. The new Main/Emergency Current runtime assertions are in `tests/dual_pack_hub_browser_smoke.py`, which is executed by the canonical dual-pack deployment workflow after building the exact site.
- The built-dual-pack Current runtime identity smoke has not yet run because the deployment workflow is workflow_dispatch-only and no dispatch action is available in this connection.
- Exact expected pack pins for that built-site smoke: Main `5f735f1cc65be4a6eb11d0a3be54b6d586f7f3b5`; Emergency `13d7e2fff4f72b3796c97733a92ba1659d4101f1`.
- Tracking: [Issue #329](https://github.com/mobinabinshun-beep/mobinabinshun-beep/issues/329), parent #187.
- `nu-launcher.js` remains unchanged. No current runtime root cause or public fix is claimed. Status remains BUILT-DUAL-PACK-IDENTITY-SMOKE-PENDING / DEPLOYMENT-PENDING / HUMAN-QA-PENDING.
