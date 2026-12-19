from pathlib import Path
import unittest
import json


ROOT = Path(__file__).resolve().parents[1]


class SingleLivePackDeployEvidenceTests(unittest.TestCase):
    def test_deploy_workflow_pins_the_exact_main_commit_and_source_identity(self):
        workflow = (ROOT / ".github/workflows/deploy-live-pack-pages.yml").read_text(encoding="utf-8")
        self.assertIn("git init site", workflow)
        self.assertIn('git -C site fetch --depth 1 origin "$LIVE_PACK_COMMIT"', workflow)
        self.assertIn('test "$(git -C site rev-parse HEAD)" = "$LIVE_PACK_COMMIT"', workflow)
        self.assertIn("single-live-pack-manifest.json", workflow)
        self.assertIn("public-runtime-allowlist.txt", workflow)
        self.assertIn("publicPackRuntimeFileCount", workflow)
        self.assertIn("INPUT_LIVE_PACK_SHA", workflow)
        self.assertIn("EXPECTED_SOURCE_SHA", workflow)
        self.assertIn("EMERGENCY_PACK_COMMIT", workflow)
        self.assertIn("Emergency-Live-Pack.git", workflow)
        self.assertIn("fetch_emergency_qa_evidence.py", workflow)
        self.assertIn("build_same_origin_gate_pack.py", workflow)
        self.assertIn("gate_pack_same_origin_browser_smoke.py", workflow)
        self.assertIn("Emergency main must remain runtime-empty", workflow)
        self.assertIn("publication_guard.py", workflow)
        self.assertIn("actions/deploy-pages@", workflow)
        self.assertIn("packSha", workflow)
        self.assertIn("buildId", workflow)
        self.assertIn("runtimeCommit", workflow)
        self.assertIn("runtimeMachineQa", workflow)
        self.assertIn("SINGLE_CANONICAL_LIVE_PACK_WITH_TEMPORARY_QA_SLOT", workflow)

    def test_product_to_live_promotion_is_retired_and_cannot_create_a_second_source(self):
        workflow = (ROOT / ".github/workflows/promote-live-pack-candidate.yml").read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", workflow)
        self.assertNotIn("workflow_run:", workflow)
        self.assertIn("This Product-to-Live promotion workflow is retired.", workflow)
        self.assertIn("Live-Pack@main", workflow)
        self.assertNotIn("git push", workflow)
        self.assertNotIn("deploy-live-pack-pages.yml/dispatches", workflow)
        self.assertNotIn("deploy-dual-live-pack-pages.yml/dispatches", workflow)

    def test_dual_deployment_is_disabled_and_emergency_uses_product_gate_pack(self):
        workflow = (ROOT / ".github/workflows/deploy-dual-live-pack-pages.yml").read_text(encoding="utf-8")
        manifest = json.loads((ROOT / "single-live-pack-manifest.json").read_text(encoding="utf-8"))
        self.assertIn("Retired", workflow)
        self.assertNotIn("pages: write", workflow)
        self.assertNotIn("actions/deploy-pages@", workflow)
        self.assertEqual(manifest["emergency"]["candidateStatus"], "ACTIVE")
        self.assertEqual(manifest["emergency"]["deploymentMode"], "SAME_ORIGIN_PRODUCT_CANONICAL_GATE_PACK_ONLY")
        self.assertFalse(manifest["emergency"]["publicDeploymentAllowed"])
        self.assertFalse(manifest["emergency"]["standaloneEmergencyPagesAllowed"])
        self.assertEqual(manifest["publicNavigation"]["packGateVisibility"], "ACTIVE_HOME_ONLY")
        self.assertEqual(manifest["publicNavigation"]["emergencyRoute"], "GATE_PACK_ONLY")
        self.assertTrue(manifest["gatePack"]["singleDeployment"])
        self.assertTrue(manifest["gatePack"]["oneRuntimeAtATime"])


if __name__ == "__main__":
    unittest.main()
