from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]


class BaselineWorkflowHeredocTests(unittest.TestCase):
    def test_python_heredoc_terminators_match_their_command_indentation(self):
        lines = (ROOT / ".github/workflows/capture-live-runtime-baseline.yml").read_text(encoding="utf-8").splitlines()
        starts = [i for i, line in enumerate(lines) if "python - <<'PY'" in line]
        self.assertTrue(starts)
        for start in starts:
            run_index = max(i for i in range(start) if lines[i].strip().startswith("run: |"))
            command_indent = len(lines[start]) - len(lines[start].lstrip())
            end = next(i for i in range(start + 1, len(lines)) if lines[i].strip() == "PY")
            end_indent = len(lines[end]) - len(lines[end].lstrip())
            self.assertGreaterEqual(command_indent, len(lines[run_index]) - len(lines[run_index].lstrip()) + 2)
            self.assertEqual(end_indent, command_indent)

    def test_served_baseline_uses_dual_pack_site_manifest_and_exact_pack_passports(self):
        workflow = (ROOT / ".github/workflows/capture-live-runtime-baseline.yml").read_text(encoding="utf-8")
        script = (ROOT / "scripts/capture_dual_pack_baseline.py").read_text(encoding="utf-8")
        self.assertIn("scripts/capture_dual_pack_baseline.py", workflow)
        self.assertIn("startsWith(steps.capture.outputs.baseline_kind, 'SERVED_')", workflow)
        self.assertIn("main/pixel-art-studio.html", workflow)
        self.assertIn("dual-pack-site-manifest.json", script)
        self.assertIn("main/pack-passport.json", script)
        self.assertIn("emergency/pack-passport.json", script)
        self.assertIn("packCommit", script)
        self.assertNotIn("snapshot/site/build-info.json", workflow)

    def test_public_404s_and_hash_mismatches_are_preserved_as_gaps(self):
        workflow = (ROOT / ".github/workflows/capture-live-runtime-baseline.yml").read_text(encoding="utf-8")
        script = (ROOT / "scripts/capture_dual_pack_baseline.py").read_text(encoding="utf-8")
        self.assertRegex(workflow, r"(?m)^\\s+run: \\|2?$")
        self.assertIn("missing-public-paths.txt", script)
        self.assertIn("404-responses", script)
        self.assertIn("hash-mismatches.txt", script)
        self.assertIn("missing-local-references.txt", script)
        self.assertIn("SERVED_DUAL_PACK_RUNTIME_WITH_GAPS", script)
        self.assertIn("HASH_MISMATCH_COUNT: ${{ steps.capture.outputs.hash_mismatch_count }}", workflow)
        self.assertIn("issueMentorDemoTest", workflow)
        self.assertIn("SKIPPED_404_OR_MISSING_ASSET", workflow)


if __name__ == "__main__":
    unittest.main()
