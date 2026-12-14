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

    def test_agent_uses_existing_default_line_and_never_creates_branches_or_prs(self):
        workflow = (ROOT / ".github/workflows/nugs-human-report-agent.yml").read_text(encoding="utf-8")
        self.assertIn("contents: write", workflow)
        self.assertIn("pull-requests: read", workflow)
        self.assertIn("issues: write", workflow)
        self.assertIn("actions: write", workflow)
        self.assertIn("Create immutable PRE-CHANGE recovery tag on the existing default line", workflow)
        self.assertIn('git push origin "refs/tags/$TAG"', workflow)
        self.assertIn('git push origin "HEAD:refs/heads/$DEFAULT_BRANCH"', workflow)
        self.assertIn("Dispatch and verify exact default-branch pre-transfer gate", workflow)
        self.assertIn("Wait for Main-to-Live promotion and single-pack deployment verification", workflow)
        self.assertNotIn("pull-requests: write", workflow)
        self.assertNotIn("git switch -c", workflow)
        self.assertNotIn("git push --set-upstream", workflow)
        self.assertNotIn("gh pr create", workflow)
        self.assertNotIn("gh pr merge", workflow)

    def test_owner_context_and_exact_gateway_contract_are_loaded_for_each_report(self):
        agent = (ROOT / "scripts/report_agent.py").read_text(encoding="utf-8")
        self.assertIn("OWNER_CONTEXT_PATHS", agent)
        self.assertIn("NUGS-SINGLE-LIVE-PACK-POLICY-fa.md", agent)
        self.assertIn("NUGS-CREATOR-ACCESSIBILITY-AND-TOOLCHAIN-OWNER-BRIEF", agent)
        self.assertIn("Profile", agent)
        self.assertIn("List/Menu", agent)
        self.assertIn("There is no public Gate Pack", agent)
        self.assertNotIn("appears only on Home", agent)
        self.assertIn("Gateway is never displayed on Home", agent)
        self.assertIn("never creates branches", agent.lower())

    def test_model_patch_guard_excludes_workflow_and_release_controls(self):
        agent = (ROOT / "scripts/report_agent.py").read_text(encoding="utf-8")
        self.assertIn('if path.startswith(".github/")', agent)
        self.assertIn('"single-live-pack-manifest.json"', agent)
        self.assertIn('not path.startswith("tests/")', agent)
        self.assertIn('plan.get("risk") == "medium" and not args.check_only', agent)


if __name__ == "__main__":
    unittest.main()
