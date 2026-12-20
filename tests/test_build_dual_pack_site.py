import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "single-live-pack-manifest.json"
DEPLOY = ROOT / ".github/workflows/deploy-live-pack-pages.yml"
RETIRED_DUAL = ROOT / ".github/workflows/deploy-dual-live-pack-pages.yml"
PROMOTION = ROOT / ".github/workflows/promote-live-pack-candidate.yml"


class SingleLivePackContractTests(unittest.TestCase):
    def test_manifest_declares_one_public_runtime_and_nonpublishing_emergency_workbench(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertEqual(manifest["schemaVersion"], "NUGS-SINGLE-LIVE-PACK/1.0")
        self.assertEqual(manifest["runtimePolicy"], "SINGLE_CANONICAL_LIVE_PACK_WITH_TEMPORARY_QA_SLOT")
        self.assertEqual(manifest["main"]["repository"], "mobinabinshun-beep/Live-Pack")
        self.assertEqual(manifest["main"]["ref"], "main")
        self.assertRegex(manifest["main"]["packCommit"], r"^[0-9a-f]{40}$")
        self.assertEqual(manifest["main"]["expectedRuntimeFileCount"], 68)
        self.assertEqual(manifest["main"]["publicPackRuntimeFileCount"], 68)
        self.assertEqual(manifest["main"]["temporaryPublicQaFiles"], ["gameplay-loop.html"])
        self.assertEqual(manifest["main"]["temporaryPublicQaStatus"], "TEMPORARY_QA_ONLY")
        self.assertEqual(manifest["publicNavigation"]["packGateVisibility"], "ACTIVE_HOME_ONLY")
        self.assertEqual(manifest["emergency"]["deploymentMode"], "SAME_ORIGIN_PRODUCT_CANONICAL_GATE_PACK_ONLY")
        self.assertEqual(manifest["emergency"]["candidateStatus"], "ACTIVE")
        self.assertFalse(manifest["emergency"]["publicDeploymentAllowed"])
        self.assertFalse(manifest["emergency"]["standaloneEmergencyPagesAllowed"])
        self.assertEqual(manifest["emergency"]["workingTreeFileCount"], 89)
        self.assertEqual(manifest["publicNavigation"]["emergencyRoute"], "GATE_PACK_ONLY")
        self.assertTrue(manifest["gatePack"]["singleDeployment"])
        self.assertTrue(manifest["gatePack"]["oneRuntimeAtATime"])
        self.assertFalse(manifest["gatePack"]["candidatePromotionEligible"])

    def test_only_single_live_pack_workflow_can_publish_pages(self):
        deploy = DEPLOY.read_text(encoding="utf-8")
        retired = RETIRED_DUAL.read_text(encoding="utf-8")
        self.assertIn("pages: write", deploy)
        self.assertIn("actions/deploy-pages@", deploy)
        self.assertIn("SINGLE_CANONICAL_LIVE_PACK", deploy)
        self.assertIn("packSha", deploy)
        self.assertIn("buildId", deploy)
        self.assertIn("Retired", retired)
        self.assertNotIn("pages: write", retired)
        self.assertNotIn("actions/deploy-pages@", retired)

    def test_promotion_dispatches_only_the_single_main_deployment(self):
        promotion = PROMOTION.read_text(encoding="utf-8")
        self.assertIn("This Product-to-Live promotion workflow is retired.", promotion)
        self.assertIn("if: ${{ false }}", promotion)
        self.assertNotIn("deploy-live-pack-pages.yml/dispatches", promotion)
        self.assertNotIn("deploy-dual-live-pack-pages.yml/dispatches", promotion)
        self.assertNotIn("expected_emergency_pack_sha", promotion)


    def test_temporary_emergency_and_gate_assets_are_excluded_from_main_source_allowlists(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        allowlist = (ROOT / ".github/security/publication-guard/runtime-allowlist.txt").read_text(encoding="utf-8").splitlines()
        public_allowlist = (ROOT / ".github/security/publication-guard/public-runtime-allowlist.txt").read_text(encoding="utf-8").splitlines()
        deploy = DEPLOY.read_text(encoding="utf-8")
        self.assertEqual(manifest["emergency"]["deploymentMode"], "SAME_ORIGIN_PRODUCT_CANONICAL_GATE_PACK_ONLY")
        self.assertEqual(manifest["publicNavigation"]["emergencyRoute"], "GATE_PACK_ONLY")
        self.assertEqual(manifest["publicNavigation"]["packGateVisibility"], "ACTIVE_HOME_ONLY")
        for paths in (allowlist, public_allowlist):
            self.assertFalse(any(path.startswith(("pack-hub/", "emergency/")) for path in paths))
            self.assertNotIn("emergency-demo.html", paths)
            self.assertNotIn("pack-gate.js", paths)
            self.assertNotIn("pack-gate.css", paths)
        self.assertIn("build_same_origin_gate_pack.py", deploy)
        self.assertIn("SINGLE_CANONICAL_LIVE_PACK", deploy)


if __name__ == "__main__":
    unittest.main()
