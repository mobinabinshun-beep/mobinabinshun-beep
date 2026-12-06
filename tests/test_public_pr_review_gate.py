import importlib.util
import unittest
from pathlib import Path

SCRIPT=Path(".github/scripts/public_pr_review_gate.py")
spec=importlib.util.spec_from_file_location("gate",SCRIPT)
gate=importlib.util.module_from_spec(spec); spec.loader.exec_module(gate)

class PublicReviewGateTests(unittest.TestCase):
    def test_internal_paths_are_denied(self):
        for path in ["docs/operations/runbook.md","reports/a.json","infra/terraform/main.tf","private/decision.txt"]:
            parts={p.lower() for p in Path(path).parts}
            self.assertTrue(bool(parts & gate.DENIED_PARTS) or Path(path).suffix.lower() in gate.DENIED_SUFFIXES)

    def test_secret_patterns_detect_known_token_shapes(self):
        self.assertTrue(any(rx.search(b"ghp_" + b"abcdefghijklmnopqrstuvwxyz123456") for rx in gate.SECRET_PATTERNS))
        self.assertTrue(any(rx.search(b"-----BEGIN " + b"PRIVATE KEY-----") for rx in gate.SECRET_PATTERNS))

    def test_unknown_types_fail_closed(self):
        self.assertNotIn(".bin", gate.ALLOWED_SUFFIXES)

if __name__ == "__main__":
    unittest.main()
