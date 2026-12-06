import importlib.util
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / ".github" / "scripts" / "stage_emergency_candidate.py"
SPEC = importlib.util.spec_from_file_location("stage_emergency_candidate", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class EmergencyStageTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.source = self.root / "source"
        self.source.mkdir()
        subprocess.run(["git", "init", "-q", str(self.source)], check=True)
        subprocess.run(["git", "-C", str(self.source), "config", "user.email", "qa@example.invalid"], check=True)
        subprocess.run(["git", "-C", str(self.source), "config", "user.name", "QA"], check=True)
        (self.source / "index.html").write_bytes(b"<!doctype html><title>Emergency</title>")
        (self.source / "health.txt").write_text("status=ok\\n", encoding="utf-8")
        (self.source / "emergency-demo.html").write_text("<!doctype html><iframe src='./index.html'></iframe>", encoding="utf-8")
        (self.source / ".nojekyll").write_bytes(b"")
        self.manifest = {
            "schema": "NUGS-EMERGENCY-PACK/1",
            "packId": "NUGS-EMERGENCY-LIVE-PACK",
            "packVersion": "TEST-SNAPSHOT",
            "temporary": True,
            "status": "MANUAL-DEMO-CANDIDATE",
            "sourceFileCount": 3,
            "files": [
                {"path": "index.html", "bytes": (self.source / "index.html").stat().st_size,
                 "gitBlobSha": MODULE.git_blob_sha((self.source / "index.html").read_bytes()), "verify": True},
                {"path": "health.txt", "bytes": (self.source / "health.txt").stat().st_size,
                 "gitBlobSha": MODULE.git_blob_sha((self.source / "health.txt").read_bytes()), "verify": True},
                {"path": ".nojekyll", "bytes": 0, "gitBlobSha": MODULE.git_blob_sha(b""), "verify": False},
            ],
            "missingOptionalAssets": [],
            "deployment": {
                "pages": "CANONICAL-SAME-ORIGIN-ONLY",
                "url": "https://mobinabinshun-beep.github.io/mobinabinshun-beep/emergency/",
                "blocker": "",
            },
            "qa": {"manualBrowserQa": "PENDING"},
        }
        (self.source / "emergency-pack-manifest.json").write_text(
            json.dumps(self.manifest, sort_keys=True), encoding="utf-8"
        )
        subprocess.run(["git", "-C", str(self.source), "add", "."], check=True)
        subprocess.run(["git", "-C", str(self.source), "commit", "-qm", "fixture"], check=True)
        self.commit = subprocess.check_output(
            ["git", "-C", str(self.source), "rev-parse", "HEAD"], text=True
        ).strip()
        self.manifest_sha = MODULE.git_blob_sha((self.source / "emergency-pack-manifest.json").read_bytes())
        self.wrapper_sha = MODULE.git_blob_sha((self.source / "emergency-demo.html").read_bytes())
        self.destination = self.root / "publish" / "emergency"

    def tearDown(self):
        self.temp.cleanup()

    def stage(self, **overrides):
        args = {
            "expected_commit": self.commit,
            "expected_manifest_blob": MODULE.git_blob_sha((self.source / "emergency-pack-manifest.json").read_bytes()),
            "expected_wrapper_blob": MODULE.git_blob_sha((self.source / "emergency-demo.html").read_bytes()),
        }
        args.update(overrides)
        return MODULE.stage_candidate(self.source, self.destination, **args)

    def test_exact_pinned_candidate_stages(self):
        record = self.stage()
        self.assertEqual(record["verifiedRuntimeFiles"], 2)
        self.assertTrue((self.destination / "runtime" / "index.html").is_file())
        self.assertTrue((self.destination / "index.html").is_file())
        self.assertTrue((self.destination / "stage-record.json").is_file())

    def test_unresolved_pages_incident_fails_closed(self):
        self.manifest["deployment"]["pages"] = "UNAUTHORIZED-DEPLOYMENT-INCIDENT-OPEN"
        (self.source / "emergency-pack-manifest.json").write_text(json.dumps(self.manifest), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "incident is not cleared"):
            self.stage()

    def test_wrong_commit_pin_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "checkout mismatch"):
            self.stage(expected_commit="0" * 40)

    def test_wrong_manifest_pin_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "manifest Git blob SHA mismatch"):
            self.stage(expected_manifest_blob="0" * 40)

    def test_path_traversal_is_rejected(self):
        self.manifest["files"][0]["path"] = "../outside.txt"
        (self.source / "emergency-pack-manifest.json").write_text(json.dumps(self.manifest), encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Unsafe manifest path"):
            self.stage()

    def test_public_readback_verifies_wrapper_manifest_and_every_runtime_file(self):
        record = self.stage()
        base = "https://mobinabinshun-beep.github.io/mobinabinshun-beep/emergency/"
        def fetcher(url):
            relative = url.removeprefix(base)
            return (self.destination / relative).read_bytes()
        result = MODULE.verify_published(
            base, self.commit,
            MODULE.git_blob_sha((self.source / "emergency-pack-manifest.json").read_bytes()),
            self.wrapper_sha, fetcher=fetcher
        )
        self.assertEqual(result["status"], "PUBLIC-READBACK-PASS")
        self.assertEqual(result["verifiedRuntimeFiles"], 2)

    def test_public_readback_rejects_wrong_host(self):
        with self.assertRaisesRegex(ValueError, "canonical same-origin"):
            MODULE.verify_published(
                "https://Emergency-Live-Pack.github.io/emergency/",
                self.commit, self.manifest_sha, self.wrapper_sha,
                fetcher=lambda _url: b""
            )

    def test_public_readback_rejects_tampered_runtime_file(self):
        self.stage()
        (self.destination / "runtime" / "index.html").write_text("tampered", encoding="utf-8")
        base = "https://mobinabinshun-beep.github.io/mobinabinshun-beep/emergency/"
        def fetcher(url):
            return (self.destination / url.removeprefix(base)).read_bytes()
        with self.assertRaisesRegex(ValueError, "failed integrity read-back"):
            MODULE.verify_published(
                base, self.commit,
                MODULE.git_blob_sha((self.source / "emergency-pack-manifest.json").read_bytes()),
                self.wrapper_sha, fetcher=fetcher
            )

    def test_unverified_entry_is_restricted_to_empty_nojekyll_blob(self):
        entry = next(item for item in self.manifest["files"] if item["path"] == ".nojekyll")
        entry["gitBlobSha"] = "0" * 40
        (self.source / "emergency-pack-manifest.json").write_text(
            json.dumps(self.manifest), encoding="utf-8"
        )
        with self.assertRaisesRegex(ValueError, "Unsupported unverified manifest entry"):
            self.stage()

    def test_unhealthy_probe_is_rejected(self):
        health = b"status=failed\\n"
        (self.source / "health.txt").write_bytes(health)
        entry = next(item for item in self.manifest["files"] if item["path"] == "health.txt")
        entry["bytes"] = len(health)
        entry["gitBlobSha"] = MODULE.git_blob_sha(health)
        (self.source / "emergency-pack-manifest.json").write_text(
            json.dumps(self.manifest), encoding="utf-8"
        )
        with self.assertRaisesRegex(ValueError, "health probe is missing or not healthy"):
            self.stage()

    def test_changed_runtime_file_is_rejected(self):
        (self.source / "index.html").write_text("tampered", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Byte-size mismatch|Git blob SHA mismatch"):
            self.stage()


if __name__ == "__main__":
    unittest.main()
