from __future__ import annotations
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("nugs_single_live_pack_baseline", ROOT / "scripts" / "capture_single_live_pack_baseline.py")
CAPTURE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(CAPTURE)


class SingleLivePackBaselineCaptureTests(unittest.TestCase):
    def test_safe_path_rejects_traversal_and_accepts_runtime_paths(self):
        self.assertEqual(CAPTURE.safe_path("random-games.html"), "random-games.html")
        for value in ("../outside.txt", "/etc/passwd", r"assets\secret.svg"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                CAPTURE.safe_path(value)

    def test_local_references_resolve_from_the_root_pack(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / "assets").mkdir()
            (root / "assets" / "x.svg").write_text("<svg/>", encoding="utf-8")
            target = CAPTURE.local_target(root, Path("index.html"), "./assets/x.svg")
            self.assertEqual(target, (root / "assets" / "x.svg").resolve())
            self.assertTrue(target.is_file())

    def test_capture_records_missing_new_file_without_failing_the_previous_baseline(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            source = root / "source"
            output = root / "snapshot"
            source.mkdir()
            files = {
                "index.html": "<a href='./pixel-art-studio.html'>Studio</a>",
                "build-info.json": json.dumps({"sourceCommit": "1" * 40, "packageVersion": "0.5.8"}),
                "health.txt": "ok",
                "pixel-art-studio.html": "<canvas></canvas>",
                "random-games.html": "<h1>new feature</h1>",
            }
            for name, body in files.items():
                (source / name).write_text(body, encoding="utf-8")
            def fake_fetch(url):
                name = url.rsplit("/", 1)[-1]
                if name == "random-games.html":
                    return 404, b"not found", {}
                return 200, files[name].encode("utf-8"), {"content-type": "text/plain"}
            with patch.object(CAPTURE, "fetch", side_effect=fake_fetch):
                summary = CAPTURE.capture("https://example.invalid", output, source)
            self.assertEqual(summary["source_file_count"], 5)
            self.assertEqual(summary["runtime_file_count"], 4)
            self.assertEqual(summary["missing_file_count"], 1)
            self.assertEqual(summary["baseline_kind"], "SERVED_SINGLE_LIVE_PACK_RUNTIME_WITH_GAPS")
            self.assertEqual((output / "missing-public-paths.txt").read_text().strip(), "random-games.html")


if __name__ == "__main__":
    unittest.main()
