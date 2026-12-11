from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("nugs_dual_pack_baseline", ROOT / "scripts" / "capture_dual_pack_baseline.py")
CAPTURE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(CAPTURE)


class DualPackBaselineCaptureTests(unittest.TestCase):
    def manifest(self):
        return {
            "schemaVersion": "NUGS-DUAL-PACK-SITE/1.0",
            "productSourceSha": "1" * 40,
            "mainPackSha": "2" * 40,
            "emergencyPackSha": "3" * 40,
            "files": {"index.html": "a" * 64, "main/index.html": "b" * 64},
        }

    def test_manifest_accepts_exact_dual_pack_identity_and_file_hashes(self):
        files = CAPTURE.validate_site_manifest(self.manifest())
        self.assertEqual(set(files), {"index.html", "main/index.html"})

    def test_manifest_rejects_bad_identity_or_hash(self):
        value = self.manifest()
        value["emergencyPackSha"] = "not-a-sha"
        with self.assertRaises(ValueError):
            CAPTURE.validate_site_manifest(value)
        value = self.manifest()
        value["files"]["index.html"] = "bad"
        with self.assertRaises(ValueError):
            CAPTURE.validate_site_manifest(value)

    def test_manifest_rejects_path_traversal_and_absolute_paths(self):
        for path in ("../outside.txt", "/etc/passwd", r"main\index.html"):
            value = self.manifest()
            value["files"] = {path: "a" * 64}
            with self.subTest(path=path), self.assertRaises(ValueError):
                CAPTURE.validate_site_manifest(value)

    def test_registry_and_passport_identity_must_match_manifest(self):
        manifest = self.manifest()
        registry = {
            "schemaVersion": "NUGS-DUAL-PACK/1.0",
            "productSourceSha": manifest["productSourceSha"],
            "packs": {
                "main": {"packCommit": manifest["mainPackSha"]},
                "emergency": {"packCommit": manifest["emergencyPackSha"]},
            },
        }
        CAPTURE.validate_registry(registry, manifest)
        registry["packs"]["emergency"]["packCommit"] = "4" * 40
        with self.assertRaises(ValueError):
            CAPTURE.validate_registry(registry, manifest)

    def test_local_references_resolve_from_their_pack_directory(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "main").mkdir()
            (root / "pack-gate.css").write_text("x", encoding="utf-8")
            (root / "main" / "index.html").write_text("x", encoding="utf-8")
            target = CAPTURE.local_reference_target(root, Path("main/index.html"), "../pack-gate.css")
            self.assertEqual(target, (root / "pack-gate.css").resolve())
            self.assertTrue(target.is_file())


if __name__ == "__main__":
    unittest.main()
