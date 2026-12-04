"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const {
  validateMainRouteAuthorization,
  verifyExactDefaultBranchHead,
  requireHandoffId,
  requireSourceSha,
  githubJson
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

const { resolveMainRouteManifest } = require("../scripts/l3/resolve-main-route-manifest.js");

test("resolves a SELF-bound Main route manifest to the exact workflow SHA", () => {
  const manifest = {
    schema_version: "1.0",
    handoff_id: "NUGS-HO-20261201-STUDIO-01",
    source_sha: "SELF",
    route: "MAIN",
    governance: {
      repository: "mobinabinshun-beep/Repository",
      issue_number: 82,
      comment_id: 7312345678,
      owner_login: "mobinabinshun-beep"
    },
    requested_action: "BUILD_AND_QA_HANDOFF"
  };
  const result = resolveMainRouteManifest({
    sourceSha,
    readFile: () => JSON.stringify(manifest)
  });
  assert.equal(result.source_sha, sourceSha);
  assert.equal(result.route, "MAIN");
  assert.equal(result.route_issue_number, 82);
});

test("rejects a manifest that points to another source SHA or another repository", () => {
  const base = {
    schema_version: "1.0",
    handoff_id: "NUGS-HO-20261201-STUDIO-01",
    source_sha: "0".repeat(40),
    route: "MAIN",
    governance: {
      repository: "mobinabinshun-beep/Repository",
      issue_number: 82,
      comment_id: 7312345678,
      owner_login: "mobinabinshun-beep"
    }
  };
  assert.throws(() => resolveMainRouteManifest({ sourceSha, readFile: () => JSON.stringify(base) }), /exact workflow_run SHA/);
  const wrongRepo = { ...base, source_sha: "SELF", governance: { ...base.governance, repository: "another/repo" } };
  assert.throws(() => resolveMainRouteManifest({ sourceSha, readFile: () => JSON.stringify(wrongRepo) }), /canonical Repository/);
});

test("rejects a manifest with an unknown property or non-MAIN route", () => {
  const base = {
    schema_version: "1.0",
    handoff_id: "NUGS-HO-20261201-STUDIO-01",
    source_sha: "SELF",
    route: "MAIN",
    governance: {
      repository: "mobinabinshun-beep/Repository",
      issue_number: 82,
      comment_id: 7312345678,
      owner_login: "mobinabinshun-beep"
    }
  };
  assert.throws(() => resolveMainRouteManifest({ sourceSha, readFile: () => JSON.stringify({ ...base, extra: true }) }), /unknown top-level/);
  assert.throws(() => resolveMainRouteManifest({ sourceSha, readFile: () => JSON.stringify({ ...base, route: "EMERGENCY" }) }), /exactly MAIN/);
});

test("inactive manifest template is structurally valid and uses SELF binding", () => {
  const templatePath = path.join(__dirname, "../.github/l3/main-route-approval.template.json");
  const template = JSON.parse(fs.readFileSync(templatePath, "utf8"));
  assert.equal(template.schema_version, "1.0");
  assert.equal(template.source_sha, "SELF");
  assert.equal(template.route, "MAIN");
  assert.equal(template.governance.repository, "mobinabinshun-beep/Repository");
});

test("promotion preserves independent-project naming authority as non-runtime metadata", () => {
  const promotionPath = path.join(__dirname, "../.github/workflows/promote-live-pack-candidate.yml");
  const promotion = fs.readFileSync(promotionPath, "utf8");
  assert.match(promotion, /PRODUCT-NAMING-AUTHORITY\.md/);
  assert.match(promotion, /N\.U-G\.S-NAMING\.md/);
});

test("current promotion workflow fails closed without an owner route manifest", () => {
  const promotionPath = path.join(__dirname, "../.github/workflows/promote-live-pack-candidate.yml");
  const promotion = fs.readFileSync(promotionPath, "utf8");
  assert.match(promotion, /main-route-approval\.json/);
  assert.match(promotion, /SKIP: no active Main route manifest/);
  assert.match(promotion, /route-authorization:/);
  assert.match(promotion, /needs\.route-authorization\.outputs\.verified == 'true'/);
  assert.match(promotion, /permissions:\s*\n\s+contents: read/);
  assert.match(promotion, /promote:\s*\n\s+needs: \[preflight, route-authorization\]/);
});

