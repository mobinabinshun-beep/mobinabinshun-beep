from pathlib import Path
import unittest
import json


ROOT = Path(__file__).resolve().parents[1]


class SingleLivePackDeployEvidenceTests(unittest.TestCase):
    def test_deploy_workflow_pins_the_exact_main_commit_and_source_identity(self):
        workflow = (ROOT / ".github/workflows/deploy-live-pack-pages.yml").read_text(encoding="utf-8")
        self.assertIn("git clone --depth 1 https://github.com/mobinabinshun-beep/Live-Pack.git site", workflow)
        self.assertIn('test "$LIVE_PACK_COMMIT" = "$INPUT_LIVE_PACK_SHA"', workflow)
        self.assertIn("EXPECTED_SOURCE_SHA", workflow)
        self.assertIn("publication_guard.py", workflow)
        self.assertIn("actions/deploy-pages@", workflow)
        self.assertIn("packSha", workflow)
        self.assertIn("buildId", workflow)
        self.assertIn("runtimeCommit", workflow)
        self.assertIn("runtimeMachineQa", workflow)
        self.assertIn("same-commit Machine QA evidence", workflow)

    def test_promotion_dispatches_only_one_pack_and_waits_for_exact_source(self):
        workflow = (ROOT / ".github/workflows/promote-live-pack-candidate.yml").read_text(encoding="utf-8")
        self.assertIn("deploy-live-pack-pages.yml/dispatches", workflow)
        self.assertIn("expected_live_pack_sha", workflow)
        self.assertIn("expected_source_sha", workflow)
        self.assertIn("Wait for the single Live-Pack deployment and exact served identity", workflow)
        self.assertNotIn("deploy-dual-live-pack-pages.yml/dispatches", workflow)
        self.assertNotIn("expected_emergency_pack_sha", workflow)

    def test_dual_deployment_is_disabled_and_emergency_is_parked(self):
        workflow = (ROOT / ".github/workflows/deploy-dual-live-pack-pages.yml").read_text(encoding="utf-8")
        manifest = json.loads((ROOT / "single-live-pack-manifest.json").read_text(encoding="utf-8"))
        self.assertIn("Retired", workflow)
        self.assertNotIn("pages: write", workflow)
        self.assertNotIn("actions/deploy-pages@", workflow)
        self.assertEqual(manifest["emergency"]["deploymentMode"], "DISABLED")
        self.assertEqual(manifest["publicNavigation"]["emergencyRoute"], "NOT_PUBLISHED")


if __name__ == "__main__":
    unittest.main()
