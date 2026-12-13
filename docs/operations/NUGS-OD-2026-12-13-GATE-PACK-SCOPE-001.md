# NUGS Owner Directive — Gate Pack Scope, Admission Gate and Documentation Control

- **Record ID:** NUGS-OD-2026-12-13-GATE-PACK-SCOPE-001
- **Document ID:** NUGS-PROD-UI-GATE-PACK-001
- **Version:** 1.0.3
- **Date (UTC):** 2026-12-13
- **Subject:** Gate Pack visibility, Gateway separation, candidate admission, traceability and archive policy
- **Status:** CONTROLLING OWNER-DIRECTED CONTRACT; implementation tracked separately
- **Authority:** Consolidation of the owner-directed Gate Pack placement rule and the 2026-12-11 Gateway/Gate Pack distinction.
- **Applies to:** NUGS, Live-Pack, Emergency-Live-Pack, public delivery and all UI surfaces consuming these runtimes.
- **Supersedes:** Any older interpretation that treats Gateway as Gate Pack, mounts either control globally, or permits Gate Pack outside Home.
- **Change type:** Governance and implementation-control record. It does not claim that a runtime deployment has been completed.

## 1. Binding definitions

### 1.1 Gate Pack
Gate Pack is the inter-pack transition portal between Main (Live-Pack) and an admitted Emergency candidate. It is not a general navigation button, not the in-pack Gateway and not a persistent site-wide widget.

### 1.2 Gateway
Gateway is the in-pack navigation control. It provides only the owner-defined destinations Profile, List/Menu and Home within the currently selected pack. It never switches packs and is never displayed on Home.

### 1.3 Launcher
Launcher is an out-of-pack setup/utility surface. It is not a Gateway destination and must not mount Gate Pack. However, the Launcher explicitly requires Gateway as its navigation control for returning Home and moving to other sections. Gateway must remain mounted and functional on `launcher.html`; it is not Gate Pack.

## 2. Gate Pack placement contract

1. Gate Pack may be mounted only in the Home view of the currently selected pack context, after the entry/announcement sequence has completed.
2. Gate Pack must not be visible, mounted, initialized, focusable, executable or represented by a stale placeholder on gameplay, Profile, List/Menu, Launcher, Studio, Casino, utility pages, error pages or any other non-Home view.
3. On Home, it is eligible to appear only when a valid Emergency candidate has passed the required admission process and is explicitly marked as the active tester candidate.
4. Repository existence, a manifest file, a stale local-storage value, a cached service-worker response, a candidate branch, machine-QA PASS, or a demo candidate status is not admission.
5. If no eligible active candidate exists, the Gate Pack code path must remain uninitialized and no Gate Pack DOM node may be rendered.
6. Ordinary navigation, refresh, browser Back/Forward, Gateway actions and in-pack navigation must preserve the selected pack. Only an explicit Gate Pack hold gesture followed by a direction-appropriate confirmation may change packs.
7. Dismissal or decline restores the same pack and context. Gate Pack must not cover or obstruct the normal Home actions when inactive.
8. When a candidate is retired, Gate Pack becomes unavailable immediately. Candidate evidence, reports, manifests and history are retained; they are not deleted.

## 3. Candidate admission gate

A candidate moves through two separate quality gates. The implementation and automation workflow owns machine verification; human acceptance is the next stage and must not be used as a substitute for machine verification.

**Before entering the human test queue (machine gate):**
- manifest and source commit identity are verified against the exact candidate SHA;
- integrity/checksum and compatibility checks pass;
- static analysis, syntax/build, automated unit/integration checks and relevant regression/browser smoke checks pass;
- machine-QA results and evidence are recorded against that exact SHA;
- no unresolved machine blocker or known critical regression remains;
- the candidate is explicitly marked as an active tester candidate by the authorized candidate workflow.

**After machine PASS:**
- set separate statuses: MACHINE-PASSED and HUMAN-PENDING;
- enqueue the exact candidate SHA for human testing with its change summary, acceptance checklist, known limitations and report links;
- keep original reports open and linked; do not mark them fixed/closed merely because a patch or CI run exists;
- human testers validate the actual candidate and record HUMAN-APPROVED or HUMAN-REJECTED with evidence;
- production promotion remains a separate controlled step and requires the applicable owner authorization.

Human QA completion is not a prerequisite for entering the human test queue. It is the next gate after machine PASS. Machine PASS is evidence only for checks actually executed; it is not human acceptance or production approval.

A candidate marked MANUAL-DEMO-CANDIDATE, PENDING, NOT-APPROVED, UNVERIFIED or promotion.eligible=false is not an active tester candidate. No UI implementation may infer admission from repository presence.

