# Dual-Pack Candidate — Archive, Rollback and Recovery Runbook

Date: 2026-12-13  
Scope: Product hub + canonical Main Live-Pack + Emergency-Live-Pack + existing GitHub Pages QA-preview URL.

## Purpose and deployment boundary

This runbook governs the single public candidate hub that presents both Main and Emergency. The two runtimes remain separately pinned and isolated; only one runtime is active per page navigation. This is a QA preview, not a production release. Human QA and owner acceptance remain separate and pending.

No new production branch is created. The existing Product PR and the existing Live-Pack `main` ref remain the promotion path. Rollback refs are recovery anchors, not additional production branches.

## Exact candidate identity

- Product candidate PR: #356.
- Main runtime is pinned by `dual-pack-manifest.json`; the current validated Main source at this revision is `b4805fa61c2e19f88a4c310b75a79f7cd9b670de`.
- Emergency runtime remains pinned by the same manifest; its source is `13d7e2fff4f72b3796c97733a92ba1659d4101f1`.
- Manifest pins and machine-run identifiers must be read from the exact candidate commit; never substitute a moving branch name for the recorded SHA during QA.

## Merge boundary and privacy exclusions

The current Main Live-Pack has newer runtime changes than the Product source. The candidate merges the reviewed, compatible parts rather than copying the whole Main tree blindly:

- Preserved from current Main: the canonical `assets/nu-world-background.svg` and its verified hashes, the corresponding background engine, compatible engine/graphics-core/graphics-analysis updates, and Main's existing game audio cues.
- Retained from Product: the privacy-approved Home, player UI, Studio page, Studio runtime, world stylesheet and graphics fallback contracts.
- Explicitly not imported from the current Main source: profile/photo file-upload controls and human-report export/download functions. Product regression contracts prohibit these until separately reviewed and approved.
- The candidate Main promotion will reconcile the Live-Pack runtime to this reviewed Product/Main combination. This is a deliberate policy boundary, not an accidental loss of files. The pre-promotion archive and backup ref are mandatory because the current Main tree contains additional, unapproved behavior.

The active background asset is pinned by both Git blob SHA-1 and SHA-256 in `NU-GENERATION-1-MANIFEST.json`; the dual-pack manifest pins the exact Main source commit. The candidate inventory is 66 exact allowlisted runtime files after the active SVG is included.

## Required archive checkpoints

1. **Pre-change public baseline:** preserve the existing Pages capture artifact and its workflow run record before any Pages write.
2. **Pre-promotion Live-Pack archive:** the Product promotion workflow archives the exact current Live-Pack tree before applying allowlisted changes. It creates a rollback backup ref and verifies the archive by checksum/read-back.
3. **Post-promotion Live-Pack archive:** after the write, archive the resulting exact tree, verify its checksum, restore it into a clean directory, and compare it byte-for-byte with the destination.
4. **Pre-deployment dual-pack archive:** before Pages is written, archive the exact Main source, Emergency source, and current Pages candidate output. Verify the archive and both source SHAs.
5. **Post-deployment Pages archive:** after Pages write, archive the deployed output and verify it by checksum/read-back against the served output.
6. **Evidence retention:** keep workflow logs, run IDs, uploaded QA artifacts, manifests, checksums and before/after source SHAs together. Private archive locations and private archive identifiers stay in the private Archive; do not copy them into public comments or this public runbook.

A checkpoint is not complete until both the archive and its read-back verification have succeeded.

## Promotion sequence

1. Validate the exact Product source SHA and pinned Main/Emergency SHAs.
2. Require the exact-head pre-transfer machine gate and all required regression checks to complete successfully.
3. Capture/verify the current public baseline.
4. Run the existing Product promotion workflow only. It must classify the runtime diff, apply the exact publication allowlist, create the pre-write archive/rollback ref, write to the existing Live-Pack `main`, and create the post-write archive.
5. Wait for exact-commit Live-Pack validation.
6. Dispatch the existing dual-pack Pages workflow with both exact pack SHAs and the exact Product source SHA.
7. Require pre-deployment archives, deployment, served identity read-back, and full browser smoke to pass.
8. Record the Main SHA, Emergency SHA, Product SHA, all workflow run IDs, archive verification status and machine results in the QA handoff log.
9. Keep `HUMAN-QA-PENDING` and `OWNER-APPROVAL-PENDING` unless those separate approvals are actually supplied.

