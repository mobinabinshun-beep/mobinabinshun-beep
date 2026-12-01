# N.U L3 Main Route Authorization Guard

- Status: `IMPLEMENTED / NOT-YET-INTEGRATED-WITH-PROMOTION`
- Scope: read-only authorization guard for one exact Handoff ID and Product source SHA.
- Workflow: `.github/workflows/l3-main-route-authorization.yml`
- Validator: `scripts/l3/validate-main-route-authorization.js`
- Schema: `schemas/l3-main-route-authorization.schema.json`

## Purpose

The Main route must not be inferred from a successful CI run, a branch name, silence, or an automated agent's preference. This guard verifies an explicit owner-authored route decision before any later Main promotion controller may proceed.

## Owner decision record

Create or use one issue in `mobinabinshun-beep/Repository`. Its body must contain these exact lines:

```text
HANDOFF_ID=NUGS-HO-<unique-id>
SOURCE_SHA=<40-character Product commit SHA>
```

The owner-authored comment must contain:

```text
NUGS_MAIN_ROUTE_APPROVAL
HANDOFF_ID=NUGS-HO-<same-id>
SOURCE_SHA=<same-40-character-SHA>
ROUTE=MAIN
DECISION=APPROVED
```

The workflow validates:
- issue and comment IDs are positive integers and refer to the same issue;
- the comment author is `mobinabinshun-beep`;
- the issue body and comment bind the same Handoff ID and exact source SHA;
- the route is exactly `MAIN` and the decision is exactly `APPROVED`;
- the source SHA is the exact current Product default-branch HEAD.

A comment that is not authored by the owner, belongs to another issue, contains a conflicting route/decision, or refers to another SHA is rejected.

## Invocation

The reusable workflow accepts four inputs: `handoff_id`, `source_sha`, `route_issue_number`, and `route_comment_id`. It can be called by a future Main Orchestrator or dispatched directly for a read-only authorization check.

The guard has only `contents: read`. It does not write to Product, Archive, Live-Pack, Pages, Issues or Releases. It does not deploy, promote or create artifacts. Passing this guard is necessary but not sufficient for promotion.

## Current integration status

This is the first additive L3 code component. It is not yet wired into `promote-live-pack-candidate.yml`; therefore the existing promotion workflow remains a separate unresolved P0 integration gap. Do not treat this guard's existence as proof that the current promotion workflow enforces route authorization.
