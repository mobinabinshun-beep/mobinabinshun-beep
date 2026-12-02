"use strict";

const { execFileSync } = require("node:child_process");

const GOVERNANCE_REPOSITORY = "mobinabinshun-beep/Repository";
const DEFAULT_OWNER_LOGIN = "mobinabinshun-beep";
const API_BASE = "https://api.github.com";

function fail(message) {
  throw new Error(message);
}

function positiveInteger(value, name) {
  const text = String(value ?? "");
  if (!/^\d+$/.test(text)) fail(name + " must be a positive integer.");
  const number = Number(text);
  if (!Number.isSafeInteger(number) || number <= 0) fail(name + " must be a positive integer.");
  return number;
}

function requireHandoffId(value) {
  const id = String(value ?? "").trim();
  if (!/^NUGS-HO-[A-Z0-9][A-Z0-9-]{5,63}$/.test(id)) {
    fail("handoff_id must match NUGS-HO- followed by 6–64 uppercase letters, digits or hyphens.");
  }
  return id;
}

function requireSourceSha(value) {
  const sha = String(value ?? "").trim().toLowerCase();
  if (!/^[0-9a-f]{40}$/.test(sha)) fail("source_sha must be an exact 40-character commit SHA.");
  return sha;
}

function exactLines(body) {
  return new Set(String(body ?? "").split(/\r?\n/).map(line => line.trim()));
}

function validateMainRouteAuthorization({
  handoffId,
  sourceSha,
  issueNumber,
  commentId,
  issue,
  comment,
  ownerLogin = DEFAULT_OWNER_LOGIN
}) {
  const id = requireHandoffId(handoffId);
  const sha = requireSourceSha(sourceSha);
  const issueNo = positiveInteger(issueNumber, "route_issue_number");
  const commentNo = positiveInteger(commentId, "route_comment_id");

  if (!issue || Number(issue.number) !== issueNo) fail("Route issue number does not match the requested issue.");
  if (issue.pull_request) fail("Route decision must be recorded on a governance issue, not a pull request.");
  if (!comment || Number(comment.id) !== commentNo) fail("Route comment ID does not match the requested comment.");

  const expectedIssueUrl = `https://api.github.com/repos/${GOVERNANCE_REPOSITORY}/issues/${issueNo}`;
  if (comment.issue_url !== expectedIssueUrl) fail("Route comment does not belong to the specified governance issue.");

  const author = comment.user && comment.user.login;
  if (author !== ownerLogin) fail("Route decision comment was not authored by the configured project owner.");

  const issueLines = exactLines(issue.body);
  if (!issueLines.has(`HANDOFF_ID=${id}`)) fail("Governance issue does not bind the requested Handoff ID.");
  if (!issueLines.has(`SOURCE_SHA=${sha}`)) fail("Governance issue does not bind the exact source SHA.");

  const commentLines = exactLines(comment.body);
  if (!commentLines.has(`HANDOFF_ID=${id}`)) fail("Owner route decision is not bound to the requested Handoff ID.");
  if (!commentLines.has(`SOURCE_SHA=${sha}`)) fail("Owner route decision is not bound to the exact source SHA.");
  const required = ["NUGS_MAIN_ROUTE_APPROVAL", "ROUTE=MAIN", "DECISION=APPROVED"];
  for (const line of required) {
    if (!commentLines.has(line)) fail("Owner route decision is missing required line: " + line);
  }
  if ([...commentLines].some(line => line.startsWith("ROUTE=") && line !== "ROUTE=MAIN")) {
    fail("Conflicting route decision found in the owner comment.");
  }
  if ([...commentLines].some(line => line.startsWith("DECISION=") && line !== "DECISION=APPROVED")) {
    fail("Conflicting decision found in the owner comment.");
  }

  return {
    status: "MAIN-ROUTE-AUTHORIZED",
    handoff_id: id,
    source_sha: sha,
    route_issue_number: issueNo,
    route_comment_id: commentNo,
    decision_actor: author
  };
}

function verifyExactDefaultBranchHead({ sourceSha, defaultBranch, gitExec = args => execFileSync("git", args, { encoding: "utf8" }) }) {
  const sha = requireSourceSha(sourceSha);
  const branch = String(defaultBranch ?? "").trim();
  if (!branch || branch.startsWith("-") || branch.includes("..")) fail("default_branch is invalid.");
  let head;
  try {
    head = String(gitExec(["rev-parse", `refs/remotes/origin/${branch}`])).trim().toLowerCase();
  } catch {
    fail("Unable to resolve the fetched Product default branch.");
  }
  if (head !== sha) fail("source_sha is not the exact current Product default-branch HEAD.");
  return { source_sha: sha, default_branch: branch };
}

async function githubJson(url, {
  token = process.env.NUGS_REPOSITORY_ISSUES_READ_TOKEN,
  fetchImpl = fetch
} = {}) {
  const credential = String(token ?? "").trim();
  if (!credential) fail("NUGS_REPOSITORY_ISSUES_READ_TOKEN is required for private Repository issue/comment reads.");
  const response = await fetchImpl(url, {
    headers: {
      Accept: "application/vnd.github+json",
      Authorization: `Bearer ${credential}`,
      "X-GitHub-Api-Version": "2022-11-28",
      "User-Agent": "NUGS-L3-Main-Route-Guard"
    }
  });
  if (!response.ok) fail(`GitHub API request failed (${response.status}) for ${new URL(url).pathname}.`);
  return response.json();
}

async function main(env = process.env) {
  const handoffId = requireHandoffId(env.HANDOFF_ID);
  const sourceSha = requireSourceSha(env.SOURCE_SHA);
  const issueNumber = positiveInteger(env.ROUTE_ISSUE_NUMBER, "ROUTE_ISSUE_NUMBER");
  const commentId = positiveInteger(env.ROUTE_COMMENT_ID, "ROUTE_COMMENT_ID");
  const ownerLogin = env.OWNER_LOGIN || DEFAULT_OWNER_LOGIN;
  const defaultBranch = env.DEFAULT_BRANCH;
  const apiToken = String(env.NUGS_REPOSITORY_ISSUES_READ_TOKEN ?? "").trim();
  if (!apiToken) fail("NUGS_REPOSITORY_ISSUES_READ_TOKEN is required for private Repository issue/comment reads.");

  verifyExactDefaultBranchHead({ sourceSha, defaultBranch });

  const root = `${API_BASE}/repos/${GOVERNANCE_REPOSITORY}`;
  const [issue, comment] = await Promise.all([
    githubJson(`${root}/issues/${issueNumber}`, { token: apiToken }),
    githubJson(`${root}/issues/comments/${commentId}`, { token: apiToken })
  ]);

  const result = validateMainRouteAuthorization({
    handoffId,
    sourceSha,
    issueNumber,
    commentId,
    issue,
    comment,
    ownerLogin
  });
  console.log(JSON.stringify(result));
  return result;
}

if (require.main === module) {
  main().catch(error => {
    console.error("BLOCKED: " + error.message);
    process.exitCode = 1;
  });
}

module.exports = {
  validateMainRouteAuthorization,
  verifyExactDefaultBranchHead,
  requireHandoffId,
  requireSourceSha,
  positiveInteger,
  githubJson
};