## Rollback and recovery procedure

### A. Failure before Live-Pack write

- Do not retry promotion by changing refs manually.
- Preserve the failed run, logs and artifacts.
- Fix the candidate on the existing PR branch, rerun the exact-head gates, and re-check the pinned pack SHAs.
- No runtime restore is needed because the destination was not written.

### B. Failure after Live-Pack write but before Pages deployment

- Stop the sequence; do not dispatch Pages.
- Locate the pre-promotion archive and backup ref in the private Archive/Live-Pack recovery record for that exact run.
- Verify the archive checksum and read-back before restoring.
- Restore the prior Live-Pack tree using the recorded backup ref and an expected-current-SHA lease. Do not force-update a ref without first reading its current head and confirming the recovery target.
- Run the Live-Pack exact-commit validation, then verify the destination tree matches the archived bytes.
- Keep the post-promotion archive as forensic evidence; do not overwrite or delete it.

### C. Failure during or after Pages deployment

- Stop subsequent deployment attempts.
- Restore the previous Pages output from the pre-deployment archive only after checksum/read-back verification.
- If Main or Emergency source refs were also changed, restore each independently from its own exact archive/backup reference; never infer one pack's state from the other.
- Re-run the existing deployment workflow using the exact restored SHAs and verify the served registry/passports.
- Confirm the canonical entry, Main route, Emergency route, Launcher identity cards and no cross-pack save leakage.
- Preserve the failed post-deployment archive and all workflow evidence.

### D. Candidate code rollback

- Revert the exact Product merge commit (or the specific candidate commits) through the repository's normal reviewed revert path.
- Do not delete the candidate branch or archives as a substitute for a revert.
- Re-run the machine gate and archive/read-back checks for the restored state before declaring recovery complete.

## Recovery acceptance checklist

- [ ] Product source SHA and both pack SHAs are known and recorded.
- [ ] Pre-change baseline archive is present and readable.
- [ ] Pre-promotion archive checksum/read-back passed.
- [ ] Live-Pack backup ref target was verified before restore.
- [ ] Post-promotion archive checksum/read-back passed.
- [ ] Pre-deployment Main, Emergency and Pages archives checksum/read-back passed.
- [ ] Post-deployment Pages archive checksum/read-back passed.
- [ ] Restored runtime tree matches the selected archive byte-for-byte.
- [ ] Main and Emergency passport identities show the exact intended SHAs.
- [ ] Browser and runtime regression gates pass after recovery.
- [ ] Human QA and owner acceptance are recorded separately; machine PASS is not human approval.

## Security and reporting rules

- Never publish credentials, secret names/values, private archive paths, private archive IDs, or private checksums in public reports.
- Public handoff comments contain only public source SHAs, run IDs, status summaries and the QA-preview URL.
- Do not label the candidate ACCEPTED, HUMAN-PASS or RELEASED based only on automation.
- If any archive, checksum, read-back, or exact-SHA check fails, stop and report the exact failed gate.

## Execution record — 2026-12-14

