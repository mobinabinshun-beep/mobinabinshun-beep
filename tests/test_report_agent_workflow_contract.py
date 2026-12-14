from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class ReportAgentWorkflowContractTests(unittest.TestCase):
    def test_maya_reporter_is_read_only_scheduled_and_manual(self):
        workflow = (ROOT / ".github/workflows/nugs-human-report-agent.yml").read_text(encoding="utf-8")
        self.assertIn("schedule:", workflow)
        self.assertIn("workflow_dispatch:", workflow)
        self.assertIn("contents: read", workflow)
        self.assertIn("build-info.json", workflow)
        self.assertIn("runtimeMachineQa", workflow)
        self.assertIn("MAYA MACHINE QA PASS", workflow)
        self.assertNotIn("contents: write", workflow)
        self.assertNotIn("NUGS_REPORTS_READ_TOKEN", workflow)
        self.assertNotIn("OPENAI_API_KEY", workflow)
        self.assertNotIn("live-pack-pretransfer-machine-gate.yml", workflow)
        self.assertNotIn("promote-live-pack-candidate.yml", workflow)
        self.assertNotIn("git push", workflow)
        self.assertNotIn("gh pr create", workflow)

    def test_maya_verifies_exact_identity_and_keeps_human_qa_pending(self):
        workflow = (ROOT / ".github/workflows/nugs-human-report-agent.yml").read_text(encoding="utf-8")
        self.assertIn("x.buildId!==sha", workflow)
        self.assertIn("x.packCommit!==sha", workflow)
        self.assertIn("x.runtimeCommit!==sha", workflow)
        self.assertIn("qa.commit!==sha", workflow)
        self.assertIn("x.humanQa!=='PENDING'", workflow)
        self.assertIn("x.ownerProductApproval!=='PENDING'", workflow)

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
