from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ReportAgentWorkflowContractTests(unittest.TestCase):
    def test_agent_workflow_is_scheduled_and_manual_not_pr_targeted(self):
        workflow = (ROOT / ".github/workflows/nugs-human-report-agent.yml").read_text(encoding="utf-8")
        self.assertIn("schedule:", workflow)
        self.assertIn("workflow_dispatch:", workflow)
        self.assertNotIn("pull_request_target", workflow)
        self.assertIn("NUGS_REPORTS_READ_TOKEN", workflow)
        self.assertIn("OPENAI_API_KEY", workflow)

    def test_agent_uses_scoped_permissions_and_protected_merge(self):
        workflow = (ROOT / ".github/workflows/nugs-human-report-agent.yml").read_text(encoding="utf-8")
        self.assertIn("contents: write", workflow)
        self.assertIn("pull-requests: write", workflow)
        self.assertIn("issues: write", workflow)
        self.assertIn("actions: write", workflow)
        self.assertIn("Dispatch and verify exact candidate-head pre-transfer gate", workflow)
        self.assertIn("gh run watch", workflow)
        self.assertIn("head_sha", workflow)
        self.assertIn("gh pr merge", workflow)
        self.assertIn("--auto --squash", workflow)
        self.assertIn("gh workflow run live-pack-pretransfer-machine-gate.yml", workflow)
        self.assertNotIn("git push origin HEAD:Official", workflow)

    def test_model_patch_guard_excludes_workflow_and_release_controls(self):
        agent = (ROOT / "scripts/report_agent.py").read_text(encoding="utf-8")
        self.assertIn('if path.startswith(".github/")', agent)
        self.assertIn('"dual-pack-manifest.json"', agent)
        self.assertIn('not path.startswith("tests/")', agent)
        self.assertIn('if plan.get("risk") == "high" or plan.get("needs_owner") is True', agent)


if __name__ == "__main__":
    unittest.main()
