import hashlib
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "build_same_origin_gate_pack.py"
SPEC = importlib.util.spec_from_file_location("gate_builder", SCRIPT)
BUILDER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUILDER)

MAIN_SHA = "1" * 40
SOURCE_SHA = "2" * 40
CANDIDATE_SHA = "3" * 40
CANDIDATE_ID = "NUGS-EMERGENCY-L2-TEST"


def blob_sha(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def write(path, content):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if isinstance(content, bytes):
        path.write_bytes(content)
    else:
        path.write_text(content, encoding="utf-8")
    return path


class SameOriginGatePackTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.main = self.base / "publish"
        self.emergency = self.base / "emergency-source"
        self.product = self.base / "product"
        self.main.mkdir()
        self.emergency.mkdir()
        (self.product / "pack-hub").mkdir(parents=True)
        write(self.product / "pack-hub" / "pack-gate.js", "// gate")
        write(self.product / "pack-hub" / "pack-gate.css", "/* gate */")
        write(self.product / "pack-hub" / "pack-gate-entry.js", "// entry")
        write(self.main / "index.html", '<!doctype html><html><head></head><body><header><button id="menu-open">MENU</button></header><main id="home-view" class="view active"></main></body></html>')
        write(self.main / "build-info.json", json.dumps({
            "packCommit": MAIN_SHA,
            "runtimeMachineQa": {"status": "PASS", "commit": MAIN_SHA},
        }))

        runtime = {
            "index.html": '<!doctype html><html><head></head><body><header><button id="menu-open">MENU</button></header><main id="home-view" class="view active"></main></body></html>',
            "health.txt": "status=ok\n",
            "build-info.json": json.dumps({
                "identityId": CANDIDATE_ID,
                "machineQaStatus": "PENDING",
                "humanQa": "PENDING",
                "ownerProductApproval": "PENDING",
            }),
            "exchange.html": '<!doctype html><html><head></head><body><script>navigator.serviceWorker.register("./nu-exchange-sw.js");</script></body></html>',
            "nu-exchange-sw.js": 'const CACHE_NAME = "nu-emergency-exchange-offline-v1";',
        }
        entries = []
        for rel, content in runtime.items():
            raw = content.encode("utf-8")
            write(self.emergency / rel, raw)
            entries.append({"path": rel, "bytes": len(raw), "gitBlobSha": blob_sha(raw), "verify": True})
        write(self.emergency / ".github" / "workflows" / "deploy-emergency-pages.yml",
              'name: Emergency Pages deployment disabled\njobs:\n  guard:\n    runs-on: ubuntu-latest\n    steps:\n      - run: echo "Emergency Pages deployment is disabled"\n')
        write(self.emergency / "CANDIDATE-CHANGE-SUMMARY-fa.md", "summary")
        write(self.emergency / "MANUAL-QA-CHECKLIST-fa.md", "checklist")
        write(self.emergency / "emergency-demo.html", "<iframe src='index.html'></iframe>")

        self.candidate_manifest = {
            "status": "MANUAL-DEMO-CANDIDATE",
            "candidateIdentityId": CANDIDATE_ID,
            "candidateVersion": "v1",
            "packVersion": "v1",
            "runtimeRefreshSourceCommit": SOURCE_SHA,
            "publicGatePackAllowed": True,
            "publicTesterRouteAllowed": True,
            "localOnlyGatePackAllowed": False,
            "publicDeploymentAllowed": False,
            "candidateLifecycle": {
                "publicGatePackAllowed": True,
                "localOnlyGatePackAllowed": False,
                "promotionEligible": False,
            },
            "deployment": {
                "publicGatePackAllowed": True,
                "publicTesterRouteAllowed": True,
                "localOnlyGatePackAllowed": False,
                "publicDeploymentAllowed": False,
                "pages": "UNAUTHORIZED-DEPLOYMENT-INCIDENT-OPEN",
                "productCanonicalGatePack": {
                    "allowed": True,
                    "route": "SAME_ORIGIN_PRODUCT_CANONICAL_HOME_ONLY",
                    "standaloneEmergencyPagesAllowed": False,
                    "directEmergencyUrlAllowed": False,
                },
            },
            "dataModel": {
                "saveKey": "nu-emergency-world-save-v1",
                "settingsKey": "nu-emergency-settings-v1",
                "shopGuideSeenKey": "nu-emergency-shop-guide-seen",
                "healthKey": "nu-emergency-health-records-v1",
                "launcherCalibrationKey": "nu-emergency-launcher-calibration-v1",
                "launcherPreferencesKey": "nu-emergency-launcher-preferences-v1",
                "motionLevelKey": "nu-emergency-motion-level-v1",
                "randomGamesKey": "nu-emergency-random-games-v1",
                "exchangeCacheKey": "nu_emergency_exchange_cache_v3",
                "exchangePreferencesKey": "nu_emergency_exchange_chart_preferences_v1",
                "exchangeCooldownKey": "nu_emergency_exchange_cooldown_until_v1",
                "exchangeTransferLockKey": "nu_emergency_exchange_transfer_locked_v1",
                "exchangeAnnotationsKey": "nu_emergency_exchange_chart_annotations_v1",
                "serviceWorkerCachePrefix": "nu-emergency-exchange-offline-",
                "browserLocalOnly": True,
                "serverAuthoritativeWallet": False,
                "playerDataCopied": False,
                "crossDeviceSync": False,
            },
            "files": entries,
            "sourceFileCount": len(entries),
            "missingOptionalAssets": [],
        }
        write(self.emergency / "emergency-pack-manifest.json", json.dumps(self.candidate_manifest))
        self.product_manifest = {
            "main": {
                "packCommit": MAIN_SHA,
                "sourceCommit": SOURCE_SHA,
                "machineQaRunIds": [101, 102],
            },
            "emergency": {
                "candidateStatus": "ACTIVE",
                "candidateId": CANDIDATE_ID,
                "candidateVersion": "v1",
                "packCommit": CANDIDATE_SHA,
                "sourceRuntimeCommit": SOURCE_SHA,
                "machineQaStatus": "PASS",
                "integrityStatus": "PASS",
                "noDeployGuardStatus": "PASS",
                "machineQaRunId": 201,
                "integrityRunId": 202,
                "noDeployGuardRunId": 203,
                "reportUrl": "https://github.com/example/report.md",
            },
            "gatePack": {
                "status": "ACTIVE",
                "homeOnly": True,
                "mainDefault": True,
                "singleDeployment": True,
                "noIframe": True,
                "oneRuntimeAtATime": True,
            },
            "publicNavigation": {
                "packGateVisibility": "ACTIVE_HOME_ONLY",
                "emergencyRoute": "GATE_PACK_ONLY",
            },
        }
        self.evidence = {
            "candidateCommit": CANDIDATE_SHA,
            "machineQa": {"status": "success", "runId": 201, "headSha": CANDIDATE_SHA, "url": "https://github.com/example/actions/runs/201"},
            "integrity": {"status": "success", "runId": 202, "headSha": CANDIDATE_SHA, "url": "https://github.com/example/actions/runs/202"},
            "noDeployGuard": {"status": "success", "runId": 203, "headSha": CANDIDATE_SHA, "url": "https://github.com/example/actions/runs/203"},
        }
        self.product_manifest_path = write(self.base / "product-manifest.json", json.dumps(self.product_manifest))
        self.evidence_path = write(self.base / "evidence.json", json.dumps(self.evidence))

    def tearDown(self):
        self.temp.cleanup()

    def args(self):
        return SimpleNamespace(
            main_root=str(self.main),
            emergency_root=str(self.emergency),
            product_root=str(self.product),
            product_manifest=str(self.product_manifest_path),
            evidence=str(self.evidence_path),
            out=str(self.main),
            report=None,
        )

    def rebuild_manifest(self):
        write(self.emergency / "emergency-pack-manifest.json", json.dumps(self.candidate_manifest))

    def test_active_candidate_builds_one_same_origin_slot(self):
        report = BUILDER.build(self.args())
        registry = json.loads((self.main / "qa-pack-registry.json").read_text())
        passport = json.loads((self.main / "emergency" / "pack-passport.json").read_text())
        main_html = (self.main / "index.html").read_text()
        emergency_html = (self.main / "emergency" / "index.html").read_text()
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(registry["emergency"]["packCommit"], CANDIDATE_SHA)
        self.assertEqual(passport["candidateCommit"], CANDIDATE_SHA)
        self.assertEqual(passport["packCommit"], CANDIDATE_SHA)
        self.assertIn("nu_emergency_", " ".join(registry["emergency"]["storagePrefixes"]))
        self.assertIn("nu-emergency-exchange-offline-", registry["emergency"]["cachePrefixes"])
        self.assertIn('id="nu-pack-gate-mount"', main_html)
        self.assertIn("./pack-gate.js", main_html)
        self.assertIn('id="nu-pack-gate-mount"', emergency_html)
        self.assertIn("./pack-gate-entry.js", emergency_html)
        self.assertNotIn("<iframe", emergency_html.lower())
        self.assertFalse((self.main / "emergency" / "emergency-demo.html").exists())
        self.assertTrue((self.main / "emergency" / "qa" / "index.html").is_file())
        self.assertTrue((self.main / "emergency" / "qa" / "MANUAL-QA-CHECKLIST-fa.md").is_file())
        self.assertIn(CANDIDATE_ID, (self.main / "emergency" / "qa" / "index.html").read_text())

    def test_inactive_candidate_fails_closed(self):
        self.product_manifest["emergency"]["candidateStatus"] = "PARKED"
        write(self.product_manifest_path, json.dumps(self.product_manifest))
        with self.assertRaises(ValueError):
            BUILDER.build(self.args())
        self.assertFalse((self.main / "emergency").exists())

    def test_candidate_file_hash_mismatch_fails(self):
        write(self.emergency / "health.txt", "status=corrupt\n")
        with self.assertRaises(ValueError):
            BUILDER.build(self.args())

    def test_emergency_pages_deploy_permission_fails(self):
        write(self.emergency / ".github" / "workflows" / "deploy-emergency-pages.yml",
              "permissions:\n  pages: write\n")
        with self.assertRaises(ValueError):
            BUILDER.build(self.args())

    def test_main_emergency_namespace_collision_fails(self):
        self.candidate_manifest["dataModel"]["emergencySaveNamespace"] = "nu-world-save-v1"
        self.rebuild_manifest()
        with self.assertRaises(ValueError):
            BUILDER.build(self.args())

    def test_evidence_from_another_candidate_sha_fails(self):
        self.evidence["candidateCommit"] = "4" * 40
        write(self.evidence_path, json.dumps(self.evidence))
        with self.assertRaises(ValueError):
            BUILDER.build(self.args())


if __name__ == "__main__":
    unittest.main()
