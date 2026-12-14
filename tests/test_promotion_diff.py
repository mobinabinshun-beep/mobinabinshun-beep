#!/usr/bin/env python3
import importlib.util
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "promotion_diff.py"
SPEC = importlib.util.spec_from_file_location("promotion_diff", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class PromotionBaselineHandoffContractTests(unittest.TestCase):
    def test_baseline_run_id_is_an_explicit_optional_step_output(self):
        workflow = (Path(__file__).resolve().parents[1] / ".github/workflows/promote-live-pack-candidate.yml").read_text(encoding="utf-8")
        baseline = workflow[workflow.index("Wait for the exact-source public runtime baseline archive"):workflow.index("Refresh Archive checkout after the public baseline snapshot")]
        self.assertIn("id: baseline", baseline)
        self.assertIn('echo "run_id=$RUN_ID" >> "$GITHUB_OUTPUT"', baseline)
        handoff = workflow[workflow.index("Record exact single-pack QA handoff in Product automation log Issue 285"):]
        self.assertIn("steps.baseline.outputs.run_id", handoff)
        self.assertIn("NOT_REQUIRED_NO_RUNTIME_CHANGES", handoff)
        self.assertIn("- Served-runtime baseline capture run: $BASELINE_RUN_ID", handoff)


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
                "index.html\nbuild-info.json\nassets/new-sprite.svg\n"
                "demos/issue-mentor/issue-mentor-demo.js\n",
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
            allowlist.write_text("index.html\nbuild-info.json\nindex.html\n", encoding="utf-8")
            with self.assertRaises(SystemExit):
                MODULE.runtime_allowlist(root)

    def test_new_runtime_asset_is_promotable_only_after_allowlist_addition(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            product = root / "product"
            live = root / "live"
            product.mkdir()
            live.mkdir()

            allowlist = product / ".github" / "security" / "publication-guard" / "runtime-allowlist.txt"
            allowlist.parent.mkdir(parents=True)
            allowlist.write_text(
                "index.html\nbuild-info.json\nassets/new-sprite.svg\n",
                encoding="utf-8",
            )
            (product / "index.html").write_text("<main>same</main>", encoding="utf-8")
            (live / "index.html").write_text("<main>same</main>", encoding="utf-8")
            (product / "assets").mkdir()
            (product / "assets" / "new-sprite.svg").write_text("<svg/>", encoding="utf-8")

            product_build = {
                "product": "N.U Interactive World",
                "packageVersion": "0.5.6",
                "sourceCommit": "a" * 40,
                "machineQaStatus": "ALL-SUCCESS",
            }
            live_build = {
                **product_build,
                "sourceCommit": "b" * 40,
                "machineQaStatus": "SOURCE-GATES-PASS",
            }
            (product / "build-info.json").write_text(json.dumps(product_build), encoding="utf-8")
            (live / "build-info.json").write_text(json.dumps(live_build), encoding="utf-8")

            for repo in (product, live):
                subprocess.run(["git", "init", "-q", str(repo)], check=True)
                subprocess.run(["git", "-C", str(repo), "add", "."], check=True)
                subprocess.run(["git", "-C", str(repo), "config", "user.name", "NUGS QA"], check=True)
                subprocess.run(["git", "-C", str(repo), "config", "user.email", "qa@nugs.invalid"], check=True)
                subprocess.run(["git", "-C", str(repo), "commit", "-qm", "fixture"], check=True)

            result = MODULE.classify(product, live)
            self.assertTrue(result["has_changes"])
            self.assertEqual(result["runtime_changes"], ["assets/new-sprite.svg"])

    def test_live_only_nonruntime_trees_do_not_block_allowlisted_sync(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            product = root / "product"
            live = root / "live"
            product.mkdir()
            live.mkdir()
            allowlist = product / ".github" / "security" / "publication-guard" / "runtime-allowlist.txt"
            allowlist.parent.mkdir(parents=True)
            allowlist.write_text("index.html\nbuild-info.json\n", encoding="utf-8")
            (product / "index.html").write_text("<main>same</main>", encoding="utf-8")
            (live / "index.html").write_text("<main>same</main>", encoding="utf-8")
            (product / "build-info.json").write_text('{"packageVersion":"1"}', encoding="utf-8")
            (live / "build-info.json").write_text('{"packageVersion":"1"}', encoding="utf-8")
            for folder, name in (("archive", "old.md"), ("docs", "old.md"), ("tests", "old.test.js")):
                target = live / folder
                target.mkdir()
                (target / name).write_text("non-runtime evidence", encoding="utf-8")
            for repo in (product, live):
                subprocess.run(["git", "init", "-q", str(repo)], check=True)
                subprocess.run(["git", "-C", str(repo), "add", "."], check=True)
                subprocess.run(["git", "-C", str(repo), "config", "user.name", "NUGS QA"], check=True)
                subprocess.run(["git", "-C", str(repo), "config", "user.email", "qa@nugs.invalid"], check=True)
                subprocess.run(["git", "-C", str(repo), "commit", "-qm", "fixture"], check=True)
            result = MODULE.classify(product, live)
            self.assertFalse(result["has_changes"])
            self.assertEqual(result["runtime_changes"], [])

    def test_removing_a_live_runtime_asset_fails_closed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            product = root / "product"
            live = root / "live"
            product.mkdir()
            live.mkdir()
            allowlist = product / ".github" / "security" / "publication-guard" / "runtime-allowlist.txt"
            allowlist.parent.mkdir(parents=True)
            allowlist.write_text("index.html\nbuild-info.json\n", encoding="utf-8")
            (product / "index.html").write_text("<main>new</main>", encoding="utf-8")
            (product / "build-info.json").write_text('{"packageVersion":"1"}', encoding="utf-8")
            (live / "index.html").write_text("<main>old</main>", encoding="utf-8")
            (live / "build-info.json").write_text('{"packageVersion":"1"}', encoding="utf-8")
            (live / "legacy-live-file.js").write_text("legacy", encoding="utf-8")
            for repo in (product, live):
                subprocess.run(["git", "init", "-q", str(repo)], check=True)
                subprocess.run(["git", "-C", str(repo), "add", "."], check=True)
                subprocess.run(["git", "-C", str(repo), "config", "user.name", "NUGS QA"], check=True)
                subprocess.run(["git", "-C", str(repo), "config", "user.email", "qa@nugs.invalid"], check=True)
                subprocess.run(["git", "-C", str(repo), "commit", "-qm", "fixture"], check=True)
            with self.assertRaises(SystemExit):
                MODULE.classify(product, live)

    def test_candidate_scope_change_is_stable_and_requires_promotion(self):
        product = {"identities": {"candidates": [{"id": "c1", "scope": "new scope"}]}}
        live = {"identities": {"candidates": [{"id": "c1", "scope": "old scope"}]}}
        self.assertNotEqual(
            MODULE.stable_projection(product), MODULE.stable_projection(live)
        )



class DualPackHandoffNoOpTests(unittest.TestCase):
    def test_optional_source_gate_ids_have_no_runtime_change_defaults(self):
        workflow = (Path(__file__).resolve().parents[1] / ".github/workflows/promote-live-pack-candidate.yml").read_text(encoding="utf-8")
        handoff = workflow[workflow.index("Record exact single-pack QA handoff in Product automation log Issue 285"):]
        for name in (
            "STUDIO_MATRIX_RUN_ID",
            "STUDIO_EXPORT_RUN_ID",
            "GATEWAY_RUN_ID",
            "GRAPHICS_PREVIEW_RUN_ID",
            "ARCANE_SHIELD_RUN_ID",
        ):
            self.assertIn(f'{name}="${{{name}:-NOT_REQUIRED_NO_RUNTIME_CHANGES}}"', handoff)
            self.assertIn(f"run: ${name}", handoff)
            self.assertNotIn(f"actions/runs/${name}", handoff)


if __name__ == "__main__":
    unittest.main()