test("rejects a pull request thread as a governance route record", () => {
  const input = fixture();
  input.issue.pull_request = { url: "https://api.github.com/repos/mobinabinshun-beep/Repository/pulls/82" };
  assert.throws(() => validateMainRouteAuthorization(input), /not a pull request/);
});


test("requires a scoped credential before reading the private governance repository", async () => {
  await assert.rejects(
    githubJson("https://api.github.com/repos/mobinabinshun-beep/Repository/issues/82", {
      token: "",
      fetchImpl: async () => { throw new Error("fetch must not run without a token"); }
    }),
    /NUGS_REPOSITORY_ISSUES_READ_TOKEN is required/
  );
});

test("sends the scoped bearer token and parses authenticated governance API responses", async () => {
  let request;
  const result = await githubJson("https://api.github.com/repos/mobinabinshun-beep/Repository/issues/82", {
    token: "test-only-token",
    fetchImpl: async (url, options) => {
      request = { url, options };
      return { ok: true, json: async () => ({ number: 82 }) };
    }
  });
  assert.equal(result.number, 82);
  assert.equal(request.options.headers.Authorization, "Bearer test-only-token");
  assert.equal(request.options.headers.Accept, "application/vnd.github+json");
});

test("fails closed when the private governance API rejects the scoped credential", async () => {
  await assert.rejects(
    githubJson("https://api.github.com/repos/mobinabinshun-beep/Repository/issues/82", {
      token: "invalid-test-token",
      fetchImpl: async () => ({ ok: false, status: 404 })
    }),
    /GitHub API request failed \(404\)/
  );
});

test("reusable route workflow requires and forwards only the dedicated governance read token", () => {
  const workflowPath = path.join(__dirname, "../.github/workflows/l3-main-route-authorization.yml");
  const workflow = fs.readFileSync(workflowPath, "utf8");
  assert.match(workflow, /NUGS_REPOSITORY_ISSUES_READ_TOKEN:/);
  assert.match(workflow, /required: true/);
  assert.doesNotMatch(workflow, /NUGS_ARCHIVE_TOKEN/);
  const promotionPath = path.join(__dirname, "../.github/workflows/promote-live-pack-candidate.yml");
  const promotion = fs.readFileSync(promotionPath, "utf8");
  assert.match(promotion, /NUGS_REPOSITORY_ISSUES_READ_TOKEN: \$\{\{ secrets\.NUGS_REPOSITORY_ISSUES_READ_TOKEN \}\}/);
});


test("Archive and Repository Issues write credentials are separated in baseline and promotion workflows", () => {
  const baselinePath = path.join(__dirname, "../.github/workflows/capture-live-runtime-baseline.yml");
  const baseline = fs.readFileSync(baselinePath, "utf8");
  assert.match(baseline, /GH_TOKEN: \$\{\{ secrets\.NUGS_REPOSITORY_ISSUES_WRITE_TOKEN \}\}/);
  assert.match(baseline, /NUGS_ARCHIVE_TOKEN: \$\{\{ secrets\.NUGS_ARCHIVE_TOKEN \}\}/);
  const promotionPath = path.join(__dirname, "../.github/workflows/promote-live-pack-candidate.yml");
  const promotion = fs.readFileSync(promotionPath, "utf8");
  assert.match(promotion, /NUGS_ARCHIVE_TOKEN: Archive Contents read\/write/);
  assert.match(promotion, /NUGS_REPOSITORY_ISSUES_WRITE_TOKEN: Repository Issues write/);
  assert.match(promotion, /GH_TOKEN: \$\{\{ secrets\.NUGS_REPOSITORY_ISSUES_WRITE_TOKEN \}\}/);
  assert.equal(promotion.split(/\r?\n/).some(line => line.includes("NUGS_ARCHIVE_TOKEN:") && line.includes("Repository Issues write")), false);
});