- Product PR #356 was merged as Product commit `18ef6b90b103924103a2b1a265794df6d1d3ed66`; no new production branch was created.
- Exact source pre-transfer gate run `49113326459` passed, including runtime regression, Chromium desktop/mobile smoke, and six-viewport Gate Pack plus dual-pack Home/game browser QA. The public baseline capture/archive run `49113326420` also passed its archive read-back verification.
- Main was promoted to the existing Live-Pack `main` ref as `4c8cfd6dd6c22a5803cbd8165039cf8242cf6213`. The promotion workflow reports successful pre-write archive, rollback-ref creation/read-back, allowlisted copy, post-write archive, and destination-content regression gates.
- Live-Pack's canonical push-validation run `49113903853` passed on that exact SHA. A separate legacy `N.U foundation tests` run `49113903862` failed seven historical assertions (embedded sonification markers, previous background-layer assumptions, avatar editor controls, and older Studio/settings contracts). These are not the canonical push-validation workflow and must not be confused with its PASS; their compatibility remains an explicit follow-up, not a suppressed failure.
- The Product promotion waiter had selected the first push workflow for the SHA rather than the specifically named canonical validation workflow. It therefore observed the unrelated legacy foundation-test failure and skipped dual-pack Pages deployment. The waiter is being corrected to select only the exact named canonical validation workflow and exact Main SHA.
- Emergency remains independently pinned at `13d7e2fff4f72b3796c97733a92ba1659d4101f1`. The intended public tester experience is one QA hub URL with Main and Emergency destinations; the pack runtimes remain separately isolated and identity-verified, not flattened into one shared save/runtime namespace.
- At this record's creation, the dual-pack Pages pre-deployment archive, Pages write, served identity read-back and post-deployment archive are NOT YET VERIFIED. Do not mark the candidate as publicly deployed until the dual-pack workflow completes successfully.
- Human QA and owner approval remain PENDING. Machine PASS is not human acceptance.


### Follow-up after Main promotion

- Product manifest now pins Main to promoted Live-Pack commit `4c8cfd6dd6c22a5803cbd8165039cf8242cf6213` and records canonical Live-Pack validation run `49113903853`.
- The first promotion attempt's destination identity guard correctly refused to treat the pre-promotion Main SHA as the now-promoted Main source. The manifest pin refresh is therefore required before the one-hub deployment can be revalidated.
- This follow-up is documentation/manifest-only; it does not change the Live-Pack runtime payload. The exact new Product commit must pass the full pre-transfer machine gate before the deployment handoff is attempted again.
- The corrected promotion waiter now filters for the named canonical Live-Pack push-validation workflow, not an arbitrary workflow run for the same SHA.


### Live-Pack follow-up identity refresh

- After the first Product promotion, Live-Pack `main` advanced from `4c8cfd6dd6c22a5803cbd8165039cf8242cf6213` to `40d3befd62df4afe9c3f31bf1e16ccb5c7dec2f3` with the narrowly scoped commit `restore SVG-only world background policy` (the runtime keeps the SVG as the sole active background and quarantines legacy procedural layers).
- The current exact Main SHA `40d3befd62df4afe9c3f31bf1e16ccb5c7dec2f3` has canonical Live-Pack push validation run `49176888897` = PASS and foundation tests run `49176888845` = PASS. Its `build-info.json` still records Product source `18ef6b90b103924103a2b1a265794df6d1d3ed66`.
- Product manifest Main pin and `main.machineQaRunId` are refreshed to that exact SHA/run. The earlier failed geometry job was caused by the manifest pin lagging the moving Live-Pack `main` ref; all future QA and deployment inputs must use this exact pinned SHA, never the moving ref.
- This runtime follow-up is separately machine-validated; pre-deployment dual-pack archive, Pages deployment, served identity read-back and post-deployment archive are still required before declaring the single tester hub published.


### Execution record — promotion attempt 2 and fail-closed deployment

- Product PR #357 merged as `7b3a0480b8fd33a69b4b9fcd98a0b6ff13c6607c`. Its exact-source pre-transfer gate run `49179019293` passed; the six-viewport Gate Pack + dual-pack Home/game browser job passed. Public baseline capture/archive run `49179019321` passed.
- Product promotion run `49179309171` passed preflight, exact-source gates, pre-write archive, Product recovery ref, pre-promotion rollback ref, allowlisted Live-Pack write, post-write archive and destination regression gates. It promoted Main to `f8aad4797dda033dbbff953912a2e7dc34d55093`.
- The dual-pack workflow run `49179645904` failed closed at its exact Main pin guard: manifest `main.packCommit` still referred to `40d3befd62df4afe9c3f31bf1e16ccb5c7dec2f3`, while the promotion output was `f8aad4797dda033dbbff953912a2e7dc34d55093`. No pre-deployment Pages archive was created and no Pages deployment occurred.
- The promotion exposed a source/runtime drift: Product's `nu-graphics-runtime.js` was older than the SVG-only Main policy. The SVG-only policy has been restored to Live-Pack (current follow-up commit `c93b9eaf9b3d6355fc93548c975d28a1ee09e309`), and the foundation/browser tests are being aligned with the actual privacy-approved Product candidate rather than retired avatar/settings/sonification controls.
- Live-Pack QA PR #14 is the current validation path: https://github.com/mobinabinshun-beep/Live-Pack/pull/14. It keeps SVG-only behavior, updates stale foundation/browser smoke expectations, and does not create a production branch.
- Next required steps: complete PR #14 foundation and browser smoke; merge it; capture exact resulting Live-Pack main SHA and successful canonical validation run; sync the exact `nu-graphics-runtime.js` blob and Main SHA into Product via a QA PR; pass Product exact-source gates; merge; then let the existing promotion workflow no-op on runtime and dispatch the dual-pack hub. The dual-pack workflow must create/read back pre-deployment Main, Emergency and staged-site archives before Pages write, then verify served passports and create/read back the post-deployment archive.
- Human QA and owner approval remain PENDING. No public Pages deployment is claimed.


