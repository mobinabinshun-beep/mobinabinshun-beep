"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const {
  validateMainRouteAuthorization,
  verifyExactDefaultBranchHead,
  requireHandoffId,
  requireSourceSha
} = require("../scripts/l3/validate-main-route-authorization.js");

const handoffId = "NUGS-HO-20261201-STUDIO-01";
const sourceSha = "4ea2cbb77ed200ff4235bd1a5e3537f5ef0c6233";
const issueNumber = 82;
const commentId = 7312345678;

function fixture() {
  return {
    handoffId,
    sourceSha,
    issueNumber,
    commentId,
    issue: {
      number: issueNumber,
      body: [
        "Engineering handoff record.",
        `HANDOFF_ID=${handoffId}`,
        `SOURCE_SHA=${sourceSha}`
      ].join("\n")
    },
    comment: {
      id: commentId,
      issue_url: `https://api.github.com/repos/mobinabinshun-beep/Repository/issues/${issueNumber}`,
      user: { login: "mobinabinshun-beep" },
      body: [
        "NUGS_MAIN_ROUTE_APPROVAL",
        `HANDOFF_ID=${handoffId}`,
        `SOURCE_SHA=${sourceSha}`,
        "ROUTE=MAIN",
        "DECISION=APPROVED"
      ].join("\n")
    }
  };
}

test("accepts an exact owner-authored MAIN route decision bound to Handoff ID and SHA", () => {
  const result = validateMainRouteAuthorization(fixture());
  assert.equal(result.status, "MAIN-ROUTE-AUTHORIZED");
  assert.equal(result.handoff_id, handoffId);
  assert.equal(result.source_sha, sourceSha);
  assert.equal(result.decision_actor, "mobinabinshun-beep");
});

test("rejects a route comment authored by a non-owner", () => {
  const input = fixture();
  input.comment.user.login = "another-contributor";
  assert.throws(() => validateMainRouteAuthorization(input), /project owner/);
});

test("rejects a route decision bound to a different source SHA", () => {
  const input = fixture();
  input.comment.body = input.comment.body.replace(sourceSha, "0".repeat(40));
  assert.throws(() => validateMainRouteAuthorization(input), /exact source SHA/);
});

test("rejects a route decision bound to a different Handoff ID", () => {
  const input = fixture();
  input.comment.body = input.comment.body.replace(handoffId, "NUGS-HO-20261201-OTHER-01");
  assert.throws(() => validateMainRouteAuthorization(input), /Handoff ID/);
});

test("rejects a comment that belongs to another issue", () => {
  const input = fixture();
  input.comment.issue_url = "https://api.github.com/repos/mobinabinshun-beep/Repository/issues/81";
  assert.throws(() => validateMainRouteAuthorization(input), /does not belong/);
});

test("rejects missing approval markers and conflicting routes", () => {
  const missing = fixture();
  missing.comment.body = missing.comment.body.replace("DECISION=APPROVED", "DECISION=PENDING");
  assert.throws(() => validateMainRouteAuthorization(missing), /DECISION=APPROVED/);

  const conflict = fixture();
  conflict.comment.body += "\nROUTE=EMERGENCY";
  assert.throws(() => validateMainRouteAuthorization(conflict), /Conflicting route/);
});

test("rejects malformed Handoff IDs and source SHAs", () => {
  assert.throws(() => requireHandoffId("random-id"), /NUGS-HO-/);
  assert.throws(() => requireSourceSha("not-a-sha"), /40-character/);
});

test("requires the source SHA to be the exact current default-branch HEAD", () => {
  const result = verifyExactDefaultBranchHead({
    sourceSha,
    defaultBranch: "main",
    gitExec: () => sourceSha
  });
  assert.equal(result.source_sha, sourceSha);
  assert.equal(result.default_branch, "main");

  assert.throws(() => verifyExactDefaultBranchHead({
    sourceSha,
    defaultBranch: "main",
    gitExec: () => "0".repeat(40)
  }), /exact current Product default-branch HEAD/);
});

const fs = require("node:fs");
const path = require("node:path");

test("route authorization schema is strict and binds MAIN to the governance issue", () => {
  const schemaPath = path.join(__dirname, "../schemas/l3-main-route-authorization.schema.json");
  const schema = JSON.parse(fs.readFileSync(schemaPath, "utf8"));
  assert.equal(schema.additionalProperties, false);
  assert.deepEqual(schema.properties.route, { const: "MAIN" });
  assert.equal(schema.properties.governance.properties.repository.const, "mobinabinshun-beep/Repository");
  assert.equal(schema.properties.governance.properties.owner_login.const, "mobinabinshun-beep");
});

test("reusable route guard is manual/callable, read-only and pins its actions", () => {
  const workflowPath = path.join(__dirname, "../.github/workflows/l3-main-route-authorization.yml");
  const workflow = fs.readFileSync(workflowPath, "utf8");
  assert.match(workflow, /workflow_dispatch:/);
  assert.match(workflow, /workflow_call:/);
  assert.match(workflow, /permissions:\s*\n\s+contents: read/);
  assert.doesNotMatch(workflow, /workflow_run:/);
  assert.doesNotMatch(workflow, /contents: write|actions: write|pages: write/);
  assert.match(workflow, /actions\/checkout@11bd71901bbe5b1630ceea73d27597364c9af683/);
  assert.match(workflow, /actions\/setup-node@49933ea5288caeca8642d1e84afbd3f7d6820020/);
});

test("reports the exact mismatched binding for a route decision", () => {
  const wrongSha = fixture();
  wrongSha.comment.body = wrongSha.comment.body.replace(sourceSha, "0".repeat(40));
  assert.throws(() => validateMainRouteAuthorization(wrongSha), /exact source SHA/);

  const wrongHandoff = fixture();
  wrongHandoff.comment.body = wrongHandoff.comment.body.replace(handoffId, "NUGS-HO-20261201-OTHER-01");
  assert.throws(() => validateMainRouteAuthorization(wrongHandoff), /requested Handoff ID/);
});
