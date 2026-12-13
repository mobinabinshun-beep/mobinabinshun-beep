#!/usr/bin/env python3
"""Fail-closed NUGS public-runtime packager. Never reads excluded management trees."""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import shutil
import sys
from pathlib import Path, PurePosixPath

TOOL_VERSION = "1.0.0"
CONTROL_DIRS = {".git", ".github"}
PROTECTED_DIRS = {
    "operations", "operation", "docs", "documentation", "archive", "archives", "tests",
    "reports", "report", "secrets", "secret", "private", "internal",
    "governance", "admin", "management", "quarantine", "backups", "backup",
}
EXACT_PROTECTED_FILES = {
    "N.U-G.S-NAMING.md",
    "PRODUCT-NAMING-AUTHORITY.md",
    "N.U-GAME-STUDIO-REPOSITORY-BOUNDARY-fa.md",
    "README.md",
    "LIVE-PACK-CONTRACT.md",
    "OWNER-SCOPE-ADDENDUM.md",
}
SUSPICIOUS_NAME = re.compile(
    r"(^|/)(?:\.env(?:\..*)?|.*(?:secret|credential|private[-_]?key|token[-_]?dump).*)$"
    r"|\.(?:pem|key|p12|pfx|keystore|tfstate|sqlite|db)$", re.I
)
SECRET_PATTERNS = [
    re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(rb"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    re.compile(rb"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(rb"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(rb"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
    re.compile(rb"(?i)authorization\s*:\s*bearer\s+[A-Za-z0-9._~+/=-]{20,}"),
]

class GuardError(Exception):
    pass

def load_allowlist(path: Path) -> set[str]:
    entries = set()
    for raw in path.read_text(encoding="utf-8").splitlines():
        item = raw.strip()
        if not item or item.startswith("#"):
            continue
        p = PurePosixPath(item)
        if p.is_absolute() or ".." in p.parts or str(p) != item or item in entries:
            raise GuardError("Invalid or duplicate allowlist entry")
        entries.add(item)
    if not entries:
        raise GuardError("Runtime allowlist is empty")
    return entries

def protected_reason(rel: str) -> str | None:
    p = PurePosixPath(rel)
    low = rel.lower()
    if any(part.lower() in CONTROL_DIRS for part in p.parts):
        return "control_metadata"
    if any(part.lower() in PROTECTED_DIRS for part in p.parts):
        return "protected_management_tree"
    if rel in EXACT_PROTECTED_FILES:
        return "protected_governance_document"
    if SUSPICIOUS_NAME.search(rel):
        return "sensitive_filename"
    return None

def package(source: Path, destination: Path, allowlist_path: Path) -> dict:
    source = source.resolve(strict=True)
    if not source.is_dir():
        raise GuardError("Source is not a directory")
    allow = load_allowlist(allowlist_path)
    found: set[str] = set()
    excluded: dict[str, str] = {}
    unexpected: list[str] = []
    symlinks: list[str] = []

    for item in sorted(source.rglob("*")):
        rel = item.relative_to(source).as_posix()
        # Do not traverse or read Git/GitHub control metadata or protected management trees.
        reason = protected_reason(rel)
        if reason:
            excluded[rel] = reason
            continue
        if item.is_symlink():
            symlinks.append(rel)
            continue
        if item.is_dir():
            continue
        if not item.is_file():
            unexpected.append(rel)
            continue
        found.add(rel)
        if rel not in allow:
            unexpected.append(rel)

    missing = sorted(allow - found)
    if symlinks:
        raise GuardError("Symlinks are forbidden (count=" + str(len(symlinks)) + ")")
    if missing:
        raise GuardError("Allowlisted runtime files missing: " + ", ".join(missing[:30]))
    if unexpected:
        raise GuardError("Unclassified files block publication (count=" + str(len(unexpected)) + ")")

    # Inspect only allowlisted product files. Never read excluded management files.
    for rel in sorted(allow):
        path = source / PurePosixPath(rel)
        try:
            data = path.read_bytes()
        except OSError:
            raise GuardError("Cannot read allowlisted file: " + rel)
        if b"\x00" in data[:8192]:
            continue
        for pattern in SECRET_PATTERNS:
            if pattern.search(data):
                raise GuardError("Potential credential detected in allowlisted runtime file: " + rel)

    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir(parents=True, exist_ok=True)
    hashes = {}
    for rel in sorted(allow):
        src = source / PurePosixPath(rel)
        dst = destination / PurePosixPath(rel)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        hashes[rel] = hashlib.sha256(dst.read_bytes()).hexdigest()

    output_files = {p.relative_to(destination).as_posix() for p in destination.rglob("*") if p.is_file()}
    if output_files != allow:
        raise GuardError("Output does not exactly match the runtime allowlist")
    return {
        "tool": "NUGS_PUBLICATION_GUARD",
        "version": TOOL_VERSION,
        "status": "PASS",
        "runtime_file_count": len(allow),
        "excluded_path_count": len(excluded),
        "excluded_by_reason": {reason: sum(1 for value in excluded.values() if value == reason) for reason in sorted(set(excluded.values()))},
        "sha256": hashes,
        "policy": "EXACT_ALLOWLIST_PLUS_FAIL_CLOSED_DENY_FILTER",
    }

def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Build a clean public runtime directory using a strict allowlist.")
    parser.add_argument("--source", required=True, type=Path)
    parser.add_argument("--destination", required=True, type=Path)
    parser.add_argument("--allowlist", required=True, type=Path)
    parser.add_argument("--report", type=Path)
    args = parser.parse_args(argv)
    try:
        report = package(args.source, args.destination, args.allowlist)
    except (GuardError, OSError) as exc:
        # Error messages contain paths and rule names only, never file contents or matched values.
        print(json.dumps({"tool":"NUGS_PUBLICATION_GUARD","version":TOOL_VERSION,"status":"BLOCK","reason":str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2
    encoded = json.dumps(report, ensure_ascii=False, indent=2)
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(encoded + "\n", encoding="utf-8")
    print(json.dumps({k:v for k,v in report.items() if k != "sha256"}, ensure_ascii=False))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
