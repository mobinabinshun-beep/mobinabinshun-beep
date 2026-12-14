import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GUARD_PATH = ROOT / ".github/security/publication-guard/publication_guard.py"
ALLOWLIST = ROOT / ".github/security/publication-guard/runtime-allowlist.txt"
MANIFEST = ROOT / "single-live-pack-manifest.json"
SPEC = importlib.util.spec_from_file_location("nugs_publication_guard", GUARD_PATH)
GUARD = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(GUARD)


class PublicationGuardContractTests(unittest.TestCase):
    def test_internal_tests_tree_is_excluded_and_never_reported(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "source"
            destination = root / "publish"
            source.mkdir()
            (source / "index.html").write_text("<h1>Candidate</h1>", encoding="utf-8")
            (source / "tests").mkdir()
            (source / "tests/private-test.py").write_text("PRIVATE_QA_CONTENT", encoding="utf-8")
            allowlist = root / "allowlist.txt"
            allowlist.write_text("index.html\n", encoding="utf-8")
            report = GUARD.package(source, destination, allowlist)
            self.assertEqual(report["status"], "PASS")
            self.assertIn("protected_management_tree", report["excluded_by_reason"])
            self.assertNotIn("PRIVATE_QA_CONTENT", json.dumps(report))
            self.assertNotIn("private-test.py", json.dumps(report))
            self.assertEqual([p.relative_to(destination).as_posix() for p in destination.rglob("*") if p.is_file()], ["index.html"])

    def test_current_world_svg_is_exactly_allowlisted_and_manifest_count_is_pinned(self):
        entries = GUARD.load_allowlist(ALLOWLIST)
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn("assets/nu-world-background.svg", entries)
        self.assertEqual(len(entries), len(set(entries)))
        self.assertEqual(len(entries), manifest["main"]["expectedRuntimeFileCount"])
        self.assertEqual(len(entries), 67)


if __name__ == "__main__":
    unittest.main()
