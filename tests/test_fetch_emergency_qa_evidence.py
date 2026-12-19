import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "fetch_emergency_qa_evidence.py"
SPEC = importlib.util.spec_from_file_location("emergency_evidence", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

SHA = "a" * 40
BRANCH = "emergency/l2-candidate-2026-12-17"


class ExactEmergencyEvidenceTests(unittest.TestCase):
    def run_item(self, **overrides):
        item = {
            "id": 123,
            "head_sha": SHA,
            "head_branch": BRANCH,
            "event": "push",
            "status": "completed",
            "conclusion": "success",
            "html_url": "https://github.com/example/actions/runs/123",
        }
        item.update(overrides)
        return item

    def test_selects_only_exact_successful_run(self):
        result = MODULE.select_exact_success_run(
            [self.run_item(id=122), self.run_item()], SHA, BRANCH, 123
        )
        self.assertEqual(result["runId"], 123)
        self.assertEqual(result["headSha"], SHA)
        self.assertEqual(result["status"], "success")

    def test_rejects_wrong_sha(self):
        with self.assertRaises(ValueError):
            MODULE.select_exact_success_run([self.run_item(head_sha="b" * 40)], SHA, BRANCH, 123)

    def test_rejects_failed_run(self):
        with self.assertRaises(ValueError):
            MODULE.select_exact_success_run([self.run_item(conclusion="failure")], SHA, BRANCH, 123)

    def test_rejects_wrong_branch_or_event(self):
        with self.assertRaises(ValueError):
            MODULE.select_exact_success_run([self.run_item(head_branch="main")], SHA, BRANCH, 123)
        with self.assertRaises(ValueError):
            MODULE.select_exact_success_run([self.run_item(event="workflow_dispatch")], SHA, BRANCH, 123)

    def test_rejects_wrong_run_id(self):
        with self.assertRaises(ValueError):
            MODULE.select_exact_success_run([self.run_item(id=124)], SHA, BRANCH, 123)


if __name__ == "__main__":
    unittest.main()
