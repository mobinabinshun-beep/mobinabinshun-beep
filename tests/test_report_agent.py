from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("nugs_report_agent", ROOT / "scripts" / "report_agent.py")
AGENT = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(AGENT)


class ReportAgentGuardTests(unittest.TestCase):
    def test_redacts_contact_and_network_identifiers(self):
        source = "Date: 2026-12-11\nTester: Alice Example\nEmail: alice@example.test\nPhone: +49 123 456 7890\nIP Address: 192.0.2.8"
        safe = AGENT.redact(source)
        self.assertNotIn("alice@example.test", safe)
        self.assertNotIn("192.0.2.8", safe)
        self.assertIn("[REDACTED]", safe)
        self.assertIn("[REDACTED_EMAIL]", safe)
        self.assertIn("[REDACTED_IP]", safe)
        self.assertIn("[REDACTED_PHONE]", safe)
        self.assertIn("2026-12-11", safe)

    def test_selects_existing_runtime_files_for_report_topics(self):
        allowlist = ["nu-games.js", "nu-wallet.js", "nu-arcane-shield.css", "index.html", "exchange.html"]
        selected = AGENT.choose_files("Arcane Shield HP overlay and XP level-up issue", allowlist)
        self.assertIn("nu-games.js", selected)
        self.assertIn("nu-arcane-shield.css", selected)
        self.assertIn("nu-wallet.js", selected)

    def test_owner_context_includes_current_contract_and_accessibility_brief(self):
        self.assertIn("docs/operations/OWNER-CONTRACT-GATE-PACK-DUAL-PRODUCTION-AND-NUGS-CREATION-LOOP-2026-12-11.md", AGENT.OWNER_CONTEXT_PATHS)
        self.assertIn("docs/operations/NUGS-CREATOR-ACCESSIBILITY-AND-TOOLCHAIN-OWNER-BRIEF-2026-12-11.md", AGENT.OWNER_CONTEXT_PATHS)

    def test_persian_gateway_and_accessibility_reports_select_relevant_runtime(self):
        allowlist = ["nu-hex-gateway.js", "nu-hex-gateway.css", "index.html", "pixel-art-studio.html", "nu-world.css", "nu-player-ui.js"]
        gateway = AGENT.choose_files("مشکل گیت وی و گزینه پروفایل، فهرست و خانه", allowlist)
        self.assertIn("nu-hex-gateway.js", gateway)
        accessibility = AGENT.choose_files("کم بینا و کور رنگی، کنتراست و خوانایی متن", allowlist)
        self.assertIn("nu-world.css", accessibility)

    def test_allows_only_runtime_allowlist_and_tests(self):
        patch = "diff --git a/nu-games.js b/nu-games.js\n--- a/nu-games.js\n+++ b/nu-games.js\n@@ -1 +1 @@\n-a\n+b\n"
        self.assertEqual(AGENT.validate_patch_paths(patch, {"nu-games.js"}), ["nu-games.js"])
        test_patch = "diff --git a/tests/test_new.py b/tests/test_new.py\n--- /dev/null\n+++ b/tests/test_new.py\n@@ -0,0 +1 @@\n+pass\n"
        self.assertEqual(AGENT.validate_patch_paths(test_patch, set()), ["tests/test_new.py"])

    def test_rejects_protected_or_traversal_paths(self):
        for path in (".github/workflows/deploy.yml", "dual-pack-manifest.json", "../index.html", r"tests\evil.py"):
            patch = f"diff --git a/{path} b/{path}\n--- a/{path}\n+++ b/{path}\n@@ -1 +1 @@\n-a\n+b\n"
            with self.subTest(path=path):
                with self.assertRaises(ValueError):
                    AGENT.validate_patch_paths(patch, {"index.html"})

    def test_rejects_binary_and_deletion_patches(self):
        binary = "diff --git a/nu-games.js b/nu-games.js\nGIT binary patch\n"
        deletion = "diff --git a/nu-games.js b/nu-games.js\ndeleted file mode 100644\n"
        with self.assertRaises(ValueError):
            AGENT.validate_patch_paths(binary, {"nu-games.js"})
        with self.assertRaises(ValueError):
            AGENT.validate_patch_paths(deletion, {"nu-games.js"})

    def test_stateful_paths_never_remain_low_risk(self):
        gameplay = {"risk": "low", "needs_owner": False, "notes": ""}
        AGENT.enforce_risk_floor(gameplay, ["nu-games.js"])
        self.assertEqual(gameplay["risk"], "medium")
        self.assertFalse(gameplay["needs_owner"])
        wallet = {"risk": "low", "needs_owner": False, "notes": ""}
        AGENT.enforce_risk_floor(wallet, ["nu-wallet.js"])
        self.assertEqual(wallet["risk"], "high")
        self.assertTrue(wallet["needs_owner"])

    def test_medium_risk_patch_is_not_applied_to_the_default_line(self):
        import json
        import tempfile
        from argparse import Namespace
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as temp:
            plan = Path(temp) / "plan.json"
            diff = Path(temp) / "patch.diff"
            plan.write_text(json.dumps({"decision": "patch", "risk": "medium", "needs_owner": False}), encoding="utf-8")
            diff.write_text("diff --git a/nu-games.js b/nu-games.js\\n--- a/nu-games.js\\n+++ b/nu-games.js\\n@@ -1 +1 @@\\n-a\\n+b\\n", encoding="utf-8")
            with patch.object(AGENT, "run") as runner:
                self.assertEqual(AGENT.apply(Namespace(plan=str(plan), patch=str(diff), check_only=False)), 0)
                runner.assert_not_called()

    def test_report_agent_workflow_isolated_from_private_report_and_checkout_tokens(self):
        workflow = (ROOT / ".github/workflows/nugs-human-report-agent.yml").read_text(encoding="utf-8")
        self.assertGreaterEqual(workflow.count("persist-credentials: false"), 2)
        self.assertIn("Remove raw private report checkout before running model-generated code", workflow)
        self.assertIn("vars.NUGS_REPORT_AGENT_ENABLED == 'true'", workflow)
        self.assertIn("Require private reports read token", workflow)
        self.assertIn("secrets.NUGS_REPORTS_READ_TOKEN", workflow)
        self.assertNotIn("NUGS_ARCHIVE_TOKEN", workflow)
        self.assertIn('rm -rf "$GITHUB_WORKSPACE/reports-source"', workflow)
        self.assertIn('rm -f "$RUNNER_TEMP/nugs-report-input.json"', workflow)
        self.assertIn('gh workflow run live-pack-pretransfer-machine-gate.yml --ref "$DEFAULT_BRANCH"', workflow)
        self.assertIn('gh run watch "$RUN_ID" --exit-status', workflow)
        self.assertNotIn("git switch -c", workflow)
        self.assertNotIn("gh pr create", workflow)


if __name__ == "__main__":
    unittest.main()
