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
            "index.html": '<!doctype html><html><head><title>Main fixture</title></head><body><main id="home-view" class="view active"></main><div class="intro" id="intro"></div><a class="menu-item" href="#library-section"><span>GAME LIBRARY</span><kbd>L</kbd></a></body></html>'.encode("utf-8"),
            "launcher.html": b'<!doctype html><html><head><title>Launcher</title></head><body class="nu-launcher-page nu-gateway-utility-active"><link rel="stylesheet" href="./nu-hex-gateway.css?v=old"><nav id="nu-hex-gateway"><button class="nu-gateway-trigger">N.U</button><span class="nu-gateway-hint">HINT</span><div class="nu-gateway-items"><button class="nu-gateway-item" data-action="back">BACK</button><button class="nu-gateway-item" data-action="menu">MENU</button><button class="nu-gateway-item" data-action="profile">PROFILE</button><button class="nu-gateway-item" data-action="casino">CASINO</button></div></nav><script src="./nu-hex-gateway.js"></script><script src="./nu-games.js"></script><script src="./nu-wallet.js"></script><link rel="stylesheet" href="./nu-world.css"></body></html>',
            "issue-mentor-demo.html": b'<!doctype html><html><head><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; script-src \'self\'; style-src \'unsafe-inline\'"><title>Issue Mentor</title></head><body><main>Mentor</main></body></html>',
            "build-info.json": json.dumps({"packageVersion": "1.0.0", "sourceCommit": "base-source"}).encode(),
        }
        for path, data in main_files.items():
            (main / path).write_bytes(data)
            (product / path).write_bytes(
                data if path != "build-info.json" else b'{"packageVersion":"1.0.0","sourceCommit":"old-source"}'
            )

        allowlist = product / ".github/security/publication-guard/runtime-allowlist.txt"
        allowlist.parent.mkdir(parents=True)
        allowlist.write_text("index.html\nlauncher.html\nissue-mentor-demo.html\nbuild-info.json\n", encoding="utf-8")

        hub = product / "pack-hub"
        hub.mkdir()
        (hub / "index.html").write_text(
            '<!doctype html><html><head><meta http-equiv="refresh" content="0;url=./main/index.html"><title>Hub</title></head>'
            '<body><a href="./main/index.html">Continue to Main</a><script>location.replace("./main/index.html")</script></body></html>',
            encoding="utf-8"
        )
        (hub / "pack-hub.js").write_text("fetch('./pack-registry.json');", encoding="utf-8")
        (hub / "pack-hub.css").write_text("body{margin:0}", encoding="utf-8")
        (hub / "pack-gate.js").write_text("/* fixture Gate */", encoding="utf-8")
        (hub / "pack-gate.css").write_text("/* fixture Gate styles */", encoding="utf-8")
        (product / "nu-page-transition.js").write_text("/* shared loader */", encoding="utf-8")
        (product / "nu-page-transition.css").write_text("/* shared loader styles */", encoding="utf-8")

        emergency_files = {
            "index.html": '<!doctype html><html><head><title>Emergency fixture</title></head><body><main id="home-view" class="view active"></main><div class="intro" id="intro"></div><a class="menu-item" href="#library-section"><span>GAME LIBRARY</span><kbd>L</kbd></a></body></html>'.encode("utf-8"),
            "launcher.html": b'<!doctype html><html><head><title>Emergency Launcher</title></head><body class="nu-launcher-page nu-gateway-utility-active"><nav id="nu-hex-gateway"><button class="nu-gateway-trigger">N.U</button><span class="nu-gateway-hint">HINT</span><div class="nu-gateway-items"><button class="nu-gateway-item" data-action="back">BACK</button><button class="nu-gateway-item" data-action="menu">MENU</button><button class="nu-gateway-item" data-action="profile">PROFILE</button></div></nav><script src="./nu-hex-gateway.js"></script></body></html>',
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
            '<!doctype html><html><head><title>Emergency wrapper</title></head><body><iframe src="./index.html"></iframe></body></html>', encoding="utf-8"
        )
        emergency_sha = commit_repo(emergency)
        main_sha = commit_repo(main)

        (product / "dual-pack-manifest.json").write_text(
            json.dumps({
                "schemaVersion": "NUGS-DUAL-PACK/1.0",
                "registryId": "TEST-DUAL-PACK",
                "runtimePolicy": "FULL_PAGE_NAVIGATION_ONE_ACTIVE_RUNTIME",
                "deploymentMode": "PUBLIC_QA_PREVIEW_ONLY",
                "canonicalTesterUrl": "https://example.invalid/index.html",
                "navigationUiPolicy": {
                    "packGateVisibility": "HOME_ONLY",
                    "gameLibraryMenuEntry": "OMITTED_GATEWAY_HOME_IS_RETURN_PATH",
                    "pageTransitionScope": "ALL_GENERATED_HTML_PAGES"
                },
                "main": {
                    "repository": "mobinabinshun-beep/Live-Pack",
                    "packCommit": main_sha,
                    "runtimeAllowlist": ".github/security/publication-guard/runtime-allowlist.txt",
                },
                "emergency": {
                    "repository": "mobinabinshun-beep/Emergency-Live-Pack",
                    "packCommit": emergency_sha,
                    "candidateStatus": "ACTIVE_TEST_CANDIDATE",
                    "deploymentMode": "PUBLIC_QA_PREVIEW_ONLY",
                    "ownerScopeAmendment": ["TEST-OWNER-SCOPE"],
                    "machineQaRunId": 101,
                    "integrityRunId": 102,
                },
            }), encoding="utf-8"
        )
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
                "--expected-emergency-file-count", "4",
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
            root_html = (output / "index.html").read_text().lower()
            self.assertFalse("<iframe" in root_html)
            self.assertIn("./main/index.html", root_html)
            self.assertTrue((output / "pack-gate.js").is_file(), "Active Emergency candidate must publish conditional Gate assets")
            self.assertTrue((output / "nu-page-transition.js").is_file())
            self.assertTrue((output / "nu-page-transition.css").is_file())
            main_home = (output / "main/index.html").read_text(encoding="utf-8")
            emergency_home = (output / "emergency/index.html").read_text(encoding="utf-8")
            self.assertIn('data-gate-scope="home-only"', main_home)
            self.assertIn('data-gate-scope="home-only"', emergency_home)
            self.assertNotIn("GAME LIBRARY", main_home)
            self.assertNotIn("GAME LIBRARY", emergency_home)
            self.assertIn("../nu-page-transition.js?v=" + product_sha, main_home)
            self.assertIn("../nu-page-transition.css?v=" + product_sha, main_home)
            self.assertIn("../nu-page-transition.js?v=" + product_sha, emergency_home)
            self.assertNotIn("nu-pack-gate-mount", (output / "main/launcher.html").read_text(encoding="utf-8"))
            self.assertNotIn("nu-pack-gate-mount", (output / "emergency/launcher.html").read_text(encoding="utf-8"))
            self.assertIn("nu-page-transition.js", (output / "main/launcher.html").read_text(encoding="utf-8"))
            self.assertIn("nu-page-transition.js", (output / "emergency/emergency-demo.html").read_text(encoding="utf-8"))
            mentor = (output / "main/issue-mentor-demo.html").read_text(encoding="utf-8")
            self.assertIn("style-src 'unsafe-inline' 'self'", mentor)
            self.assertIn("script-src 'self'", mentor)
            self.assertIn("nu-page-transition.js", mentor)
            self.assertIn("nu-page-transition.js", root_html)
            self.assertIn("nu-page-transition.js", (output / "404.html").read_text(encoding="utf-8"))
            launcher = (output / "main/launcher.html").read_text(encoding="utf-8")
            self.assertIn('id="nu-hex-gateway"', launcher)
            self.assertIn('src="./nu-hex-gateway.js?v=' + product_sha + '"', launcher)
            self.assertEqual(launcher.count('class="nu-gateway-item"'), 3)
            self.assertIn('nu-gateway-utility-active', launcher)
            self.assertIn('aria-label="Profile"', launcher)
            self.assertIn('👤 PROFILE', launcher)
            self.assertIn('📋 MENU', launcher)
            self.assertIn('🏠 HOME', launcher)
            self.assertLess(launcher.index('data-action="profile"'), launcher.index('data-action="menu"'))
            self.assertLess(launcher.index('data-action="menu"'), launcher.index('data-action="back"'))
            self.assertIn('href="./nu-hex-gateway.css?v=' + product_sha + '"', launcher)
            self.assertIn('src="./nu-games.js?v=' + product_sha + '"', launcher)
            self.assertIn('src="./nu-wallet.js?v=' + product_sha + '"', launcher)
            self.assertIn('href="./nu-world.css?v=' + product_sha + '"', launcher)
            self.assertTrue((output / "pack-registry.json").is_file())
            self.assertTrue((output / "main/pack-passport.json").is_file())
            emergency_launcher = (output / "emergency/launcher.html").read_text(encoding="utf-8")
            self.assertEqual(emergency_launcher.count('class="nu-gateway-item"'), 3)
            self.assertIn('nu-gateway-utility-active', emergency_launcher)
            self.assertIn('👤 PROFILE', emergency_launcher)
            self.assertIn('📋 MENU', emergency_launcher)
            self.assertIn('🏠 HOME', emergency_launcher)
            self.assertLess(emergency_launcher.index('data-action="profile"'), emergency_launcher.index('data-action="menu"'))
            self.assertLess(emergency_launcher.index('data-action="menu"'), emergency_launcher.index('data-action="back"'))
            self.assertTrue((output / "emergency/pack-passport.json").is_file())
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

    def test_fails_closed_when_main_manifest_pack_sha_is_stale(self):
        with tempfile.TemporaryDirectory() as temp:
            product, main, emergency, product_sha, main_sha, emergency_sha = self.fixture(Path(temp))
            manifest_path = product / "dual-pack-manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["main"]["packCommit"] = "0" * 40
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            subprocess.run(["git", "-C", str(product), "add", "dual-pack-manifest.json"], check=True)
            subprocess.run(["git", "-C", str(product), "commit", "-qm", "stale Main pin"], check=True)
            product_sha = subprocess.check_output(["git", "-C", str(product), "rev-parse", "HEAD"], text=True).strip()
            result = self.run_builder(product, main, emergency, Path(temp) / "site", product_sha, main_sha, emergency_sha)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("Main pack SHA differs from the owner-pinned manifest", result.stderr)

    def test_fails_closed_when_emergency_manifest_blob_is_tampered(self):
        with tempfile.TemporaryDirectory() as temp:
            product, main, emergency, product_sha, main_sha, emergency_sha = self.fixture(Path(temp))
            tampered = (emergency / "index.html").read_text(encoding="utf-8").replace("Emergency fixture", "Emergencx fixture")
            (emergency / "index.html").write_text(tampered, encoding="utf-8")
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
                    "navigationUiPolicy": {
                        "packGateVisibility": "HOME_ONLY",
                        "gameLibraryMenuEntry": "OMITTED_GATEWAY_HOME_IS_RETURN_PATH",
                        "pageTransitionScope": "ALL_GENERATED_HTML_PAGES"
                    },
                    "main": {
                        "repository": "mobinabinshun-beep/Live-Pack",
                        "packCommit": main_sha,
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