## 3A. Mandatory machine-QA-to-human-queue workflow

1. Preserve each incoming human report verbatim and assign a stable report ID; link duplicate/similar reports without deleting their individual sources.
2. Reproduce against the exact public/candidate URL and SHA where possible. If reproduction data is missing, inspect the source and build a safe, scoped automated reproduction; record remaining environment limitations explicitly.
3. Map expected behavior to the controlling product contract and report history. Determine whether the defect is implementation, documentation, configuration, deployment, or environment.
4. Create a scoped patch with an allow-list and protected deny-list. Preserve a verified recovery point and keep the diff reviewable.
5. Run machine QA against the exact resulting SHA: syntax/static checks, build, targeted tests, cross-module regression, accessibility/viewport checks where relevant, and browser/runtime smoke checks where supported.
6. Record PASS/FAIL per check, tool/command, timestamp, tested SHA, artifacts and limitations. A green CI badge alone is not sufficient evidence.
7. On complete PASS, update the linked report to MACHINE-PASSED / HUMAN-PENDING and enqueue that exact SHA for human testing. If any required check fails, keep it MACHINE-FAILED, repair it and rerun the affected suite.
8. Human testing records its own result and evidence. A failed human retest reopens the defect and links a new correction cycle; it does not erase the machine result or prior history.
9. Only after human acceptance and required owner authorization may the change proceed to production promotion. Deployment verification is another distinct state.

No report is closed by code submission, PR creation, machine PASS, or deployment alone. Closure requires the project's explicit acceptance criteria and traceable evidence.

## 4. Runtime implementation finding and immediate correction

At the 2026-12-13 review:

- Live-Pack and Emergency-Live-Pack both contain the fixed-position `#nu-hex-gateway` navigation mount in their Home HTML files; that control is Gateway, not Gate Pack.
- `nu-hex-gateway.css` showed Gateway during `nu-game-active` and `nu-gateway-utility-active` states, which is the in-pack Gateway scope.
- Live-Pack `launcher.html` mounts the Gateway markup and scripts, and its body carries `nu-gateway-utility-active`. This is intentional and required: Launcher uses Gateway for return/navigation between sections. The Launcher-specific CSS visibility rule is also intentional. An initial remediation PR incorrectly removed these elements; that mistake was identified against the owner's clarification and reverted on the PR branch before merge. The correct scope fix must target Gate Pack on Home and must preserve Gateway on Launcher.
- The actual Gate Pack source is Product's `pack-hub/pack-gate.js` and `pack-hub/pack-gate.css`; `scripts/build_dual_pack_site.py` copies these into the generated Pages artifact and injects the Gate Pack mount/script only into the Main and Emergency `index.html` Home pages when the Product-side `dual-pack-manifest.json` marks the candidate `ACTIVE_TEST_CANDIDATE`. It does not inject Gate Pack into `launcher.html`.
- Gate Pack's runtime checks the generated registry for `ACTIVE_TEST_CANDIDATE`, matching candidate/current passports, machine-QA PASS and integrity PASS. It intentionally does not require Human QA to be complete before showing the portal: machine PASS hands the candidate to human testing, while `humanQaStatus=PENDING` remains visible as a separate state.
- The Product-side `dual-pack-manifest.json` currently records Main SHA `5f735f1cc65be4a6eb11d0a3be54b6d586f7f3b5`, Emergency SHA `13d7e2fff4f72b3796c97733a92ba1659d4101f1`, candidate status `ACTIVE_TEST_CANDIDATE`, and `humanQaStatus=PENDING`. Exact machine evidence was independently checked: Main run `49006389448` succeeded for its exact SHA; Emergency machine-QA run `49006661123` and integrity run `49006661114` succeeded for the exact Emergency SHA. Therefore Gate Pack appearing on Main Home is expected under the current QA-preview contract; this is not evidence of an accidental Gateway mount.
- The separate Emergency repository's `emergency-pack-manifest.json` says `MANUAL-DEMO-CANDIDATE` and `promotion.eligible=false`; that is its own candidate-workspace/publication state and must not be confused with the Product-side public QA candidate admission record. Emergency's own Pages deployment remains unauthorized.
- The dual-pack browser smoke source explicitly checks that Gate Pack is absent on Launcher and Studio, while Launcher Gateway exists with Profile, List/Menu and Home. The build helper `remove_gateway_from_launcher` is defined but is not called by the current builder; do not activate it.

