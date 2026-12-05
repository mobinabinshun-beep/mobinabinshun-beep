# N.U L3 Main Route Authorization Guard

- Status: `IMPLEMENTED-IN-PR / PROMOTION-GUARD-INTEGRATION-PENDING-MERGE`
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

## Credential requirement for the private governance repository

The Repository is private, so the guard must not make anonymous REST requests. Configure the repository secret `NUGS_REPOSITORY_ISSUES_READ_TOKEN` as a dedicated read-only credential for the canonical Repository issue/comment endpoints. Prefer a short-lived GitHub App installation token with only the required Issues read permission. Do not reuse `NUGS_ARCHIVE_TOKEN`, `LIVE_PACK_WRITE_TOKEN`, or a token with Contents/Actions/Pages write access.

The reusable workflow declares this secret as required and the Product promotion workflow passes only that named secret. The validator fails closed if it is absent, sends it only in the HTTPS Authorization header, and never prints it. A 401/404/other non-success response blocks authorization. Secret provisioning is an operator/repository-administrator task and is not performed by this PR. Cross-repository Issue comments use a separate `NUGS_REPOSITORY_ISSUES_WRITE_TOKEN`; baseline capture and promotion must not use the Archive credential for Repository Issues writes. Keep the read token and write token separate, with only Issues read or Issues write respectively.

## Invocation

The reusable workflow accepts four inputs: `handoff_id`, `source_sha`, `route_issue_number`, and `route_comment_id`. It can be called by the promotion workflow or dispatched directly for a read-only authorization check.

## Active route manifest

The promotion workflow reads `.github/l3/main-route-approval.json` from the exact Product source SHA. The inactive template is `.github/l3/main-route-approval.template.json`. The manifest must include the Handoff ID, `route: MAIN`, the Repository issue number, the owner comment ID and owner login. `source_sha: SELF` binds the manifest to the exact commit that triggered the pre-transfer workflow; the owner issue body and comment must contain the actual 40-character SHA of that commit.

The operational sequence for one-command execution is: create/update the governance issue, commit the active manifest, read the resulting commit SHA, update the owner decision comment to bind that SHA, then let the pre-transfer gate and promotion workflow run. If the owner comment is not ready when the guard runs, the guard fails closed; rerun the gate only after the record is complete.

The promotion workflow now has a reusable route-authorization job dependency in this PR. Without the active manifest, preflight records `SKIP` and does not attempt promotion. With a manifest, promotion proceeds only when the owner comment is verified for the same Handoff ID and SHA.

The guard has only `contents: read`. It does not write to Product, Archive, Live-Pack, Pages, Issues or Releases. It does not deploy, promote or create artifacts. Passing this guard is necessary but not sufficient for promotion.

## Current integration status

This is the first additive L3 code component and the route guard has been wired into `promote-live-pack-candidate.yml` in draft PR #273. It is not active on the default branch until that PR is accepted and merged. The template is inactive and no real route approval manifest has been created. Do not treat the PR branch as an active production safeguard before merge.


## Authenticated-read hardening

The validator now authenticates both private Repository reads (governance issue and owner comment) with `NUGS_REPOSITORY_ISSUES_READ_TOKEN`. Tests cover missing credentials, authenticated success, rejected API responses and the reusable-workflow secret handoff. This does not resolve the separate Archive authentication failure or credential split in the promotion job.


## Archive and Issue credential separation

The baseline capture and promotion workflows now use `NUGS_REPOSITORY_ISSUES_WRITE_TOKEN` for Repository Issue 76 comments. `NUGS_ARCHIVE_TOKEN` remains dedicated to Archive Contents operations. Promotion preflight requires the Archive, Repository Issues write, and Live-Pack credentials independently. The operator must provision the new Issue-write secret with only the required Repository Issues write permission; this PR does not create or inspect secret values. Archive authentication still requires a separate successful clone/read-back test.
