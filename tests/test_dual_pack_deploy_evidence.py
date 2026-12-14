from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class SingleLivePackDeploymentPolicyTests(unittest.TestCase):
    def test_dual_pack_pages_workflow_is_permanently_retired(self):
        workflow = (ROOT / ".github/workflows/deploy-dual-live-pack-pages.yml").read_text(encoding="utf-8")
        self.assertIn("Retired dual-pack Pages deployment (disabled)", workflow)
        self.assertIn("if: ${{ false }}", workflow)
        self.assertNotIn("actions/deploy-pages@", workflow)

    def test_only_main_live_pack_is_published(self):
        workflow = (ROOT / ".github/workflows/deploy-live-pack-pages.yml").read_text(encoding="utf-8")
        self.assertIn("mobinabinshun-beep/Live-Pack.git", workflow)
        self.assertIn("SINGLE_CANONICAL_LIVE_PACK", workflow)
        self.assertIn("expectedRuntimeFileCount", (ROOT / "single-live-pack-manifest.json").read_text(encoding="utf-8"))
        self.assertNotIn("Emergency-Live-Pack", workflow)
        self.assertNotIn("pack-registry.json", workflow)

    def test_public_policy_exposes_one_demo_url_and_no_emergency_route(self):
        policy = (ROOT / "NUGS-SINGLE-LIVE-PACK-POLICY-fa.md").read_text(encoding="utf-8")
        self.assertIn("https://mobinabinshun-beep.github.io/mobinabinshun-beep/", policy)
        self.assertIn("تنها Runtime فعال", policy)
        self.assertIn("Emergency", policy)
        self.assertNotIn("/emergency/", policy)
        self.assertNotIn("Pack Switcher", policy)

    def test_promotion_is_single_pack_and_does_not_reference_emergency_identity(self):
        workflow = (ROOT / ".github/workflows/promote-live-pack-candidate.yml").read_text(encoding="utf-8")
        self.assertIn("single canonical Live-Pack", workflow)
        self.assertIn("single-pack QA handoff", workflow)
        self.assertNotIn(".packs.emergency.packCommit", workflow)
        self.assertNotIn("Emergency-Live-Pack", workflow)

    def test_issue_mentor_contract_accepts_valid_no_diff_canonical_state(self):
        contract = (ROOT / ".github/workflows/issue-mentor-publication-contract.yml").read_text(encoding="utf-8")
        step = contract.split("Verify promotion diff is fail-closed and understands the new assets", 1)[1]
        self.assertIn("grep -Eq '^has_changes=(true|false)$'", step)
        self.assertIn("grep -Eq '^runtime_change_count=[0-9]+$'", step)
        self.assertIn("grep -Eq '^stable_metadata_change=(true|false)$'", step)
        self.assertNotIn("grep -Fq 'has_changes=true'", step)


if __name__ == "__main__":
    unittest.main()
