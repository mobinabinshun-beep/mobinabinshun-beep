import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

test("Launcher identity browser smoke follows the exact build-info sourceCommit", () => {
  const smoke = readFileSync(new URL("./nu-launcher-identities-browser-smoke.py", import.meta.url), "utf8");
  assert.match(smoke, /build_info\s*=\s*page\.evaluate\(/);
  assert.match(smoke, /expected_build_sha\s*=\s*build_info\.get\(["']sourceCommit["']/);
  assert.match(smoke, /Build identity ID:\s*\{expected_identity_id\}/);
  assert.match(smoke, /Upstream source SHA:\s*\{expected_build_sha\}/);
  assert.match(smoke, /Pack ID: NOT DETECTED/);
  assert.doesNotMatch(smoke, /Build SHA:\s*[0-9a-f]{40}/i);
});
