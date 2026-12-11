from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class DualPackDeployEvidenceTests(unittest.TestCase):
    def test_product_gate_uses_public_api_and_exact_evidence(self):
        workflow = (ROOT / ".github/workflows/deploy-dual-live-pack-pages.yml").read_text(encoding="utf-8")
        function = workflow.split("check_product_run() {", 1)[1].split("\n          }", 1)[0]
        self.assertIn("https://api.github.com/repos/mobinabinshun-beep/mobinabinshun-beep/actions/runs/$run_id", function)
        self.assertIn("curl --fail --silent --show-error", function)
        self.assertNotIn("gh api", function)
        self.assertIn("actual_sha", function)
        self.assertIn("actual_conclusion", function)
        self.assertIn("actual_name", function)
        self.assertIn('test "$actual_sha" = "$expected_sha"', function)
        self.assertIn('test "$actual_conclusion" = "success"', function)
        self.assertIn('test "$actual_name" = "$expected_name"', function)


    def test_exact_run_evidence_reads_use_authenticated_github_api(self):
        workflow = (ROOT / ".github/workflows/deploy-dual-live-pack-pages.yml").read_text(encoding="utf-8")
        step = workflow.split("Validate exact source identities and successful QA evidence", 1)[1].split("Validate Main publication allowlist", 1)[0]
        self.assertGreaterEqual(step.count('Authorization: Bearer $GH_TOKEN'), 3)
        self.assertIn('GH_TOKEN: ${{ github.token }}', workflow)

    def test_promotion_redeploys_when_public_hub_or_registry_is_missing_or_stale(self):
        promotion = (ROOT / ".github/workflows/promote-live-pack-candidate.yml").read_text(encoding="utf-8")
        step = promotion.split("Detect whether the dual-pack tester hub must be redeployed", 1)[1].split("Check write credentials only when a real runtime promotion is required", 1)[0]
        self.assertIn("pack-registry.json", step)
        self.assertIn(".packs.main.packCommit", step)
        self.assertIn(".packs.emergency.packCommit", step)
        self.assertIn("N.U Studio — Dual Live-Pack Test Hub", step)
        self.assertIn("tests/test_dual_pack_deploy_evidence.py", step)
        self.assertIn("HUB_IDENTITY_MATCH", step)
        self.assertIn('echo "deploy=true"', step)

    def test_promotion_wait_queries_dispatch_run_with_jq_after_gh_api_fetch(self):
        promotion = (ROOT / ".github/workflows/promote-live-pack-candidate.yml").read_text(encoding="utf-8")
        step = promotion.split("Wait for dual-pack Pages deployment and served pack identities", 1)[1].split("Record exact dual-pack QA handoff", 1)[0]
        self.assertIn('DEPLOY_RUNS_JSON="$(gh api ', step)
        self.assertIn('printf \'%s\' "$DEPLOY_RUNS_JSON" | jq -r --arg source "$SOURCE_SHA"', step)
        self.assertNotIn("--jq --arg source", step)

    def test_issue_mentor_contract_accepts_valid_no_diff_canonical_state(self):
        contract = (ROOT / ".github/workflows/issue-mentor-publication-contract.yml").read_text(encoding="utf-8")
        step = contract.split("Verify promotion diff is fail-closed and understands the new assets", 1)[1]
        self.assertIn("grep -Eq '^has_changes=(true|false)$'", step)
        self.assertIn("grep -Eq '^runtime_change_count=[0-9]+$'", step)
        self.assertIn("grep -Eq '^stable_metadata_change=(true|false)$'", step)
        self.assertNotIn("grep -Fq 'has_changes=true'", step)

if __name__ == "__main__":
    unittest.main()
