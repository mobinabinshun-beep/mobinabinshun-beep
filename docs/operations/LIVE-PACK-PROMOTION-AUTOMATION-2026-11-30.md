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
- The Archive-first operation protocol remains mandatory. N.U-Game-Studio-Archive is private: public HTTP capture must finish and its Actions artifact must upload before the workflow checks the Archive token and authenticated-clones the private repository. Human QA is downstream and is not a prerequisite to engineering or machine promotion.

## Current implementation

### Product workflow

`.github/workflows/promote-live-pack-candidate.yml`

- Trigger: successful completion of `N.U Live-Pack pre-transfer machine gate` on the Product default branch only.
- Waits for `.github/workflows/capture-live-runtime-baseline.yml` to complete successfully on the exact same Product SHA before any runtime write.
- Does not clone the private Archive during preflight or no-op detection. After a real allowed runtime diff, both write credentials and the exact-SHA baseline succeed, it authenticates and clones the private Archive for archive-first snapshots.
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
- Clones the public Live-Pack inventory read-only, downloads every current runtime path (63 files), captures response headers for each path, verifies the root response matches `index.html`, and records the served `build-info.json` identity. No Archive token is needed for the public capture phase; the private Archive is not cloned at this stage.
- Captures Chromium screenshots of the homepage and Pixel Art Studio and verifies that the served Studio page contains a canvas.
- Creates per-file SHA-256 inventory and a complete tar snapshot; uploads the snapshot as a 90-day GitHub Actions artifact before checking the Archive token. If the token is missing, the workflow fails after capture and retains the artifact. If present, it authenticated-clones the private Archive, commits the snapshot, fetches it back, verifies SHA-256 and performs an extraction/diff restore check.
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

Post-merge execution on Product HEAD `edef58cc22111b3d1dcb79bfec18f669fa622059` confirmed both Product Actions secrets are empty. Baseline capture run [46332357626](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46332357626) failed at Archive checkout before any public HTTP capture. Promotion preflight run [46332446966](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46332446966) failed visibly and listed both missing secrets: `LIVE_PACK_WRITE_TOKEN` and `NUGS_ARCHIVE_TOKEN`. No runtime write or deployment occurred. PR #254 merged as `edef58cc...`; its fail-visible preflight and Stage 5 pure-layout allow-list are on default. PR #256 changed public capture to run without write tokens and retain a workflow artifact before the independent Archive push; it also moved credential checks after no-op detection. Its first run [46332912716](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46332912716) then exposed a path collision: the Product repository already has a non-empty `archive/` directory, so the public Archive clone failed before HTTP capture. PR #257 first isolated the clone path; run `46333239330` then proved the Archive repository is private and anonymous clone fails before capture. The follow-up on PR #257 now defers authenticated Archive cloning until after the baseline artifact upload, and in promotion until after no-op detection, both write credentials and exact-SHA baseline success. Until the private Archive push/read-back succeeds, the baseline gate remains incomplete and promotion remains blocked.

## Current known blockers

1. Current public served-runtime baseline is still UNVERIFIED. Runs `46332357626`, `46332912716`, and `46333239330` failed before HTTP capture (missing token at initial checkout, Product `archive/` collision, then private Archive anonymous-clone denial). Updated PR #257 defers the authenticated private clone until after public capture/artifact upload; its updated workflow checks are pending.
2. Promotion preflight run `46332446966` confirmed both `LIVE_PACK_WRITE_TOKEN` and `NUGS_ARCHIVE_TOKEN` are empty. Configure both with the permissions above.
3. Product HEAD `edef58cc...` passed pre-transfer runtime/regression and Chromium desktop/mobile (`46332357673`), Graphics Preview (`46332357630`), and Arcane Shield/Mana (`46332357612`). These source checks do not substitute for the missing public baseline.
4. Current Product main lacks Stage 7 project persistence and Stage 8 geometry helpers/tests. Those features exist only in the divergent Stage 7 candidate/PR #246, which also contains the locked Fill correction. After promotion and exact-SHA baseline capture, selectively port Stage 7 project persistence and Stage 8 geometry/UI; do not merge PR #246 wholesale.
5. Perspective/Depth runtime controls and preview/commit/cancel browser workflow remain incomplete. Continue without waiting for human QA, but preserve Fill fingerprints and the Stage 8 scope boundary.

## Change boundary

No Product runtime files, Live-Pack runtime files, Pages settings, Fill implementation, Gateway, classic HUD, Wallet, Library, gameplay input, global CSS or other games are changed by this automation implementation.

## 2026-11-30 — private Archive access-order correction

The Archive repository visibility was re-read and confirmed **private**. The path-isolation patch alone was insufficient: anonymous clone failed at run [46333239330](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46333239330) before HTTP capture. The owner-directed correction is now scoped on PR #257:

- Baseline capture completes the public 63-file HTTP/header/browser capture, package hash/restore and 90-day Actions artifact upload before checking `NUGS_ARCHIVE_TOKEN`. Only then does it authenticated-clone the private Archive, commit, push, fetch back and verify the exact archive SHA/restore.
- Promotion performs public Live-Pack read-only inventory and no-op detection first. For a real allow-listed delta it requires both write secrets, waits for the successful exact-source baseline run, then authenticated-clones the private Archive before its existing pre-write archive and recovery steps.
- Workflow-contract checks assert this ordering and reject anonymous private-Archive clones.
- No runtime, Live-Pack, Pages, Fill or QA state is changed by this workflow-only correction.

Pre-write operation record: [Repository #76 comment 7265926603](https://github.com/mobinabinshun-beep/Repository/issues/76#issuecomment-7265926603). Exact prior workflow copies and source blob identities were read-back verified under `FOLLOW-UP-PUBLIC-CAPTURE-NOOP/ARCHIVE-PATH-FIX/POST-WRITE/`; the new operation snapshot is [PRE-WRITE.md](https://github.com/mobinabinshun-beep/N.U-Game-Studio-Archive/blob/main/03-PROJECT-ARCHIVES/NIROO-UNIVERSE/2026/NU-PROMOTION-AUTOMATION-2026-11-30/FOLLOW-UP-PRIVATE-ARCHIVE-ACCESS/PRE-WRITE.md), Archive commit `25c09c442f3363b5a48b749cfea560b4a4eb3040`, read-back blob `c12f68e921d7a7d39edf9fbacb65dd74b026ba89`.

Updated PR branch HEAD and machine checks will be recorded after GitHub Actions completes. Missing `NUGS_ARCHIVE_TOKEN` and `LIVE_PACK_WRITE_TOKEN` remain genuine external configuration blockers; no promotion or human QA handoff is claimed.
