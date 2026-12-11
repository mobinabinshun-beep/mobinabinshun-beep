import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "build_dual_pack_site.py"


def blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def commit_repo(root: Path) -> str:
    subprocess.run(["git", "init", "-q", str(root)], check=True)
    subprocess.run(["git", "-C", str(root), "config", "user.name", "NUGS QA"], check=True)
    subprocess.run(["git", "-C", str(root), "config", "user.email", "qa@nugs.invalid"], check=True)
    subprocess.run(["git", "-C", str(root), "add", "."], check=True)
    subprocess.run(["git", "-C", str(root), "commit", "-qm", "fixture"], check=True)
    return subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()


class DualPackBuildTests(unittest.TestCase):
    def fixture(self, root: Path):
        product = root / "product"
        main = root / "main"
        emergency = root / "emergency"
        for directory in (product, main, emergency):
            directory.mkdir()

        main_files = {
            "index.html": b"<title>Main fixture</title>",
            "launcher.html": b"<title>Main Launcher</title>",
            "pixel-art-studio.html": b"<title>Main Studio</title>",
            "build-info.json": json.dumps({"packageVersion": "1.0.0", "sourceCommit": "base-source"}).encode(),
        }
        for path, data in main_files.items():
            (main / path).write_bytes(data)
            product_data = b'{"packageVersion":"1.0.0","sourceCommit":"old-source"}' if path == "build-info.json" else data
            (product / path).write_bytes(product_data)

        allowlist = product / ".github/security/publication-guard/runtime-allowlist.txt"
        allowlist.parent.mkdir(parents=True)
        allowlist.write_text("index.html\nlauncher.html\npixel-art-studio.html\nbuild-info.json\n", encoding="utf-8")

        hub = product / "pack-hub"
        hub.mkdir()
        (hub / "index.html").write_text(
            '<!doctype html><script src="./pack-hub.js"></script><link href="./pack-hub.css">'
            '<meta name="registry" content="pack-registry.json"><main id="pack-list"></main>', encoding="utf-8"
        )
        (hub / "pack-hub.js").write_text("fetch('./pack-registry.json');", encoding="utf-8")
        (hub / "pack-hub.css").write_text("body{margin:0}", encoding="utf-8")

        emergency_files = {
            "index.html": b"<title>Emergency fixture</title>",
            "build-info.json": b'{"version":"E1"}',
            "health.txt": b"OK\n",
        }
        for path, data in emergency_files.items():
            (emergency / path).write_bytes(data)
        entries = [
            {"path": path, "gitBlobSha": blob_sha(data), "bytes": len(data), "verify": True}
            for path, data in emergency_files.items()
        ]
        (emergency / "emergency-pack-manifest.json").write_text(
            json.dumps({
                "schema": "NUGS-EMERGENCY-PACK/1",
                "packId": "NUGS-EMERGENCY-LIVE-PACK",
                "packVersion": "E1",
                "sourceRuntimeCommit": "base-source",
                "sourceFileCount": len(entries),
                "files": entries,
            }), encoding="utf-8"
        )
        (emergency / "emergency-demo.html").write_text(
            '<!doctype html><iframe src="./index.html"></iframe>', encoding="utf-8"
        )
        emergency_sha = commit_repo(emergency)

        (product / "dual-pack-manifest.json").write_text(
            json.dumps({
                "schemaVersion": "NUGS-DUAL-PACK/1.0",
                "registryId": "TEST-DUAL-PACK",
                "runtimePolicy": "FULL_PAGE_NAVIGATION_ONE_ACTIVE_RUNTIME",
                "deploymentMode": "PUBLIC_QA_PREVIEW_ONLY",
                "canonicalTesterUrl": "https://example.invalid/index.html",
                "main": {
                    "repository": "mobinabinshun-beep/Live-Pack",
                    "runtimeAllowlist": ".github/security/publication-guard/runtime-allowlist.txt",
                },
                "emergency": {
                    "repository": "mobinabinshun-beep/Emergency-Live-Pack",
                    "packCommit": emergency_sha,
                    "machineQaRunId": 101,
                    "integrityRunId": 102,
                },
            }), encoding="utf-8"
        )
        main_sha = commit_repo(main)
        product_sha = commit_repo(product)
        return product, main, emergency, product_sha, main_sha, emergency_sha

    def run_builder(self, product, main, emergency, output, product_sha, main_sha, emergency_sha):
        return subprocess.run(
            [
                sys.executable, str(SCRIPT),
                "--product-source", str(product),
                "--main-source", str(main),
                "--emergency-source", str(emergency),
                "--output", str(output),
                "--product-source-sha", product_sha,
                "--main-pack-sha", main_sha,
                "--emergency-pack-sha", emergency_sha,
                "--main-machine-run-id", "201",
                "--main-validation-run-id", "202",
                "--expected-main-file-count", "4",
                "--expected-emergency-file-count", "3",
            ],
            text=True, capture_output=True,
        )

    def test_builds_two_separate_packs_and_one_navigation_only_hub(self):
        with tempfile.TemporaryDirectory() as temp:
            product, main, emergency, product_sha, main_sha, emergency_sha = self.fixture(Path(temp))
            output = Path(temp) / "site"
            result = self.run_builder(product, main, emergency, output, product_sha, main_sha, emergency_sha)
            self.assertEqual(result.returncode, 0, result.stderr + result.stdout)
            self.assertTrue((output / "index.html").is_file())
            self.assertTrue((output / "main/index.html").is_file())
            self.assertTrue((output / "emergency/emergency-demo.html").is_file())
            self.assertTrue((output / "pack-registry.json").is_file())
            registry = json.loads((output / "pack-registry.json").read_text())
            self.assertEqual(registry["packs"]["main"]["packCommit"], main_sha)
            self.assertEqual(registry["packs"]["emergency"]["packCommit"], emergency_sha)
            self.assertEqual(registry["packs"]["main"]["entry"], "./main/index.html")
            self.assertEqual(registry["packs"]["emergency"]["entry"], "./emergency/emergency-demo.html")
            self.assertEqual(registry["packs"]["main"]["humanQaStatus"], "PENDING")
            self.assertEqual(registry["packs"]["emergency"]["releaseStatus"], "QA ONLY · NOT PRODUCTION")
            self.assertFalse("<iframe" in (output / "index.html").read_text().lower())
            self.assertTrue((output / "main/pack-passport.json").is_file())
            self.assertTrue((output / "emergency/pack-passport.json").is_file())
            for alias, target in {
                "launcher.html": "./main/launcher.html",
                "pixel-art-studio.html": "./main/pixel-art-studio.html",
            }.items():
                alias_html = (output / alias).read_text(encoding="utf-8")
                self.assertIn("url=" + target, alias_html)
                self.assertIn('href="' + target + '"', alias_html)
                self.assertNotIn("nu-launcher.js", alias_html)
                self.assertNotIn("<script", alias_html.lower())
            self.assertTrue((output / "dual-pack-site-manifest.json").is_file())

    def test_fails_closed_when_main_runtime_differs_from_product_candidate(self):
        with tempfile.TemporaryDirectory() as temp:
            product, main, emergency, product_sha, main_sha, emergency_sha = self.fixture(Path(temp))
            (product / "index.html").write_text("<title>unexpected product runtime</title>")
            subprocess.run(["git", "-C", str(product), "add", "index.html"], check=True)
            subprocess.run(["git", "-C", str(product), "commit", "-qm", "drift"], check=True)
            product_sha = subprocess.check_output(["git", "-C", str(product), "rev-parse", "HEAD"], text=True).strip()
            result = self.run_builder(product, main, emergency, Path(temp) / "site", product_sha, main_sha, emergency_sha)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Product/Main runtime drift: index.html", result.stderr)

    def test_fails_closed_when_emergency_manifest_blob_is_tampered(self):
        with tempfile.TemporaryDirectory() as temp:
            product, main, emergency, product_sha, main_sha, emergency_sha = self.fixture(Path(temp))
            (emergency / "index.html").write_text("<title>Emergencx fixture</title>")
            subprocess.run(["git", "-C", str(emergency), "add", "index.html"], check=True)
            subprocess.run(["git", "-C", str(emergency), "commit", "-qm", "tamper"], check=True)
            emergency_sha = subprocess.check_output(["git", "-C", str(emergency), "rev-parse", "HEAD"], text=True).strip()
            (product / "dual-pack-manifest.json").write_text(
                json.dumps({
                    "schemaVersion": "NUGS-DUAL-PACK/1.0",
                    "registryId": "TEST-DUAL-PACK",
                    "runtimePolicy": "FULL_PAGE_NAVIGATION_ONE_ACTIVE_RUNTIME",
                    "deploymentMode": "PUBLIC_QA_PREVIEW_ONLY",
                    "canonicalTesterUrl": "https://example.invalid/index.html",
                    "main": {
                        "repository": "mobinabinshun-beep/Live-Pack",
                        "runtimeAllowlist": ".github/security/publication-guard/runtime-allowlist.txt",
                    },
                    "emergency": {
                        "repository": "mobinabinshun-beep/Emergency-Live-Pack",
                        "packCommit": emergency_sha,
                        "machineQaRunId": 101,
                        "integrityRunId": 102,
                    },
                }), encoding="utf-8"
            )
            subprocess.run(["git", "-C", str(product), "add", "dual-pack-manifest.json"], check=True)
            subprocess.run(["git", "-C", str(product), "commit", "-qm", "pin tampered candidate"], check=True)
            product_sha = subprocess.check_output(["git", "-C", str(product), "rev-parse", "HEAD"], text=True).strip()
            result = self.run_builder(product, main, emergency, Path(temp) / "site", product_sha, main_sha, emergency_sha)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Emergency Git blob mismatch: index.html", result.stderr)


if __name__ == "__main__":
    unittest.main()