### SVG-only Main source synchronization

- Live-Pack PR #14 merged successfully as `4de7f2147d39d3eb273fa84c319baf1e6bb56d6c`. It restores the SVG-only background policy and aligns foundation/browser smoke tests with the current privacy-approved candidate scope.
- Exact Main commit `4de7f2147d39d3eb273fa84c319baf1e6bb56d6c` has canonical Live-Pack push-validation run `49181450243` = PASS. Foundation and browser smoke passed on PR head `72b5c12656e547c21cfe9e5d3d768833f11716ed`; post-merge foundation/browser workflow is also running.
- Product `nu-graphics-runtime.js` is synchronized byte-for-byte with the exact Live-Pack Main file. Manifest `main.packCommit` and `main.machineQaRunId` now pin the exact Main SHA/run. This removes the only runtime diff found by the prior promotion classifier.
- Product QA PR `qa/sync-svg-only-main-pin-2026-12-14` must pass exact-source pre-transfer and six-viewport browser QA before merge. The next promotion should therefore be a runtime no-op and may dispatch the dual-pack hub only after exact identity checks pass.
- No Pages deployment has yet succeeded. Pre-deployment archive, Pages write, served identity read-back and post-deployment archive remain required. Human QA remains PENDING.


### Full dual-pack browser smoke correction

- Product promotion run `49182779161` correctly detected no runtime diff after Product/Live-Pack SVG-only synchronization and dispatched dual-pack deployment run `49182815435`.
- Dual-pack build succeeded, but the local real-browser smoke stopped before any pre-deployment Pages archive or Pages write. Bubble Hunt did not reach `Round complete.` because the test sent `ArrowRight` and `Enter` for every target. `chooseGame()` already focuses the canvas and initializes the first keyboard target; each successful Enter advances the target. The extra ArrowRight skipped every other target. This is a browser-test sequencing defect, not evidence of a game runtime failure.
- QA PR `qa/fix-keyboard-smoke-sequencing-2026-12-14` changes the smoke to send Enter once per interaction and documents why. No game runtime or wallet/economy behavior is changed.
- Retry path after this PR merges: exact-source pre-transfer gate -> baseline capture -> promotion no-op -> dual-pack build + full browser smoke -> private pre-deployment archive/read-back -> Pages deploy -> served Main/Emergency identity read-back -> private post-deployment archive/read-back.
- Human QA remains PENDING. No Pages deployment occurred in run `49182815435`.


### Retry checkpoint after canceled default-branch gate

- Product merge commit `61c051136e5ae3d521f21c66fc362628073edb7f` contains the corrected Enter-only keyboard smoke sequence. PR-head pre-transfer gate run `49183311027` passed all three jobs, including runtime regression, desktop/mobile browser smoke and six-viewport dual-pack/game smoke. Geometry run `49183311025` also passed.
- The first default-branch push pre-transfer run `49183702297` was canceled before any job started; the independent baseline capture run `49183702315` completed. No promotion or Pages write was triggered by that canceled gate.
- This QA follow-up exists only to obtain a fresh default-branch exact-source gate event; it does not change runtime behavior. The subsequent promotion must still be a runtime no-op, and the dual-pack workflow must pass full browser smoke and pre/post archive read-back before Pages is changed.
