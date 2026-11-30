# Product → Live-Pack Promotion Automation

- Change ID: `NU-LIVE-PACK-AUTO-PROMOTION-20261130`
- Parent issue: [Repository #76](https://github.com/mobinabinshun-beep/Repository/issues/76)
- Status: IMPLEMENTED ON ISOLATED BRANCH / PR VALIDATION PENDING / RUNTIME PROMOTION BLOCKED UNTIL BASELINE GATE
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
- Re-checks that the gate SHA is still the current Product default-branch HEAD.
- Runs the exact-SHA Studio 3×3 OS/browser machine matrix, Studio Export regression, Gateway regression, Graphics Preview and Arcane Shield/Mana gates before any runtime write.
- Checks the explicit six-file allow-list and rejects any other changed shared runtime blob.
- Verifies Fill-related source lines in `pixel-art-studio.html` and `nu-studio-pro-tools.js` are byte-identical to the current Live-Pack baseline.
- Archives the six Product candidate files and the complete current Live-Pack tree before creating backup refs or changing runtime files.
- Fetches the archived tarballs back, verifies SHA-256, and performs extraction/diff restore checks.
- Creates and reads back exact Product candidate and Live-Pack pre-promotion recovery refs.
- Updates only the six approved runtime paths in the one existing Live-Pack `main`.
- Stamps Product source SHA, pre-transfer gate run, previous Live-Pack SHA, canonical deployment URL and pending human/owner states into `build-info.json`.
- Archives and verifies the post-write Live-Pack tree.
- Runs destination-content full Node tests and Chromium Studio/Launcher smoke checks, waits for Live-Pack exact-commit validation, dispatches the Product Pages workflow with both exact SHAs, waits for successful deployment and served `build-info.json` identity, then records a demo-only `HUMAN-QA-PENDING` handoff in Repository Issue #76.

### Canonical deployment ownership

- Product workflow `.github/workflows/deploy-live-pack-pages.yml` now accepts `expected_live_pack_sha` and `expected_source_sha`, pins the clone to both identities, stages exactly the 63 runtime files, excludes the Live-Pack workflow and boundary document from the published artifact, and verifies the public URL and served source SHA.
- Live-Pack workflow `.github/workflows/continuous-pages-deploy.yml` is validation-only on push/PR/manual dispatch. It no longer publishes the competing `/Live-Pack/` Pages project.
- Live-Pack PR #3 merged as `fef2eccca1cb0cb39b1e8a26040326f5b3f17f43`; PR validation run [46329784723](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/46329784723) succeeded. The push validation for the merge commit is run [46330031645](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/46330031645); its result must be re-read before promotion.

## Exact runtime allow-list

Only these existing paths may be synchronized from Product into the Live-Pack root:

1. `index.html`
2. `launcher.html`
3. `nu-launcher.css`
4. `nu-launcher.js`
5. `pixel-art-studio.html`
6. `build-info.json` (rewritten by automation with the exact source/gate provenance)

All other shared runtime blobs must already match. Product-only files are not copied. Live-Pack `.github/workflows/continuous-pages-deploy.yml` and `N.U-GAME-STUDIO-REPOSITORY-BOUNDARY-fa.md` are preserved and excluded from the public Pages artifact.

## Required Product repository configuration

The workflow intentionally fails closed until these are configured:

- Secret `LIVE_PACK_WRITE_TOKEN`: fine-grained token with Contents read/write and Actions read on `mobinabinshun-beep/Live-Pack`.
- Secret `NUGS_ARCHIVE_TOKEN`: token with Contents read/write on `mobinabinshun-beep/N.U-Game-Studio-Archive` and Issues write on `mobinabinshun-beep/Repository`.
- Repository variable `NU_PUBLIC_DEMO_RUNTIME_BASELINE_VERIFIED=true`: may be set only after the current public demo's served HTML, referenced runtime assets, response/cache/build identity and browser capture have been captured, hashed, archived, fetched back and verified under the unified runtime-baseline protocol. The existing 2026-11-21 snapshot and 2026-11-23 artifact addendum are PARTIAL and do not satisfy this variable.

Missing secrets, missing baseline proof, branch protection, exact-SHA check failure or stale Live-Pack main stop promotion. No human-QA response or approval is awaited by this automation.

## Pre-write archive and recovery

- Pre-write operation record: [Issue #76 comment 7265375817](https://github.com/mobinabinshun-beep/Repository/issues/76#issuecomment-7265375817).
- Archive snapshot: [NU-PROMOTION-AUTOMATION-PREWRITE-20261130](https://github.com/mobinabinshun-beep/N.U-Game-Studio-Archive/tree/main/03-PROJECT-ARCHIVES/NIROO-UNIVERSE/2026/NU-PROMOTION-AUTOMATION-2026-11-30/PRE-WRITE).
- Archived exact source workflows: Product pre-transfer gate, Product Pages deploy workflow and Live-Pack continuous Pages workflow; all three were fetched back and matched.
- Archived absence addendum records the two new Product paths before their creation.
- This archive covers workflow configuration and pre-write source files only. It does not upgrade the public runtime baseline to COMPLETE and is not a claim that runtime promotion occurred.

## Machine and human status semantics

- Source gate and all cross-project checks must pass on the same exact Product SHA.
- The destination tree is checked at the exact new Live-Pack commit; destination runtime files are overlaid into the exact source test workspace and the full Node suite plus Chromium browser smoke are rerun.
- The public Product Pages workflow must succeed and the served `build-info.json` must report the exact Product source SHA.
- Only after these conditions does the automation post `DEPLOYMENT-VERIFIED / HUMAN-QA-PENDING` to Issue #76.
- No machine result implies human PASS, owner acceptance or release.

## Current known blockers

1. Current public served-runtime baseline is still PARTIAL / UNVERIFIED. Direct public HTTP retrieval did not succeed in the current execution environment.
2. Product repository secrets and the baseline verification variable cannot be read back through this GitHub connection; their presence is not assumed.
3. The automation is on an isolated Product branch pending PR checks/merge. No runtime transfer or deployment has been run by this change.
4. Perspective/Depth runtime controls and preview/commit/cancel workflow remain incomplete. Continue that work independently when its documented runtime baseline gate is satisfied; do not touch Fill.

## Change boundary

No Product runtime files, Live-Pack runtime files, Pages settings, Fill implementation, Gateway, classic HUD, Wallet, Library, gameplay input, global CSS or other games are changed by this automation implementation.
