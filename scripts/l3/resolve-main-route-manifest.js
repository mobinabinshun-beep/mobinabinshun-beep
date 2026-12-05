"use strict";

const fs = require("node:fs");

const DEFAULT_PATH = ".github/l3/main-route-approval.json";
const OWNER_LOGIN = "mobinabinshun-beep";
const GOVERNANCE_REPOSITORY = "mobinabinshun-beep/Repository";

function fail(message) {
  throw new Error(message);
}

function positiveInteger(value, name) {
  if (!Number.isSafeInteger(value) || value <= 0) fail(name + " must be a positive integer.");
  return value;
}

function resolveMainRouteManifest({ manifestPath = DEFAULT_PATH, sourceSha, readFile = file => fs.readFileSync(file, "utf8") }) {
  const sha = String(sourceSha ?? "").trim().toLowerCase();
  if (!/^[0-9a-f]{40}$/.test(sha)) fail("workflow_run source SHA must be a 40-character commit SHA.");

  let manifest;
  try {
    manifest = JSON.parse(readFile(manifestPath));
  } catch (error) {
    fail("Main route manifest is missing or invalid JSON: " + error.message);
  }

  if (!manifest || typeof manifest !== "object" || Array.isArray(manifest)) fail("Main route manifest must be a JSON object.");
  const allowedTop = new Set(["schema_version", "handoff_id", "source_sha", "route", "governance", "requested_action"]);
  if (Object.keys(manifest).some(key => !allowedTop.has(key))) fail("Main route manifest contains an unknown top-level property.");
  if (manifest.schema_version !== "1.0") fail("Unsupported Main route manifest schema_version.");
  if (typeof manifest.handoff_id !== "string" || !/^NUGS-HO-[A-Z0-9][A-Z0-9-]{5,63}$/.test(manifest.handoff_id)) {
    fail("Main route manifest handoff_id is invalid.");
  }
  if (manifest.source_sha !== "SELF" && manifest.source_sha !== sha) {
    fail("Main route manifest source_sha does not bind this exact workflow_run SHA.");
  }
  if (manifest.route !== "MAIN") fail("Main route manifest route must be exactly MAIN.");

  if (manifest.requested_action !== undefined && !["BUILD_AND_QA_HANDOFF", "MAIN_PROMOTION"].includes(manifest.requested_action)) {
    fail("Main route manifest requested_action is not supported.");
  }

  const governance = manifest.governance;
  if (!governance || typeof governance !== "object" || Array.isArray(governance)) fail("Main route manifest governance record is missing.");
  const allowedGovernance = new Set(["repository", "issue_number", "comment_id", "owner_login"]);
  if (Object.keys(governance).some(key => !allowedGovernance.has(key))) fail("Governance record contains an unknown property.");
  if (governance.repository !== GOVERNANCE_REPOSITORY) fail("Governance repository is not the canonical Repository.");
  if (governance.owner_login !== OWNER_LOGIN) fail("Governance owner_login is not the configured project owner.");
  const issueNumber = positiveInteger(governance.issue_number, "governance.issue_number");
  const commentId = positiveInteger(governance.comment_id, "governance.comment_id");

  return {
    handoff_id: manifest.handoff_id,
    source_sha: sha,
    route: "MAIN",
    route_issue_number: issueNumber,
    route_comment_id: commentId,
    owner_login: OWNER_LOGIN
  };
}

function main(env = process.env) {
  const result = resolveMainRouteManifest({
    manifestPath: env.MAIN_ROUTE_MANIFEST_PATH || DEFAULT_PATH,
    sourceSha: env.GATE_SHA
  });
  if (env.GITHUB_OUTPUT) {
    fs.appendFileSync(env.GITHUB_OUTPUT, [
      "handoff_id=" + result.handoff_id,
      "route_issue_number=" + result.route_issue_number,
      "route_comment_id=" + result.route_comment_id,
      ""
    ].join("\n"));
  }
  console.log(JSON.stringify(result));
  return result;
}

if (require.main === module) {
  try {
    main();
  } catch (error) {
    console.error("BLOCKED: " + error.message);
    process.exitCode = 1;
  }
}

module.exports = { resolveMainRouteManifest };
