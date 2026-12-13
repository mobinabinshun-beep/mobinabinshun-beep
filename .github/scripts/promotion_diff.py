#!/usr/bin/env python3
"""Fail-closed Product -> Live-Pack diff classifier.

Operational build identity fields are expected to differ between source and the
last promoted Live-Pack. They do not, by themselves, represent a runtime change.
Stable product/pack identity changes remain promotion-worthy.
"""
from __future__ import annotations

import argparse
import json
import subprocess
from pathlib import Path, PurePosixPath

RUNTIME_ALLOWLIST = {
    "index.html",
    "launcher.html",
    "nu-launcher.css",
    "nu-launcher.js",
    "pixel-art-studio.html",
    "nu-pixel-art-studio.js",
    "nu-studio-pro-tools.js",
    "nu-studio-layout.js",
    "nu-games.js",
    "nu-wallet.js",
    "nu-casino.js",
    "issue-mentor-demo.html",
    "demos/issue-mentor/issue-mentor-demo.js",
    "assets/nu-world-background.svg",
}
METADATA_ALLOWLIST = {"build-info.json"}
EXCLUDED = {
    "N.U-GAME-STUDIO-REPOSITORY-BOUNDARY-fa.md",
    "N.U-G.S-NAMING.md",
    "PRODUCT-NAMING-AUTHORITY.md",
}
NON_RUNTIME_PREFIXES = ("archive/", "docs/", "tests/")


def is_non_runtime_path(path: str) -> bool:
    return path.startswith(".github/") or path.startswith(NON_RUNTIME_PREFIXES) or path in EXCLUDED
VOLATILE_BUILD_INFO_KEYS = {
    "sourceCommit",
    "machineQaStatus",
    "machineQaRunIds",
    "humanQa",
    "ownerProductApproval",
    "baselineArchiveCommit",
    "candidateArchiveCommit",
    "deploymentStatus",
    "promotion",
    "releaseStatus",
    "machineRunId",
    "machineRunUrl",
    "humanQaStatus",
    "humanQaReportUrl",
    "ownerApprovalStatus",
    "displayStatus",
    "updatedAt",
}


def stable_projection(value):
    if isinstance(value, list):
        return [stable_projection(item) for item in value]
    if isinstance(value, dict):
        return {
            key: stable_projection(item)
            for key, item in value.items()
            if key not in VOLATILE_BUILD_INFO_KEYS
        }
    return value


def stable_build_info_changed(source_path: Path, live_path: Path) -> bool:
    source = json.loads(source_path.read_text(encoding="utf-8"))
    live = json.loads(live_path.read_text(encoding="utf-8"))
    return stable_projection(source) != stable_projection(live)


def git_tree(root: Path) -> dict[str, str]:
    raw = subprocess.check_output(
        ["git", "-C", str(root), "ls-tree", "-r", "-z", "HEAD"]
    )
    result = {}
    for entry in raw.split(b"\0"):
        if not entry:
            continue
        meta, raw_path = entry.split(b"\t", 1)
        _mode, kind, sha = meta.decode().split()
        if kind == "blob":
            result[raw_path.decode()] = sha
    return result


def runtime_allowlist(source_root: Path) -> set[str]:
    """Read the owner-reviewed runtime allowlist; keep a legacy fallback for isolated unit fixtures."""
    allowlist_path = source_root / ".github/security/publication-guard/runtime-allowlist.txt"
    if not allowlist_path.is_file():
        return set(RUNTIME_ALLOWLIST)
    paths = [
        line.strip()
        for line in allowlist_path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    if len(paths) != len(set(paths)):
        raise SystemExit("Duplicate paths in the approved runtime allowlist")
    for item in paths:
        path = PurePosixPath(item)
        if path.is_absolute() or ".." in path.parts or not path.parts:
            raise SystemExit("Unsafe path in the approved runtime allowlist: " + item)
    if "build-info.json" not in paths:
        raise SystemExit("Approved runtime allowlist must include build-info.json metadata")
    return set(paths) - METADATA_ALLOWLIST


def classify(source_root: Path, live_root: Path):
    source = git_tree(source_root)
    live = git_tree(live_root)
    runtime_paths = runtime_allowlist(source_root)
    allowed = runtime_paths | METADATA_ALLOWLIST

    for path in live:
        if is_non_runtime_path(path):
            continue
        if path not in source:
            raise SystemExit(
                "Live-Pack file absent from Product source; refusing destructive sync: "
                + path
            )

    runtime_changes = []
    stable_metadata_change = False
    operational_metadata_only = False
    unexpected = []

    for path, live_sha in live.items():
        if is_non_runtime_path(path) or path not in source:
            continue
        if source[path] == live_sha:
            continue
        if path == "build-info.json":
            if stable_build_info_changed(
                source_root / path, live_root / path
            ):
                stable_metadata_change = True
            else:
                operational_metadata_only = True
            continue
        if path not in runtime_paths:
            unexpected.append(path)
        else:
            runtime_changes.append(path)

    if unexpected:
        raise SystemExit(
            "Out-of-allow-list runtime differences: " + ", ".join(sorted(unexpected))
        )

    missing_source = sorted(path for path in allowed if path not in source)
    missing_live_metadata = sorted(path for path in METADATA_ALLOWLIST if path not in live)
    if missing_source or missing_live_metadata:
        missing = sorted(set(missing_source + missing_live_metadata))
        raise SystemExit("Allow-list path missing from required source/live metadata: " + ", ".join(missing))

    # New files are promotable only when the owner has explicitly added them
    # to the Product runtime allowlist. Existing Live-Pack files are never
    # silently deleted by this path.
    runtime_additions = sorted(path for path in runtime_paths if path not in live)
    runtime_changes.extend(runtime_additions)

    has_changes = bool(runtime_changes or stable_metadata_change)
    return {
        "has_changes": has_changes,
        "runtime_changes": sorted(runtime_changes),
        "stable_metadata_change": stable_metadata_change,
        "operational_metadata_only": operational_metadata_only,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--live", type=Path, required=True)
    parser.add_argument("--github-output", type=Path, required=True)
    parser.add_argument("--summary", type=Path, required=True)
    args = parser.parse_args()

    result = classify(args.source, args.live)
    with args.github_output.open("a", encoding="utf-8") as output:
        output.write("has_changes=" + str(result["has_changes"]).lower() + "\n")
        output.write(
            "runtime_change_count=" + str(len(result["runtime_changes"])) + "\n"
        )
        output.write(
            "stable_metadata_change="
            + str(result["stable_metadata_change"]).lower()
            + "\n"
        )

    with args.summary.open("a", encoding="utf-8") as summary:
        if result["has_changes"]:
            summary.write(
                "PROMOTION REQUIRED: "
                + ", ".join(result["runtime_changes"] or ["stable build identity"])
                + "\n"
            )
        elif result["operational_metadata_only"]:
            summary.write(
                "NO-OP: build-info.json differs only in operational provenance/QA/"
                "deployment fields; no runtime or stable pack-identity change exists. "
                "Promotion and deployment are skipped.\n"
            )
        else:
            summary.write(
                "NO-OP: no approved runtime or stable pack-identity differences. "
                "Promotion and deployment are skipped.\n"
            )

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
