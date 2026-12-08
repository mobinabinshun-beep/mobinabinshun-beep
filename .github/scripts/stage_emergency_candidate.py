#!/usr/bin/env python3
"""Fail-closed staging for an exact Emergency candidate inside canonical Pages output."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import urllib.parse
import urllib.request
from pathlib import Path, PurePosixPath


def git_blob_sha(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + bytes([0]) + data).hexdigest()


def safe_path(raw: str) -> PurePosixPath:
    path = PurePosixPath(raw)
    if not raw or path.is_absolute() or any(part in ("", ".", "..") for part in raw.split("/")):
        raise ValueError(f"Unsafe manifest path: {raw!r}")
    if chr(92) in raw or chr(0) in raw:
        raise ValueError(f"Unsafe manifest path: {raw!r}")
    return path


def stage_candidate(source: Path, destination: Path, expected_commit: str,
                    expected_manifest_blob: str, expected_wrapper_blob: str) -> dict:
    source = source.resolve()
    if not all(len(x) == 40 and all(c in "0123456789abcdef" for c in x)
               for x in (expected_commit, expected_manifest_blob, expected_wrapper_blob)):
        raise ValueError("All three Emergency identity pins must be full lowercase 40-character SHAs.")

    actual_commit = subprocess.check_output(
        ["git", "-C", str(source), "rev-parse", "HEAD"], text=True
    ).strip()
    if actual_commit != expected_commit:
        raise ValueError(f"Emergency checkout mismatch: expected {expected_commit}, got {actual_commit}")

    manifest_path = source / "emergency-pack-manifest.json"
    wrapper_path = source / "emergency-demo.html"
    manifest_bytes = manifest_path.read_bytes()
    wrapper_bytes = wrapper_path.read_bytes()
    if git_blob_sha(manifest_bytes) != expected_manifest_blob:
        raise ValueError("Emergency manifest Git blob SHA mismatch.")
    if git_blob_sha(wrapper_bytes) != expected_wrapper_blob:
        raise ValueError("Emergency wrapper Git blob SHA mismatch.")

    manifest = json.loads(manifest_bytes)
    if manifest.get("schema") != "NUGS-EMERGENCY-PACK/1":
        raise ValueError("Unsupported Emergency manifest schema.")
    if manifest.get("packId") != "NUGS-EMERGENCY-LIVE-PACK" or manifest.get("temporary") is not True:
        raise ValueError("The source is not the temporary Emergency specimen.")
    if manifest.get("status") != "MANUAL-DEMO-CANDIDATE":
        raise ValueError("Emergency candidate status is not eligible for staging.")
    deployment = manifest.get("deployment") or {}
    if deployment.get("pages") != "CANONICAL-SAME-ORIGIN-ONLY":
        raise ValueError("Emergency Pages incident is not cleared for canonical same-origin staging.")
    if deployment.get("url") != "https://mobinabinshun-beep.github.io/mobinabinshun-beep/emergency/":
        raise ValueError("Emergency manifest does not declare the canonical /emergency/ target.")
    if deployment.get("blocker"):
        raise ValueError("Emergency manifest still declares an unresolved deployment blocker.")
    qa = manifest.get("qa") or {}
    if qa.get("manualBrowserQa") not in ("PENDING", "PASS"):
        raise ValueError("Emergency manual browser QA is failed or has an unknown state.")

    entries = manifest.get("files")
    if not isinstance(entries, list) or not entries or manifest.get("sourceFileCount") != len(entries):
        raise ValueError("Emergency manifest file inventory is incomplete.")
    paths = [safe_path(item.get("path", "")) for item in entries]
    if len(set(paths)) != len(paths):
        raise ValueError("Emergency manifest contains duplicate paths.")

    optional = manifest.get("missingOptionalAssets") or []
    optional_paths = {safe_path(item.get("path", "")) for item in optional}
    listed = set(paths)
    if listed & optional_paths:
        raise ValueError("An asset cannot be both required and declared missing-optional.")

    verified = 0
    payloads: list[tuple[PurePosixPath, bytes]] = []
    for item, relative in zip(entries, paths):
        candidate = source.joinpath(*relative.parts)
        if candidate.is_symlink() or not candidate.resolve().is_relative_to(source):
            raise ValueError(f"Manifest path escapes source tree: {relative}")
        if item.get("verify") is False:
            if str(relative) != ".nojekyll" or item.get("bytes") != 0 or item.get("gitBlobSha") != git_blob_sha(b""):
                raise ValueError(f"Unsupported unverified manifest entry: {relative}")
            data = b""
        else:
            data = candidate.read_bytes()
            if len(data) != item.get("bytes"):
                raise ValueError(f"Byte-size mismatch: {relative}")
            if git_blob_sha(data) != item.get("gitBlobSha"):
                raise ValueError(f"Git blob SHA mismatch: {relative}")
            verified += 1
        payloads.append((relative, data))

    for relative in optional_paths:
        candidate = source.joinpath(*relative.parts)
        if candidate.exists():
            raise ValueError(f"Manifest says optional asset is missing but it exists: {relative}")

    health_entry = next((data for relative, data in payloads if str(relative) == "health.txt"), None)
    if health_entry is None or b"status=ok" not in health_entry:
        raise ValueError("Emergency health probe is missing or not healthy.")

    if destination.name != "emergency" or destination.parent.name != "publish" or destination.is_symlink():
        raise ValueError("Destination must be exactly publish/emergency.")
    if destination.exists():
        shutil.rmtree(destination)
    destination.mkdir(parents=True, exist_ok=True)
    runtime_dir = destination / "runtime"
    runtime_dir.mkdir(parents=True, exist_ok=True)
    for relative, data in payloads:
        target = runtime_dir.joinpath(*relative.parts)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
    (runtime_dir / "emergency-pack-manifest.json").write_bytes(manifest_bytes)
    (destination / "index.html").write_bytes(wrapper_bytes)

    record = {
        "schema": "NUGS-CANONICAL-EMERGENCY-STAGE/1",
        "sourceRepository": "mobinabinshun-beep/Emergency-Live-Pack",
        "sourceCommit": actual_commit,
        "manifestGitBlobSha": expected_manifest_blob,
        "wrapperGitBlobSha": expected_wrapper_blob,
        "packVersion": manifest["packVersion"],
        "verifiedRuntimeFiles": verified,
        "manifestEntries": len(entries),
        "missingOptionalAssets": sorted(str(x) for x in optional_paths),
        "destination": "/emergency/",
    }
    (destination / "stage-record.json").write_text(
        json.dumps(record, ensure_ascii=False, indent=2) + chr(10), encoding="utf-8"
    )
    return record


def fetch_url_bytes(url: str) -> bytes:
    request = urllib.request.Request(url, headers={"Cache-Control": "no-cache"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def verify_published(base_url: str, expected_commit: str, expected_manifest_blob: str,
                     expected_wrapper_blob: str, fetcher=fetch_url_bytes) -> dict:
    parsed = urllib.parse.urlsplit(base_url)
    if (parsed.scheme, parsed.netloc, parsed.path) != (
        "https", "mobinabinshun-beep.github.io", "/mobinabinshun-beep/emergency/"
    ):
        raise ValueError("Public Emergency read-back must use the canonical same-origin /emergency/ URL.")

    def get(relative: str) -> bytes:
        return fetcher(urllib.parse.urljoin(base_url, relative))

    wrapper = get("index.html")
    if git_blob_sha(wrapper) != expected_wrapper_blob:
        raise ValueError("Published Emergency wrapper Git blob SHA mismatch.")
    record = json.loads(get("stage-record.json"))
    if record.get("sourceCommit") != expected_commit:
        raise ValueError("Published Emergency stage record source commit mismatch.")
    if record.get("manifestGitBlobSha") != expected_manifest_blob:
        raise ValueError("Published Emergency stage record manifest pin mismatch.")
    if record.get("wrapperGitBlobSha") != expected_wrapper_blob:
        raise ValueError("Published Emergency stage record wrapper pin mismatch.")

    manifest_bytes = get("runtime/emergency-pack-manifest.json")
    if git_blob_sha(manifest_bytes) != expected_manifest_blob:
        raise ValueError("Published Emergency manifest Git blob SHA mismatch.")
    manifest = json.loads(manifest_bytes)
    if manifest.get("schema") != "NUGS-EMERGENCY-PACK/1" or manifest.get("packId") != "NUGS-EMERGENCY-LIVE-PACK":
        raise ValueError("Published Emergency manifest identity mismatch.")
    if manifest.get("deployment", {}).get("pages") != "CANONICAL-SAME-ORIGIN-ONLY":
        raise ValueError("Published Emergency manifest does not authorize canonical same-origin staging.")
    verified = 0
    for item in manifest.get("files", []):
        relative = safe_path(item.get("path", ""))
        if item.get("verify") is False:
            if str(relative) != ".nojekyll" or item.get("bytes") != 0 or item.get("gitBlobSha") != git_blob_sha(b""):
                raise ValueError(f"Unsupported unverified manifest entry: {relative}")
            continue
        data = get("runtime/" + urllib.parse.quote(str(relative), safe="/"))
        if len(data) != item.get("bytes") or git_blob_sha(data) != item.get("gitBlobSha"):
            raise ValueError(f"Published Emergency runtime file failed integrity read-back: {relative}")
        verified += 1
    health = get("runtime/health.txt")
    if b"status=ok" not in health:
        raise ValueError("Published Emergency health probe is not healthy.")
    return {
        "status": "PUBLIC-READBACK-PASS",
        "sourceCommit": expected_commit,
        "manifestGitBlobSha": expected_manifest_blob,
        "wrapperGitBlobSha": expected_wrapper_blob,
        "verifiedRuntimeFiles": verified,
        "url": base_url,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path)
    parser.add_argument("--destination", type=Path)
    parser.add_argument("--expected-commit", required=True)
    parser.add_argument("--expected-manifest-blob", required=True)
    parser.add_argument("--expected-wrapper-blob", required=True)
    parser.add_argument("--verify-published-url")
    args = parser.parse_args()
    if args.verify_published_url:
        record = verify_published(args.verify_published_url, args.expected_commit,
                                  args.expected_manifest_blob, args.expected_wrapper_blob)
    else:
        if not args.source or not args.destination:
            parser.error("--source and --destination are required for staging.")
        record = stage_candidate(args.source, args.destination, args.expected_commit,
                                 args.expected_manifest_blob, args.expected_wrapper_blob)
    print(json.dumps(record, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
