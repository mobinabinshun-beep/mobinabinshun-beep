#!/usr/bin/env python3
"""Fail-closed PR gate for public Product changes. Emits redacted results only."""
from __future__ import annotations
import argparse, json, re, subprocess, sys
from pathlib import PurePosixPath

DENIED_PARTS = {
    "docs", "documentation", "reports", "report", "archive", "archives",
    "operations", "operation", "management", "governance", "infrastructure",
    "infra", "private", "secrets", "secret", "internal", "quarantine",
    "backups", "backup",
}
DENIED_SUFFIXES = {".md", ".markdown", ".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx", ".rtf"}
SECRET_PATTERNS = [
    re.compile(rb"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    re.compile(rb"\bgithub_pat_[A-Za-z0-9_]{20,}\b"),
    re.compile(rb"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(rb"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(rb"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
    re.compile(rb"(?i)authorization\s*:\s*bearer\s+[A-Za-z0-9._~+/=-]{20,}"),
    re.compile(rb"(?i)(?:password|client_secret|api[_-]?key)\s*[:=]\s*['\"][^'\"]{12,}"),
]
ALLOWED_SUFFIXES = {".js", ".mjs", ".cjs", ".html", ".css", ".json", ".svg", ".png", ".jpg", ".jpeg", ".webp", ".txt", ".xml", ".yml", ".yaml", ".sh", ".py"}

def run(*args):
    return subprocess.check_output(args, stderr=subprocess.DEVNULL)

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--base", required=True)
    p.add_argument("--head", required=True)
    p.add_argument("--repo", default=".")
    p.add_argument("--pr-body-file", required=True)
    p.add_argument("--report", required=True)
    a=p.parse_args()
    root=a.repo
    changed=run("git","-C",root,"diff","--name-only",f"{a.base}...{a.head}").decode().splitlines()
    blocked_path=0
    unknown_type=0
    secret_hits=0
    for name in changed:
        path=PurePosixPath(name)
        lowparts={part.lower() for part in path.parts}
        if lowparts & DENIED_PARTS or path.suffix.lower() in DENIED_SUFFIXES:
            blocked_path += 1
            continue
        if path.suffix.lower() not in ALLOWED_SUFFIXES and path.name not in {".nojekyll"}:
            unknown_type += 1
            continue
        try:
            data=run("git","-C",root,"show",f"{a.head}:{name}")
        except subprocess.CalledProcessError:
            continue
        if b"\x00" in data[:8192]:
            continue
        if any(rx.search(data) for rx in SECRET_PATTERNS):
            secret_hits += 1
    body=open(a.pr_body_file,encoding="utf-8").read()
    # Only public-safe requirement IDs and test identifiers are allowed here; no private document excerpts.
    req=re.search(r"(?im)^Requirement-IDs:\s*(.+)$",body)
    tests=re.search(r"(?im)^Tests:\s*(.+)$",body)
    traceability_missing=int(not req or not req.group(1).strip() or not tests or not tests.group(1).strip())
    result={
      "tool":"NUGS_PUBLIC_PR_REVIEW_GATE",
      "version":"1.0.0",
      "status":"BLOCK" if blocked_path or unknown_type or secret_hits or traceability_missing else "PASS",
      "changed_file_count":len(changed),
      "blocked_path_count":blocked_path,
      "unclassified_file_count":unknown_type,
      "potential_secret_file_count":secret_hits,
      "missing_traceability_count":traceability_missing,
      "policy":"FAIL_CLOSED_REDACTED_PUBLIC_RESULT",
    }
    with open(a.report,"w",encoding="utf-8") as f: json.dump(result,f,indent=2)
    print(json.dumps(result))
    return 2 if result["status"]=="BLOCK" else 0

if __name__=="__main__":
    raise SystemExit(main())
