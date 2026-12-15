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
        self.assertEqual(manifest["runtimePolicy"], "SINGLE_CANONICAL_LIVE_PACK_ONLY")
        self.assertEqual(manifest["main"]["repository"], "mobinabinshun-beep/Live-Pack")
        self.assertEqual(manifest["main"]["ref"], "main")
        self.assertRegex(manifest["main"]["packCommit"], r"^[0-9a-f]{40}$")
        self.assertEqual(manifest["publicNavigation"]["packGateVisibility"], "DISABLED")
        self.assertEqual(manifest["emergency"]["deploymentMode"], "DISABLED")
        self.assertEqual(manifest["emergency"]["candidateStatus"], "ACTIVE_TEMPORARY_LINE2_WORKBENCH_NONPUBLISHING")
        self.assertEqual(manifest["emergency"]["deploymentMode"], "DISABLED")
        self.assertEqual(manifest["emergency"]["workingTreeFileCount"], 83)
        self.assertEqual(manifest["publicNavigation"]["packGateVisibility"], "DISABLED")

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


    def test_temporary_emergency_and_legacy_gate_code_are_excluded_from_public_runtime(self):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        allowlist = (ROOT / ".github/security/publication-guard/runtime-allowlist.txt").read_text(encoding="utf-8").splitlines()
        deploy = DEPLOY.read_text(encoding="utf-8")
        self.assertEqual(manifest["emergency"]["deploymentMode"], "DISABLED")
        self.assertEqual(manifest["publicNavigation"]["emergencyRoute"], "NOT_PUBLISHED")
        self.assertEqual(manifest["publicNavigation"]["packGateVisibility"], "DISABLED")
        self.assertFalse(any(path.startswith("pack-hub/") for path in allowlist))
        self.assertNotIn("emergency-demo.html", allowlist)
        self.assertNotIn("pack-hub", deploy)
        self.assertIn("SINGLE_CANONICAL_LIVE_PACK", deploy)


if __name__ == "__main__":
    unittest.main()
