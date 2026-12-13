# NUGS Documentation Registry

- **Registry ID:** NUGS-DOC-REGISTRY-001
- **Version:** 1.0.0
- **Last updated:** 2026-12-13 (UTC)
- **Owner:** N.U Game Studio / NUGS
- **Purpose:** Single index for controlling records, implementation evidence, revisions and archived documents.

## Current controlling records

| Document ID | Record ID | Title / subject | Version | Date | Status | Canonical path |
|---|---|---|---|---|---|---|
| NUGS-PROD-UI-GATE-PACK-001 | NUGS-OD-2026-12-13-GATE-PACK-SCOPE-001 | Gate Pack scope, candidate admission, Gateway separation | 1.0.0 | 2026-12-13 | Controlling; code PR pending | docs/operations/NUGS-OD-2026-12-13-GATE-PACK-SCOPE-001.md |
| NUGS-OWNER-CLARIFICATION-2026-12-11-GATE-PACK-AND-CREATION-LOOP | NUGS-OWNER-CLARIFICATION-2026-12-11-GATE-PACK-AND-CREATION-LOOP | Gateway, Gate Pack and dual production lines | Original | 2026-12-11 | Historical source; read with 2026-12-13 directive | docs/operations/OWNER-CONTRACT-GATE-PACK-DUAL-PRODUCTION-AND-NUGS-CREATION-LOOP-2026-12-11.md |

## Implementation and evidence register

| Evidence ID | Date | Subject | Repository / branch | Status |
|---|---|---|---|---|
| NUGS-IMPL-2026-12-13-GATE-PACK-001 | 2026-12-13 | Remove out-of-pack Gateway mount from Launcher | Live-Pack / fix/gate-pack-scope-and-launcher-gateway-2026-12-13 | Submitted branch; not merged |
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
- VERIFIED — exact stated checks passed; scope must be named.
- APPROVED — explicit owner/product approval exists.
- DEPLOYED — exact deployed SHA verified at the target URL.
- SUPERSEDED — replaced by a later record; retained for history.
- ARCHIVED — preserved as historical evidence; not active authority.

Never collapse machine QA, human QA, owner approval, merge and deployment into one status.

## Archive policy

- Never overwrite or delete historical owner directives, QA reports, manifests, release records or test evidence merely because they are superseded.
- Add a supersession notice to the registry and link the replacement.
- Store archive indexes under `docs/archive/YYYY/`; retain original source path, record ID, version, date, reason for supersession, replacement ID and relevant commit.
- Preserve exact source commits and manifests for every candidate/release.
- A record is not archived merely because its subject is old; archive only when its lifecycle is closed or superseded.
- Archived records are evidence, not executable configuration and not current authority.

## Current Gate Pack decision

The current Emergency manifest identifies a MANUAL-DEMO-CANDIDATE and `promotion.eligible=false`, with human QA and owner approval pending. Therefore no active tester candidate is admitted and Gate Pack must not render or initialize. The Gateway is a separate in-pack navigation control. The Launcher Gateway mount removal is submitted on a Live-Pack branch and remains unmerged/un-deployed until review and verification.
