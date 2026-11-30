# Product → Live-Pack Promotion Automation

- Change ID: `NU-LIVE-PACK-AUTO-PROMOTION-20261130`
- Parent issue: [Repository #76](https://github.com/mobinabinshun-beep/Repository/issues/76)
- Status: PROMOTION WORKFLOW MERGED / RUNTIME PROMOTION BLOCKED UNTIL REQUIRED SECRETS AND EXACT-SHA BASELINE
- Scope: one-way, exact-SHA promotion from the Product repository into the existing `mobinabinshun-beep/Live-Pack` `main`, followed by the existing Product Pages deployment workflow.
- This is demo-only delivery for `HUMAN-QA-PENDING`; it is not product release or owner acceptance.

## Authority and source records applied

- Issue #76 owns the current 2D re-engineering and machine-candidate handoff.
- Issue #68 remains the immutable raw human-QA findings/acceptance source. Historical `HUMAN-QA-FAILED / REOPEN-REVIEW` is not rewritten as a pass.
- `NU-FIX-STUDIO-FILL-BEHAVIOR-20261124` remains separately locked. The promotion source must be the Product default branch after a successful default-branch pre-transfer gate; the Fill PR branch is never eligible.
- Issue #67 HTML/CSS overlay export remains independent and deferred.
- The integrated workbench specification and Product Studio operational checklist remain the requirements/acceptance authorities.
- The Archive-first operation protocol remains mandatory. Human QA is downstream and is not a prerequisite to engineering or machine promotion.

## Current implementation

### Product workflow

`.github/workflows/promote-live-pack-candidate.yml`

- Trigger: successful completion of `N.U Live-Pack pre-transfer machine gate` on the Product default branch only.
- Waits for `.github/workflows/capture-live-runtime-baseline.yml` to complete successfully on the exact same Product SHA before any runtime write.
- Re-checks that the gate SHA is still the current Product default-branch HEAD.
- Runs the exact-SHA Studio 3×3 OS/browser machine matrix, Studio Export regression, Gateway regression, Graphics Preview and Arcane Shield/Mana gates before any runtime write.
- Checks the explicit nine-file allow-list and rejects any other changed shared runtime blob; if no allowed runtime blob differs, it records a NO-OP and skips credential checks, baseline wait, archive writes, promotion and deployment. Write credentials are checked only after a real allowed runtime diff is found.
- Verifies exact Fill-owned handler, tool branches, Fill tab/panel/settings bindings and optional `bucketFill` helper fingerprints across the Studio modules. A separate layout fingerprint requires existing `fit`/`pixelAt` functions and wrapper to remain unchanged; only Stage 5 `anchorScrollDelta`, `pixelAnchorScrollDelta`, and `pixelAnchorCorrection` pure helpers/exports may be added.
- Archives the nine Product candidate files and the complete current Live-Pack tree before creating backup refs or changing runtime files.
- Fetches the archived tarballs back, verifies SHA-256, and performs extraction/diff restore checks.
- Creates and reads back exact Product candidate and Live-Pack pre-promotion recovery refs.
- Updates only the nine approved runtime paths in the one existing Live-Pack `main`.
- Stamps Product source SHA, all six exact-SHA source-gate run IDs, destination-test run ID, previous Live-Pack SHA, canonical deployment URL and pending human/owner states into `build-info.json`. The build-info machine status is `SOURCE-GATES-PASS`; destination tests and deployment are only reported as PASS after their actual workflows complete.
- Archives and verifies the post-write Live-Pack tree.
- Runs destination-content full Node tests and Chromium Studio/Launcher smoke checks, waits for Live-Pack exact-commit validation, dispatches the Product Pages workflow with both exact SHAs, waits for successful deployment and served `build-info.json` identity, then records a demo-only `HUMAN-QA-PENDING` handoff in Repository Issue #76.

### Served-runtime baseline capture

`.github/workflows/capture-live-runtime-baseline.yml`

- Runs on default-branch pushes affecting runtime files or promotion/deployment workflow configuration.
- Uses a GitHub-hosted runner to fetch the existing canonical Pages URL; no user HAR is required.
- Clones the public Live-Pack inventory read-only, downloads every current runtime path (63 files), captures response headers for each path, verifies the root response matches `index.html`, and records the served `build-info.json` identity. No write token is needed for the public capture phase.
- Captures Chromium screenshots of the homepage and Pixel Art Studio and verifies that the served Studio page contains a canvas.
- Creates per-file SHA-256 inventory and a complete tar snapshot; uploads the snapshot as a 90-day GitHub Actions artifact before attempting the independent N.U-Game-Studio-Archive push. With the Archive token present, it also fetches the archive back, verifies SHA-256 and performs an extraction/diff restore check. If the token is missing, the workflow still fails and promotion remains blocked, but the public capture artifact is retained.
- Posts the exact snapshot identity and archive evidence to Repository Issue #76. If the canonical URL, any runtime file, browser capture or Archive read-back fails, the workflow fails and promotion remains blocked.

### Canonical deployment ownership

- Product workflow `.github/workflows/deploy-live-pack-pages.yml` now accepts `expected_live_pack_sha` and `expected_source_sha`, pins the clone to both identities, stages exactly the 63 runtime files, excludes the Live-Pack workflow and boundary document from the published artifact, and verifies the public URL and served source SHA.
- Live-Pack workflow `.github/workflows/continuous-pages-deploy.yml` is validation-only on push/PR/manual dispatch. It no longer publishes the competing `/Live-Pack/` Pages project.
- Live-Pack PR #3 merged as `fef2eccca1cb0cb39b1e8a26040326f5b3f17f43`; PR validation run [46329784723](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/46329784723) succeeded. The push validation for the merge commit is run [46330031645](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/46330031645); its result was re-read as SUCCESS on the exact merge SHA.

## Exact runtime allow-list

Only these existing paths may be synchronized from Product into the Live-Pack root:

1. `index.html`
2. `launcher.html`
3. `nu-launcher.css`
4. `nu-launcher.js`
5. `pixel-art-studio.html`
6. `nu-pixel-art-studio.js` (Studio interaction module; Stage 8 scope)
7. `nu-studio-pro-tools.js` (geometry/project helper module; Stage 8 scope)
8. `nu-studio-layout.js` (Stage 5 pure viewport helpers only)
9. `build-info.json` (rewritten by automation with the exact source/gate provenance)

No other shared runtime blob may differ. The Fill-owned handler, Fill branches, Fill panel/button/settings bindings and optional `bucketFill` helper are fingerprinted and must remain byte-identical between Product and Live-Pack. This allows Perspective/Depth changes in the same Studio modules without opening the Fill correction lock.

All other shared runtime blobs must already match. Product-only files are not copied. The Stage 5 layout exception is limited to the three named pure helpers; it does not authorize controller or shared-layout refactors. Live-Pack `.github/workflows/continuous-pages-deploy.yml` and `N.U-GAME-STUDIO-REPOSITORY-BOUNDARY-fa.md` are preserved and excluded from the public Pages artifact.

## Required Product repository configuration

The workflow intentionally fails closed until these are configured:

- Secret `LIVE_PACK_WRITE_TOKEN`: fine-grained token with Contents read/write and Actions read on `mobinabinshun-beep/Live-Pack`.
- Secret `NUGS_ARCHIVE_TOKEN`: token with Contents read/write on `mobinabinshun-beep/N.U-Game-Studio-Archive` and Issues write on `mobinabinshun-beep/Repository`.
- The baseline workflow above must complete successfully on the exact Product source SHA. Its successful run is the machine-readable baseline gate; no manually asserted repository variable can bypass it.

Missing write secrets, missing independent Archive proof, branch protection, exact-SHA check failure or stale Live-Pack main stop promotion. No human-QA response or approval is awaited by this automation.

## Pre-write archive and recovery

- Pre-write operation record: [Issue #76 comment 7265375817](https://github.com/mobinabinshun-beep/Repository/issues/76#issuecomment-7265375817).
- Archive snapshot: [NU-PROMOTION-AUTOMATION-PREWRITE-20261130](https://github.com/mobinabinshun-beep/N.U-Game-Studio-Archive/tree/main/03-PROJECT-ARCHIVES/NIROO-UNIVERSE/2026/NU-PROMOTION-AUTOMATION-2026-11-30/PRE-WRITE).
- Archived exact source workflows: Product pre-transfer gate, Product Pages deploy workflow and Live-Pack continuous Pages workflow; all three were fetched back and matched.
- Archived absence addenda record all three new Product paths (promotion workflow, baseline capture workflow and change record) before their creation.
- This archive covers workflow configuration and pre-write source files only. It does not upgrade the public runtime baseline to COMPLETE and is not a claim that runtime promotion occurred.

## Machine and human status semantics

- Source gate and all cross-project checks must pass on the same exact Product SHA.
- The destination tree is checked at the exact new Live-Pack commit; destination runtime files are overlaid into the exact source test workspace and the full Node suite plus Chromium browser smoke are rerun. The promotion run ID and the Live-Pack exact-commit validation run are recorded separately from the source-gate IDs.
- The public Product Pages workflow requires both exact SHAs, `SOURCE-GATES-PASS`, the six source-gate run IDs, pending human/owner states and promotion provenance; it must succeed and the served `build-info.json` must report the exact Product source SHA.
- Only after these conditions does the automation post `DEPLOYMENT-VERIFIED / HUMAN-QA-PENDING` to Issue #76.
- No machine result implies human PASS, owner acceptance or release.

## Current operational blocker

Post-merge execution on Product HEAD `edef58cc22111b3d1dcb79bfec18f669fa622059` confirmed both Product Actions secrets are empty. Baseline capture run [46332357626](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46332357626) failed at Archive checkout before any public HTTP capture. Promotion preflight run [46332446966](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46332446966) failed visibly and listed both missing secrets: `LIVE_PACK_WRITE_TOKEN` and `NUGS_ARCHIVE_TOKEN`. No runtime write or deployment occurred. PR #254 merged as `edef58cc...`; its fail-visible preflight and Stage 5 pure-layout allow-list are on default. PR #256 moved credential checks after no-op detection and added baseline artifact retention. PR #257 isolated the Archive clone path after the Product `archive/` collision. Run [46333239330](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46333239330) confirmed Archive is private; PR #258 moved its clone after public capture/artifact upload. The next run [46333704731](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46333704731) reached the HTTP loop but failed on unencoded asset paths containing spaces/parentheses. PR #259 URL-encodes each path and disables curl globbing. Until public capture, artifact upload and the independent Archive push/read-back succeed, the baseline gate remains incomplete and promotion remains blocked.

## Current known blockers

1. Public capture run `46334759677` on Product SHA `a8e70497...` fetched 63/63 runtime files, verified 80 local references, captured Chromium homepage and Studio (both HTTP 200, one canvas, zero page errors), created the tar and passed the runner-side restore diff. Artifact `15338983498` uploaded (ZIP SHA-256 `718e5693e2b93444404fee5f465b4bd350009ade98bbb9ffd153a65e59332ab0`), but read-back showed `upload-artifact@v4` omitted hidden `.nojekyll` files and the `/tmp` tar was not included. The private Archive clone then failed because `NUGS_ARCHIVE_TOKEN` is empty. PR #261 fixes artifact completeness; independent Archive read-back remains pending.
2. Promotion preflight run `46332446966` confirmed both `LIVE_PACK_WRITE_TOKEN` and `NUGS_ARCHIVE_TOKEN` are empty. Configure both with the permissions above.
3. Product HEAD `edef58cc...` passed pre-transfer runtime/regression and Chromium desktop/mobile (`46332357673`), Graphics Preview (`46332357630`), and Arcane Shield/Mana (`46332357612`). These source checks do not substitute for the missing public baseline.
4. Current Product main lacks Stage 7 project persistence and Stage 8 geometry helpers/tests. Those features exist only in the divergent Stage 7 candidate/PR #246, which also contains the locked Fill correction. After promotion and exact-SHA baseline capture, selectively port Stage 7 project persistence and Stage 8 geometry/UI; do not merge PR #246 wholesale.
5. Perspective/Depth runtime controls and preview/commit/cancel browser workflow remain incomplete. Continue without waiting for human QA, but preserve Fill fingerprints and the Stage 8 scope boundary.

## Change boundary

No Product runtime files, Live-Pack runtime files, Pages settings, Fill implementation, Gateway, classic HUD, Wallet, Library, gameplay input, global CSS or other games are changed by this automation implementation.

## 2026-11-30 — inline JavaScript false-positive in baseline reference scan

After PR #259 merged, baseline run [46334063426](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46334063426) successfully fetched all 63/63 runtime files, including the four SVG names containing spaces and parentheses. The next validation step failed because the case-insensitive CSS `url(...)` regex scanned inline JavaScript in `sim-pixel-demo.html` and interpreted the `blob` and `url` arguments of `URL.createObjectURL(blob)` / `URL.revokeObjectURL(url)` as local file references. This is a validator false positive; it is not evidence of missing runtime files.

Follow-up change is limited to the baseline workflow, its workflow-contract assertions and this change record:
- Keep scanning all HTML attributes (including external script `src` attributes).
- Remove `<script>...</script>` blocks only from the HTML copy passed to the CSS `url(...)` matcher; keep inline `<style>` blocks, style attributes and standalone CSS files in scope.
- Assert this scan order in the promotion workflow-contract job.
- No runtime, Live-Pack, Pages, Fill, candidate or QA state changes.

Pre-write record: Repository Issue #76 comment 7266031580; scope amendment 7266037973. Archive pre-write files are under `FOLLOW-UP-REFERENCE-SCAN-SCRIPTS/PRE-WRITE/`; each was fetched back and matched exactly. No baseline artifact or successful public runtime verification is claimed for run 46334063426.

## 2026-11-30 — exact-diff Stage 5 fingerprint regex correction

Promotion run [46333839773](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46333839773) passed exact source/destination identity checks but failed before the credential gate while normalizing the Stage 5 layout helper module. Python raised `re.PatternError: missing ), unterminated subpattern at position 37`. The workflow's three raw regex patterns for function discovery, export parsing and export normalization contained doubled backslashes and were not valid for their intended matches.

The follow-up in PR #260 corrects those three patterns to single regex escapes and adds a workflow-contract test that compiles and exercises the exact function/export patterns against representative source text. This is a workflow guard repair only; it does not modify `nu-studio-layout.js` or any runtime file, and it does not broaden the three-helper Stage 5 allowance.

Pre-write source copy: `FOLLOW-UP-REFERENCE-SCAN-SCRIPTS/PRE-WRITE/promote-live-pack-candidate.yml` (Product blob `09db9ccf4a6198d69c9cebf12237a1c8ea3cee9a`; Archive blob `07341085a2f34cb215eeb5dc8e8b859cce049c94`). Scope amendment: Repository Issue #76 comment 7266090317. CI evidence for the corrected workflow remains pending.

## 2026-11-30 — baseline artifact completeness and restorable archive

Baseline run [46334759677](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46334759677) reached a full public capture on Product SHA `a8e70497e9477f993c70abc77e8495bb36e247ce`: 63/63 runtime files fetched; 80 local references resolved; Chromium homepage and Studio both returned HTTP 200; Studio canvas count was 1; browser `pageErrors` was empty; root response matched `index.html`; the tar package was created and its runner-side extraction/diff restore check passed.

GitHub Actions artifact [15338983498](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46334759677/artifacts/15338983498) uploaded at 3,784,873 bytes with ZIP digest `718e5693e2b93444404fee5f465b4bd350009ade98bbb9ffd153a65e59332ab0`. Read-back identified two omissions caused by the upload action's default hidden-file behavior: `.nojekyll` and `headers/.nojekyll.headers`; the archive tar itself was also not included in the downloadable artifact. The runner-side capture and restore were successful, but the downloaded artifact is not a complete standalone recovery package.

PR #261 adds `include-hidden-files: true`, copies the already-verified tar into the artifact staging directory, and adds a SHA-256 sidecar. This does not alter runtime files. The independent private Archive step still fails closed because `NUGS_ARCHIVE_TOKEN` is not configured; therefore the full baseline gate remains `ARCHIVE-PENDING`, not complete.

Read-back build identity: served source commit `2b80544b35e2be4145c6b696521859fcc46399d6`; status `TEST CANDIDATE — NOT HUMAN-APPROVED`; Human QA `PENDING`; owner approval `PENDING`. The baseline capture is not a human QA result or release approval.

## 2026-11-30 — select the final Stage 5 module export

Promotion run [46334843108](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46334843108) passed Product/Live-Pack identity and Fill fingerprints, then failed at the Stage 5 layout fingerprint with `Unauthorized layout export change`. Product and Live-Pack `nu-studio-layout.js` are byte-identical and both export `{fit,pixelAt}`. The workflow had selected the first `return {...}` in the module, which belongs to `fit()`'s fallback return object, not the final module export; its broad normalization also replaced every return object.

The correction selects the final return-object match, validates its export keys, removes only the three authorized Stage 5 helper blocks, and normalizes only the final export span. A workflow-contract regression uses an inner `{scale,width}` return plus final `{fit,pixelAt}` export to prove the selector preserves the inner return and selects the final export. No runtime layout file or Fill fragment is changed.

Pre-write exact source copies are archived under `FOLLOW-UP-LAYOUT-EXPORT-SELECTOR/PRE-WRITE-BASE-17f53ca/`; operation record: Repository Issue #76 comments 7266195838 and 7266205343. This is a workflow fingerprint correction only; promotion remains blocked by write credentials and the independent baseline Archive gate.
