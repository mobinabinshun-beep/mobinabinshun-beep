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

    def test_served_baseline_uses_single_pack_allowlist_and_root_routes(self):
        workflow = (ROOT / ".github/workflows/capture-live-runtime-baseline.yml").read_text(encoding="utf-8")
        script = (ROOT / "scripts/capture_single_live_pack_baseline.py").read_text(encoding="utf-8")
        self.assertIn("scripts/capture_single_live_pack_baseline.py", workflow)
        self.assertIn("--source-runtime", workflow)
        self.assertIn("--expected-runtime-commit", workflow)
        self.assertIn("single-live-pack-manifest.json", workflow)
        self.assertIn("base+\"/pixel-art-studio.html\"", workflow)
        self.assertIn("base+\"/issue-mentor-demo.html\"", workflow)
        self.assertIn("SERVED_SINGLE_LIVE_PACK_RUNTIME", script)
        self.assertIn("runtimeRepository", script)
        self.assertNotIn("dual-pack-site-manifest.json", script)
        self.assertNotIn("emergency/pack-passport.json", script)

    def test_public_404s_and_hash_mismatches_are_preserved_as_gaps(self):
        workflow = (ROOT / ".github/workflows/capture-live-runtime-baseline.yml").read_text(encoding="utf-8")
        script = (ROOT / "scripts/capture_single_live_pack_baseline.py").read_text(encoding="utf-8")
        self.assertIn("missing-public-paths.txt", script)
        self.assertIn("404-responses", script)
        self.assertIn("hash-mismatches.txt", script)
        self.assertIn("missing-local-references.txt", script)
        self.assertIn("SERVED_SINGLE_LIVE_PACK_RUNTIME_WITH_GAPS", script)
        self.assertIn("HASH_MISMATCH_COUNT: ${{ steps.capture.outputs.hash_mismatch_count }}", workflow)
        self.assertIn('HASH_MISMATCH_DETAILS="$(cat snapshot/hash-mismatches.txt)"', workflow)
        self.assertIn("- Hash mismatch details:", workflow)
        self.assertIn("issueMentorDemoTest", workflow)
        self.assertIn("SKIPPED_404_OR_MISSING_ASSET", workflow)


    def test_baseline_capture_is_serialized_to_prevent_archive_push_races(self):
        workflow = (ROOT / ".github/workflows/capture-live-runtime-baseline.yml").read_text(encoding="utf-8")
        self.assertIn("group: nu-public-runtime-baseline", workflow)
        self.assertIn("cancel-in-progress: true", workflow)

if __name__ == "__main__":
    unittest.main()
