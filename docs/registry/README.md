# NUGS Documentation Registry

- **Registry ID:** NUGS-DOC-REGISTRY-001
- **Version:** 1.0.1
- **Last updated:** 2026-12-13 (UTC)
- **Owner:** N.U Game Studio / NUGS
- **Purpose:** Single index for controlling records, implementation evidence, revisions and archived documents.

## Current controlling records

| Document ID | Record ID | Title / subject | Version | Date | Status | Canonical path |
|---|---|---|---|---|---|---|
| NUGS-PROD-UI-GATE-PACK-001 | NUGS-OD-2026-12-13-GATE-PACK-SCOPE-001 | Gate Pack scope, candidate admission, Gateway separation | 1.0.3 | 2026-12-13 | Controlling; machine evidence verified; human QA pending | docs/operations/NUGS-OD-2026-12-13-GATE-PACK-SCOPE-001.md |
| NUGS-OWNER-CLARIFICATION-2026-12-11-GATE-PACK-AND-CREATION-LOOP | NUGS-OWNER-CLARIFICATION-2026-12-11-GATE-PACK-AND-CREATION-LOOP | Gateway, Gate Pack and dual production lines | Original | 2026-12-11 | Historical source; read with 2026-12-13 directive | docs/operations/OWNER-CONTRACT-GATE-PACK-DUAL-PRODUCTION-AND-NUGS-CREATION-LOOP-2026-12-11.md |

## Implementation and evidence register

| Evidence ID | Date | Subject | Repository / branch | Status |
|---|---|---|---|---|
| NUGS-IMPL-2026-12-13-GATE-PACK-001 | 2026-12-13 | Incorrect Launcher Gateway removal; restored to zero-diff and closed PR #10 | Live-Pack / PR #10 | CLOSED; unmerged; undeployed; no net diff |
| NUGS-QA-2026-12-13-DUAL-PACK-001 | 2026-12-13 | Exact Main/Emergency machine-QA and integrity evidence for Product QA candidate | dual-pack-manifest.json; Live-Pack; Emergency-Live-Pack | MACHINE-PASSED; HUMAN-PENDING |
| NUGS-GATE-2026-12-13-SCOPE-001 | 2026-12-13 | Gate Pack Home-only / Gateway Launcher regression contract | scripts/build_dual_pack_site.py; tests/dual_pack_hub_browser_smoke.py | Source checks present; exact public build verification tracked separately |
| NUGS-QA-2026-12-13-GATE-PACK-001 | 2026-12-13 | Required regression coverage for Gate Pack/Gateway scopes | Live-Pack | Pending execution |
| NUGS-DEPLOY-2026-12-13-GATE-PACK-001 | 2026-12-13 | Public deployment verification | Public Pages | Pending; no deployment claim |

## File naming and identity standard

Use:
`<record-type>-<YYYY-MM-DD>-<topic>-<sequence>.md`

Every controlled document must include:
- Document ID and Record ID (stable, never reused);
- version and UTC date;
- subject, owner/authority, scope and status;
- source records and related repository/path/commit identifiers;
- change summary and revision history;
- implementation status separately from approval and deployment status.

Suggested record types: OWNER-DIRECTIVE, POLICY, SPEC, ADR, IMPLEMENTATION, QA, INCIDENT, RELEASE, DEPLOYMENT, ARCHIVE-INDEX.

## Status vocabulary

- DRAFT — not authoritative.
- REVIEW — awaiting review.
- CONTROLLING — current approved rule/contract.
- IMPLEMENTATION-PENDING — contract exists; code work incomplete.
- SUBMITTED — branch or PR exists; not merged.
- MACHINE-PASSED — exact SHA passed the recorded automated/static/build/browser regression suite; evidence and test scope must be named.
- MACHINE-FAILED — one or more required machine checks failed; patch/retest required.
- HUMAN-PENDING — exact machine-passed candidate is in the human test queue; reports remain open.
- HUMAN-REJECTED — human retest failed; reopen correction cycle and preserve prior evidence.
- HUMAN-APPROVED — explicit human acceptance recorded for the exact candidate SHA.
- VERIFIED — exact stated checks passed; scope must be named (use MACHINE-PASSED or HUMAN-APPROVED when the gate matters).
- APPROVED — explicit owner/product approval exists.
- DEPLOYED — exact deployed SHA verified at the target URL.
- SUPERSEDED — replaced by a later record; retained for history.
- ARCHIVED — preserved as historical evidence; not active authority.

Never collapse machine QA, human QA, owner approval, merge and deployment into one status. Machine PASS is the handoff into HUMAN-PENDING, not closure or production approval.

## Archive policy

- Never overwrite or delete historical owner directives, QA reports, manifests, release records or test evidence merely because they are superseded.
- Add a supersession notice to the registry and link the replacement.
- Store archive indexes under `docs/archive/YYYY/`; retain original source path, record ID, version, date, reason for supersession, replacement ID and relevant commit.
- Preserve exact source commits and manifests for every candidate/release.
- A record is not archived merely because its subject is old; archive only when its lifecycle is closed or superseded.
- Archived records are evidence, not executable configuration and not current authority.

## Current Gate Pack decision

The Product-side `dual-pack-manifest.json` currently identifies an `ACTIVE_TEST_CANDIDATE` with exact Main/Emergency SHAs and successful machine-QA/integrity runs; `humanQaStatus=PENDING`. This is a QA-only candidate, so Gate Pack is expected on Main Home and must remain absent from Launcher and other non-Home pages. The separate Emergency repository manifest still describes its own workspace as `MANUAL-DEMO-CANDIDATE`; do not conflate that lifecycle with the Product-side public QA admission record. Machine PASS moves the exact candidate to HUMAN-PENDING; it does not close reports or authorize production release. The attempted Launcher Gateway removal PR #10 is closed, unmerged, undeployed and has no net diff; Gateway remains required on Launcher.
