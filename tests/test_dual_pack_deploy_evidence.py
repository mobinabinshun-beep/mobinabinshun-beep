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


if __name__ == "__main__":
    unittest.main()
