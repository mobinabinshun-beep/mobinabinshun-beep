# HISTORICAL RUNBOOK — SUPERSEDED 2026-12-14

> This file is retained as historical evidence only. None of its earlier operational instructions about separate Main/Emergency live packs, dual-pack selection, independent Emergency deployment, parallel branches, or manual Emergency development remain active.
>
> Current authority: `NUGS-SINGLE-LIVE-PACK-POLICY-fa.md` and `AGENTS.md`. Only `Live-Pack@main` is active and publicly deployed. Emergency has been emptied to a single non-runtime marker tree; all refs are consolidated. Do not restart or link the historical Emergency runtime. No Gate Pack, Pack Switcher, third pack, or parallel PR is permitted.
>
> The old URLs, commits, workflows and screenshots below are provenance records, not current deployment instructions.

---

# Live-Pack Main / Emergency — Team Handoff & Recovery Runbook
**Last updated:** 2026-12-03 (Europe/Tehran)  
**Status:** Source changes committed; deployment to canonical tester URL is NOT yet verified. Do not announce a successful release until the served build identity is checked.

## 1. Canonical tester entry point (do not change)
https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html#library-section

Testers must receive only this URL. Main and Emergency are intended to be selected inside this page; do not distribute separate pack links as the normal testing workflow.

## 2. Three-line operating model
- **Line 1 — ChatGPT project/control line:** maintains project protocols, documentation, decisions, acceptance criteria and coordination.
- **Line 2 — Emergency manual engineering line:** advances Emergency manually, without waiting for CI. Keep it a distinct, temporary Live-Pack; do not silently merge it into Main.
- **Line 3 — Main production automation line:** strict audits and automated promotion/deployment. It is currently blocked at the Archive credential hand-off; repair/re-engineer this pipeline without stopping Line 1 or Line 2.

Main and Emergency are separate live packs with related chained interfaces. The temporary Emergency pack is intended to merge into Main only through the defined Line 3 promotion after its identity, manifest, compatibility and acceptance checks pass.

## 3. Repositories and exact source commits
### Product Source
Repository: https://github.com/mobinabinshun-beep/mobinabinshun-beep  
Working branch: `Official-public-information-and-discovery-hub-for-N.U-(Niroo-Universe),-its-publishing-network,-projects,-publications-and-related-creative-works`  
Change commit: `4ea2cbb77ed200ff4235bd1a5e3537f5ef0c6233`  
Backup branch: `backup/pre-pack-switch-single-tester-url-2026-12-01`

Changes in that commit:
- `index.html`: Main/Emergency selector added in the existing Game Library; Emergency is loaded in an embedded iframe; return-to-selector action and session selection persistence added.
- `pixel-art-studio.html`: duplicate page-level Game Library link removed so the shared gateway owns navigation.

### Emergency Live-Pack
Repository: https://github.com/mobinabinshun-beep/Emergency-Live-Pack  
Branch: `main`  
Change commit: `bd77e89d628174eea6d491aa1717bc9ca4daac18`  
Backup branch: `backup/pre-studio-gateway-alignment-2026-12-01`

Changes:
- `pixel-art-studio.html`: duplicate Game Library link removed.
- `emergency-pack-manifest.json`: Studio blob SHA and byte count updated; pack version set to `EMERGENCY-SNAPSHOT-2026-12-01.2`.
- `.github/workflows/deploy-emergency-pages.yml`: push-to-main deployment trigger added. Actual Pages deployment success still requires verification.

## 4. What is known to have passed
The Product Source workflow checks reported PASS for:
- Runtime integrity / full regression
- Gateway regression
- Studio export regression
- Arcane Shield regression
- Graphics integrity
- Static validation
- Chromium desktop/mobile interaction smoke

The served-runtime baseline workflow captured runtime files/screenshots and packaged an artifact, but failed in the subsequent Archive clone step. The promotion workflow passed source identity, protected Fill fingerprint, nine-file allow-list and credential-presence checks, then failed at the same Archive clone operation.

