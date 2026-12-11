#!/usr/bin/env python3
"""Capture the exact currently served NUGS dual-pack Pages site from its own manifest."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlsplit
from urllib.request import Request, urlopen


SHA40 = re.compile(r"^[0-9a-f]{40}$")
SHA64 = re.compile(r"^[0-9a-f]{64}$")
ATTR = re.compile(r"""\b(?:src|href|poster|data)=["']([^"']+)["']""", re.I)
CSS_URL = re.compile(r"""url\(\s*["']?([^)"']+)["']?\s*\)""", re.I)


def safe_relative_path(value: str) -> str:
    if not isinstance(value, str) or not value or "\\" in value:
        raise ValueError("invalid relative path")
    path = PurePosixPath(value)
    if path.is_absolute() or any(part in ("", ".", "..") for part in path.parts):
        raise ValueError("unsafe relative path: " + repr(value))
    return path.as_posix()


def validate_site_manifest(manifest: dict) -> dict[str, str]:
    if manifest.get("schemaVersion") != "NUGS-DUAL-PACK-SITE/1.0":
        raise ValueError("unsupported dual-pack site manifest")
    for key in ("productSourceSha", "mainPackSha", "emergencyPackSha"):
        if not SHA40.fullmatch(str(manifest.get(key, ""))):
            raise ValueError("invalid manifest identity: " + key)
    files = manifest.get("files")
    if not isinstance(files, dict) or not files:
        raise ValueError("site manifest has no file inventory")
    checked = {}
    for raw_path, digest in files.items():
        path = safe_relative_path(raw_path)
        if not SHA64.fullmatch(str(digest)):
            raise ValueError("invalid file digest: " + path)
        checked[path] = str(digest)
    return checked


def validate_registry(registry: dict, manifest: dict) -> None:
    if registry.get("schemaVersion") != "NUGS-DUAL-PACK/1.0":
        raise ValueError("unsupported pack registry")
    if registry.get("productSourceSha") != manifest["productSourceSha"]:
        raise ValueError("registry Product Source SHA does not match site manifest")
    packs = registry.get("packs") or {}
    if (packs.get("main") or {}).get("packCommit") != manifest["mainPackSha"]:
        raise ValueError("Main pack commit does not match site manifest")
    if (packs.get("emergency") or {}).get("packCommit") != manifest["emergencyPackSha"]:
        raise ValueError("Emergency pack commit does not match site manifest")


def local_reference_target(root: Path, origin: Path, raw: str) -> Path | None:
    raw = raw.strip().strip('"').strip("'")
    if not raw or raw.startswith(("#", "http:", "https:", "//", "data:", "blob:", "mailto:", "tel:", "javascript:")):
        return None
    parsed = urlsplit(raw)
    path = unquote(parsed.path)
    if not path:
        return None
    candidate = (root / path.lstrip("/")) if path.startswith("/") else (root / origin.parent / path)
    candidate = candidate.resolve()
    root_resolved = root.resolve()
    try:
        candidate.relative_to(root_resolved)
    except ValueError:
        return root_resolved / "__OUTSIDE_ROOT_REFERENCE__" / candidate.name
    if candidate.is_dir():
        candidate = candidate / "index.html"
    return candidate


def find_missing_local_references(root: Path) -> list[str]:
    missing: set[str] = set()
    for page in sorted(root.rglob("*.html")):
        html = page.read_text(encoding="utf-8", errors="replace")
        html_without_scripts = re.sub(r"<script\b[^>]*>[\s\S]*?</script\s*>", "", html, flags=re.I)
        for raw in ATTR.findall(html) + CSS_URL.findall(html_without_scripts):
            target = local_reference_target(root, page.relative_to(root), raw)
            if target is not None and not target.is_file():
                try:
                    label = target.relative_to(root.resolve()).as_posix()
                except ValueError:
                    label = str(target)
                missing.add(f"{page.relative_to(root).as_posix()}: {label}")
    for css in sorted(root.rglob("*.css")):
        content = css.read_text(encoding="utf-8", errors="replace")
        for raw in CSS_URL.findall(content):
            target = local_reference_target(root, css.relative_to(root), raw)
            if target is not None and not target.is_file():
                try:
                    label = target.relative_to(root.resolve()).as_posix()
                except ValueError:
                    label = str(target)
                missing.add(f"{css.relative_to(root).as_posix()}: {label}")
    return sorted(missing)


def fetch(url: str) -> tuple[int, bytes, dict[str, str]]:
    request = Request(url, headers={"User-Agent": "NUGS-Dual-Pack-Baseline/1.0"})
    try:
        with urlopen(request, timeout=30) as response:
            return response.status, response.read(), dict(response.headers.items())
    except HTTPError as error:
        return error.code, error.read(), dict(error.headers.items())
    except URLError as error:
        raise RuntimeError("public site fetch failed: " + str(error)) from error


def write_headers(path: Path, status: int, headers: dict[str, str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"status": status, "headers": headers}, indent=2) + "\n", encoding="utf-8")


def capture(base_url: str, output: Path) -> dict:
    base = base_url.rstrip("/")
    site = output / "site"
    headers_root = output / "headers"
    site.mkdir(parents=True, exist_ok=True)
    headers_root.mkdir(parents=True, exist_ok=True)

    status, manifest_bytes, response_headers = fetch(base + "/dual-pack-site-manifest.json")
    if status != 200:
        raise RuntimeError("dual-pack-site-manifest.json must return HTTP 200; got " + str(status))
    manifest = json.loads(manifest_bytes.decode("utf-8"))
    files = validate_site_manifest(manifest)
    (site / "dual-pack-site-manifest.json").write_bytes(manifest_bytes)
    write_headers(headers_root / "dual-pack-site-manifest.headers.json", status, response_headers)

    missing: list[str] = []
    mismatches: list[str] = []
    served = 1
    for relative, expected_hash in sorted(files.items()):
        status, data, response_headers = fetch(base + "/" + quote(relative, safe="/"))
        header_name = relative.replace("/", "_") + ".headers.json"
        write_headers(headers_root / header_name, status, response_headers)
        if status == 404:
            target = output / "404-responses" / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
            missing.append(relative)
            continue
        if status != 200:
            raise RuntimeError(f"{relative} returned unexpected HTTP {status}")
        target = site / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        served += 1
        actual_hash = hashlib.sha256(data).hexdigest()
        if actual_hash != expected_hash:
            mismatches.append(f"{relative}: expected {expected_hash}, received {actual_hash}")

    required = (
        "index.html",
        "pack-registry.json",
        "main/index.html",
        "main/build-info.json",
        "main/pack-passport.json",
        "emergency/pack-passport.json",
        "emergency/emergency-demo.html",
    )
    for relative in required:
        if not (site / relative).is_file():
            raise RuntimeError("required dual-pack identity/runtime file is missing: " + relative)

    registry = json.loads((site / "pack-registry.json").read_text(encoding="utf-8"))
    validate_registry(registry, manifest)
    main_passport = json.loads((site / "main/pack-passport.json").read_text(encoding="utf-8"))
    emergency_passport = json.loads((site / "emergency/pack-passport.json").read_text(encoding="utf-8"))
    if main_passport.get("packCommit") != manifest["mainPackSha"]:
        raise RuntimeError("Main passport SHA does not match site manifest")
    if emergency_passport.get("packCommit") != manifest["emergencyPackSha"]:
        raise RuntimeError("Emergency passport SHA does not match site manifest")

    build_info = json.loads((site / "main/build-info.json").read_text(encoding="utf-8"))
    root_index = site / "index.html"
    (output / "served-root.html").write_bytes(root_index.read_bytes())
    (output / "source-paths.txt").write_text(
        "\n".join(sorted([*files.keys(), "dual-pack-site-manifest.json"])) + "\n",
        encoding="utf-8",
    )
    (output / "missing-public-paths.txt").write_text("\n".join(missing) + ("\n" if missing else ""), encoding="utf-8")
    (output / "hash-mismatches.txt").write_text("\n".join(mismatches) + ("\n" if mismatches else ""), encoding="utf-8")
    unresolved = find_missing_local_references(site)
    (output / "missing-local-references.txt").write_text(
        "\n".join(unresolved) + ("\n" if unresolved else ""), encoding="utf-8"
    )

    if missing or mismatches or unresolved:
        baseline_kind = "SERVED_DUAL_PACK_RUNTIME_WITH_GAPS"
    else:
        baseline_kind = "SERVED_DUAL_PACK_RUNTIME"
    identity = {
        "baselineKind": baseline_kind,
        "productSourceSha": manifest["productSourceSha"],
        "mainPackSha": manifest["mainPackSha"],
        "emergencyPackSha": manifest["emergencyPackSha"],
        "mainPackId": main_passport.get("packId"),
        "emergencyPackId": emergency_passport.get("packId"),
        "mainVersion": registry["packs"]["main"].get("version"),
        "emergencyVersion": registry["packs"]["emergency"].get("version"),
        "mainMachineQaStatus": registry["packs"]["main"].get("machineQaStatus"),
        "emergencyMachineQaStatus": registry["packs"]["emergency"].get("machineQaStatus"),
        "emergencyAvailabilityStatus": registry["packs"]["emergency"].get("availabilityStatus"),
        "mainHumanQaStatus": registry["packs"]["main"].get("humanQaStatus"),
        "emergencyHumanQaStatus": registry["packs"]["emergency"].get("humanQaStatus"),
        "mainReleaseStatus": registry["packs"]["main"].get("releaseStatus"),
        "emergencyReleaseStatus": registry["packs"]["emergency"].get("releaseStatus"),
        "mainBuildSourceCommit": build_info.get("sourceCommit"),
    }
    (output / "build-identity.json").write_text(json.dumps(identity, indent=2) + "\n", encoding="utf-8")

    summary = {
        "baseline_kind": baseline_kind,
        "browser_evidence": "CHROMIUM_DUAL_PACK_HUB_MAIN_STUDIO_GATEPACK",
        "runtime_file_count": served,
        "source_file_count": len(files) + 1,
        "missing_file_count": len(missing),
        "hash_mismatch_count": len(mismatches),
        "unresolved_reference_count": len(unresolved),
        "baseline_source_commit": manifest["productSourceSha"],
    }
    (output / "capture-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    try:
        summary = capture(args.base_url, Path(args.output))
    except Exception as error:
        print("BLOCKED: " + str(error), file=sys.stderr)
        raise SystemExit(1)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
