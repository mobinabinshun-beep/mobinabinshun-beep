#!/usr/bin/env python3
import importlib.util
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "promotion_diff.py"
SPEC = importlib.util.spec_from_file_location("promotion_diff", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class StableBuildInfoTests(unittest.TestCase):
    def test_operational_fields_do_not_trigger_promotion(self):
        product = {
            "product": "N.U Interactive World",
            "packageVersion": "0.5.5",
            "sourceCommit": "a" * 40,
            "machineQaStatus": "ALL-SUCCESS",
            "humanQa": "PENDING",
            "promotion": {"runId": 10},
            "identities": {
                "updatedAt": "2026-12-01",
                "candidates": [{"id": "candidate-1", "machineRunId": 20}],
            },
        }
        live = {
            **product,
            "sourceCommit": "b" * 40,
            "machineQaStatus": "SOURCE-GATES-PASS",
            "promotion": {"runId": 99},
            "identities": {
                "updatedAt": "2026-12-06",
                "candidates": [{"id": "candidate-1", "machineRunId": 21}],
            },
        }
        self.assertEqual(
            MODULE.stable_projection(product), MODULE.stable_projection(live)
        )

    def test_package_version_change_is_stable_and_requires_promotion(self):
        product = {"product": "N.U Interactive World", "packageVersion": "0.5.6"}
        live = {"product": "N.U Interactive World", "packageVersion": "0.5.5"}
        self.assertNotEqual(
            MODULE.stable_projection(product), MODULE.stable_projection(live)
        )


    def test_gen1_xp_runtime_modules_are_explicitly_promotable(self):
        self.assertTrue({"nu-wallet.js", "nu-games.js", "nu-casino.js"}.issubset(MODULE.RUNTIME_ALLOWLIST))

    def test_issue_mentor_demo_assets_are_explicitly_promotable(self):
        self.assertTrue({"issue-mentor-demo.html", "demos/issue-mentor/issue-mentor-demo.js"}.issubset(MODULE.RUNTIME_ALLOWLIST))

    def test_owner_approved_allowlist_drives_nested_runtime_promotion(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            allowlist = root / ".github" / "security" / "publication-guard" / "runtime-allowlist.txt"
            allowlist.parent.mkdir(parents=True)
            allowlist.write_text(
                "index.html\\nbuild-info.json\\nassets/new-sprite.svg\\n"
                "demos/issue-mentor/issue-mentor-demo.js\\n",
                encoding="utf-8",
            )
            self.assertEqual(
                MODULE.runtime_allowlist(root),
                {
                    "index.html",
                    "assets/new-sprite.svg",
                    "demos/issue-mentor/issue-mentor-demo.js",
                },
            )

    def test_duplicate_owner_allowlist_paths_fail_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            allowlist = root / ".github" / "security" / "publication-guard" / "runtime-allowlist.txt"
            allowlist.parent.mkdir(parents=True)
            allowlist.write_text("index.html\\nbuild-info.json\\nindex.html\\n", encoding="utf-8")
            with self.assertRaises(SystemExit):
                MODULE.runtime_allowlist(root)

    def test_candidate_scope_change_is_stable_and_requires_promotion(self):
        product = {"identities": {"candidates": [{"id": "c1", "scope": "new scope"}]}}
        live = {"identities": {"candidates": [{"id": "c1", "scope": "old scope"}]}}
        self.assertNotEqual(
            MODULE.stable_projection(product), MODULE.stable_projection(live)
        )


if __name__ == "__main__":
    unittest.main()