## 5. Confirmed blocker — do not misdiagnose
GitHub Actions log reported:
`remote: Invalid username or token. Password authentication is not supported for Git operations.`

The affected credential is `NUGS_ARCHIVE_TOKEN` used by Product Source workflows to clone the private Archive repository. Presence of a secret is not proof that its value is valid or has access.

This is an Archive authentication / pipeline dependency failure, not evidence that the new UI code failed its regression checks.

## 6. Required team actions — in order
1. An authorized repository owner rotates/reissues `NUGS_ARCHIVE_TOKEN` with least-privilege read access to the private Archive repository (and any write access only if the workflow actually needs it). Update the secret in the Product Source repository Actions secrets. Never paste the token into Issues, commits, chat, logs or this document.
2. Re-run the served-runtime baseline workflow and promotion workflow for the exact Product Source commit `4ea2cbb77ed200ff4235bd1a5e3537f5ef0c6233`. Confirm the workflow uses this exact SHA, not a newer or older branch head.
3. Inspect the failed job logs and confirm Archive clone succeeds. Then confirm artifact creation and all downstream promotion jobs finish successfully.
4. Verify the canonical GitHub Pages site serves the intended new build. Compare a public build/version marker or fetched asset content to the expected source commit; do not infer deployment from a green workflow alone.
5. Verify the Emergency Pages deployment independently after the push-triggered workflow. Check its deployed manifest and Studio asset against the expected commit/blob.
6. Open the canonical tester URL in a clean browser session and test:
   - Main is the initial/default selection.
   - Emergency selection loads inside the same top-level page.
   - Refresh preserves the selected pack for the current browser session.
   - Return action restores Main/library selection.
   - No third/legacy demo page or duplicate navigation control confuses testers.
   - Pixel Art Studio gateway navigation works consistently from both packs.
   - Main and Emergency data/storage remain isolated; no unintended cross-pack writes.
7. Only after these checks, publish the unchanged canonical tester URL to testers and request evidence/results.

## 7. Manual fallback — keep work moving
If Line 3 remains blocked:
- Continue Emergency work on its own repository/branch under Line 2.
- Preserve a versioned manifest and record exact commit SHA, file SHA/blob IDs, file sizes and test evidence for every Emergency candidate.
- Do not overwrite Main with Emergency or represent an Emergency deployment as a Main merge.
- A maintainer may use a reviewed, auditable manual deployment path only if repository permissions and Pages configuration permit it. Record the exact source SHA and deployed build identity. Never bypass integrity checks by claiming them passed.
- Keep the tester entry URL stable; if the Main site cannot yet display the switcher because its Pages deployment is stale, state that explicitly rather than distributing a second URL.

## 8. Acceptance criteria for the requested tester experience
- Exactly one public tester entry URL.
- Both packs are selectable within its Game Library.
- Pack switching does not navigate testers to another top-level URL.
- Emergency is visibly labelled temporary/QA; Main remains canonical.
- No obsolete standalone demo link/page is presented as a third pack.
- Shared Gateway behaviour and Pixel Art Studio navigation are consistent across both packs.
- Deployment identity is verified from the served site, not inferred from source commits.

## 9. Recovery references
- Product Source backup: `backup/pre-pack-switch-single-tester-url-2026-12-01`
- Emergency backup: `backup/pre-studio-gateway-alignment-2026-12-01`
- Emergency tracking thread: https://github.com/mobinabinshun-beep/Emergency-Live-Pack/issues/2

## 10. Reporting format for the next team member
When continuing, report:
- repository + branch + exact commit SHA;
- workflow run URL and each job conclusion;
- whether Archive clone succeeded;
- deployed Pages URL and verified build identity;
- Main/Emergency switch test results;
- remaining blockers with log excerpt (redact credentials).

**Never report “deployed”, “live”, “merged” or “tester-ready” without the corresponding deployed-build evidence. Keep Line 1 and Line 2 operating while Line 3 is repaired.**
