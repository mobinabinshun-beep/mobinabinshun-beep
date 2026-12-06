import importlib.util
from pathlib import Path
import tempfile, subprocess, json

SCRIPT=Path(".github/scripts/public_pr_review_gate.py")
spec=importlib.util.spec_from_file_location("gate",SCRIPT)
gate=importlib.util.module_from_spec(spec); spec.loader.exec_module(gate)

def test_internal_paths_are_denied():
    for path in ["docs/operations/runbook.md","reports/a.json","infra/terraform/main.tf","private/decision.txt"]:
        parts={p.lower() for p in Path(path).parts}
        assert parts & gate.DENIED_PARTS or Path(path).suffix.lower() in gate.DENIED_SUFFIXES

def test_secret_patterns_detect_known_token_shapes():
    assert any(rx.search(b"ghp_abcdefghijklmnopqrstuvwxyz123456") for rx in gate.SECRET_PATTERNS)
    assert any(rx.search(b"-----BEGIN PRIVATE KEY-----") for rx in gate.SECRET_PATTERNS)

def test_unknown_types_fail_closed():
    assert ".bin" not in gate.ALLOWED_SUFFIXES