### Incorrect change and correction record
- Live-Pack PR #10 was created from a mistaken interpretation and attempted to remove Gateway from Launcher.
- The branch was restored to match current `Live-Pack/main` exactly; compare result: `ahead_by=4`, `behind_by=0`, `files=[]` (no net diff).
- PR #10 is closed, unmerged and undeployed: https://github.com/mobinabinshun-beep/Live-Pack/pull/10
- The erroneous commits and corrective restore commits are preserved below as historical trace only. No runtime change from PR #10 was deployed.

## 5. Required regression tests before merge/release

- Home with no admitted candidate: no Gate Pack DOM, styles, listeners, focus target or executable code path.
- Home with a valid admitted candidate: Gate Pack appears only after the entry announcement/notice sequence.
- Gameplay, Profile, List/Menu, Launcher, Studio, Casino, Bag, Wallet, Inventory and all other non-Home routes: Gate Pack absent.
- Gateway absent on Home; Gateway present on Launcher and all owner-authorized in-pack views, with the three required destinations Profile, List/Menu and Home.
- Gateway destinations are exactly Profile, List/Menu and Home and never alter pack selection.
- Candidate retirement removes Gate Pack after navigation and refresh, including stale localStorage/service-worker states.
- Main and Emergency storage namespaces remain isolated; decline/confirm flows preserve the required context and reporting evidence.
- Run desktop and mobile browser smoke tests against the exact built SHA; record screenshots/video and test result IDs.
- Public deployment is not approved by a branch merge alone. Verify the public Pages URL and exact deployed source SHA.

## 6. Document precedence and change control

For Gate Pack and Gateway scope, apply this precedence:
1. This controlling owner directive, latest version in the Product documentation registry.
2. The 2026-12-11 owner clarification for detailed behavior not contradicted here.
3. Approved product specifications and implementation records.
4. Runtime code and README descriptions (implementation evidence, not authority to change the contract).
5. Older drafts, assistant summaries, comments and archived records (historical only).

Any proposed exception requires a new owner-directed, versioned record. Do not silently reinterpret, duplicate or locally override this contract. Every implementation PR must cite this Document ID and list the exact source SHA, test evidence, reviewer/owner decision and deployment SHA.

## 7. Traceability

| Item | Identifier / location |
|---|---|
| Controlling record | NUGS-OD-2026-12-13-GATE-PACK-SCOPE-001 |
| Document ID | NUGS-PROD-UI-GATE-PACK-001 |
| Prior owner clarification | docs/operations/OWNER-CONTRACT-GATE-PACK-DUAL-PRODUCTION-AND-NUGS-CREATION-LOOP-2026-12-11.md |
| Product dual-pack manifest | dual-pack-manifest.json |
| Gate Pack source | pack-hub/pack-gate.js; pack-hub/pack-gate.css |
| Dual-pack builder and browser regression | scripts/build_dual_pack_site.py; tests/dual_pack_hub_browser_smoke.py |
| Dual-pack publication workflow | .github/workflows/deploy-dual-live-pack-pages.yml |
| Emergency workspace manifest (separate lifecycle) | Emergency-Live-Pack/emergency-pack-manifest.json |
| Live runtime | mobinabinshun-beep/Live-Pack |
| Remediation branch | fix/gate-pack-scope-and-launcher-gateway-2026-12-13 |
| Initial mistaken commits | 2ebd073369d9525c00b1e1302e8fd75b538b8f42; 87256678d3fa80e698e1bc5f44c01c9a58b2bce0 |
| Corrective restore commits | b947b9c24f184547c2ed8fb8595cc88eab938158; fc34dd5fb6a3da2088796bcf635397338cde1740 |
| Current Product QA admission status observed | ACTIVE_TEST_CANDIDATE; exact Main/Emergency SHAs and machine-QA/integrity runs PASS; HUMAN-QA-PENDING; QA-only, not production release |
| Deployment status | NOT MERGED / NOT DEPLOYED / PUBLIC VERIFICATION PENDING |

## 8. Revision history

| Version | Date | Change | Status |
|---|---|---|---|
| 1.0.0 | 2026-12-13 | Initial consolidation; incorrectly excluded Gateway from Launcher. | Superseded |
| 1.0.1 | 2026-12-13 | Corrected Launcher contract: Gateway is required there; Gate Pack remains excluded. Recorded correction commits and regression expectations. | Superseded |
| 1.0.2 | 2026-12-13 | Separated machine QA from human acceptance; defined machine PASS → HUMAN-PENDING queue, evidence requirements and non-closure rule. | Superseded |
| 1.0.3 | 2026-12-13 | Corrected Gate Pack source/admission evidence; distinguished Product public QA candidate from Emergency workspace manifest; recorded exact machine runs and closed no-diff Launcher PR. | Controlling; docs PR pending |
