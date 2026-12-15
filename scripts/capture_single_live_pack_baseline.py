#!/usr/bin/env python3
"""Capture the exact single canonical Live-Pack currently served at the public root."""
from __future__ import annotations
import argparse, hashlib, json, re
from pathlib import Path, PurePosixPath
from urllib.error import HTTPError, URLError
from urllib.parse import quote, unquote, urlsplit
from urllib.request import Request, urlopen

ATTR = re.compile(r"""\b(?:src|href|poster|data)=["']([^"']+)["']""", re.I)
CSS_URL = re.compile(r"""url\(\s*["']?([^)"']+)["']?\s*\)""", re.I)

def safe_path(value: str) -> str:
    path = PurePosixPath(value)
    if not value or path.is_absolute() or "\\" in value or any(p in ("", ".", "..") for p in path.parts):
        raise ValueError("unsafe runtime path: " + repr(value))
    return path.as_posix()

def fetch(url: str):
    request = Request(url, headers={"User-Agent": "NUGS-Single-Live-Pack-Baseline/1.0"})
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

def local_target(root: Path, origin: Path, raw: str):
    raw = raw.strip().strip('"').strip("'")
    if not raw or raw.startswith(("#", "http:", "https:", "//", "data:", "blob:", "mailto:", "tel:", "javascript:")):
        return None
    path = unquote(urlsplit(raw).path)
    if not path:
        return None
    target = (root / path.lstrip("/")) if path.startswith("/") else (root / origin.parent / path)
    target = target.resolve()
    try:
        target.relative_to(root.resolve())
    except ValueError:
        return root.resolve() / "__OUTSIDE_ROOT_REFERENCE__" / target.name
    return target / "index.html" if target.is_dir() else target

def missing_local_references(root: Path) -> list[str]:
    missing: set[str] = set()
    for page in sorted(root.rglob("*.html")):
        html = page.read_text(encoding="utf-8", errors="replace")
        clean = re.sub(r"<script\b[^>]*>[\s\S]*?</script\s*>", "", html, flags=re.I)
        for raw in ATTR.findall(html) + CSS_URL.findall(clean):
            target = local_target(root, page.relative_to(root), raw)
            if target is not None and not target.is_file():
                try: label = target.relative_to(root.resolve()).as_posix()
                except ValueError: label = str(target)
                missing.add(f"{page.relative_to(root).as_posix()}: {label}")
    for css in sorted(root.rglob("*.css")):
        for raw in CSS_URL.findall(css.read_text(encoding="utf-8", errors="replace")):
            target = local_target(root, css.relative_to(root), raw)
            if target is not None and not target.is_file():
                try: label = target.relative_to(root.resolve()).as_posix()
                except ValueError: label = str(target)
                missing.add(f"{css.relative_to(root).as_posix()}: {label}")
    return sorted(missing)

def build_info_mismatch(source_bytes: bytes, served_bytes: bytes, expected_runtime_commit: str | None) -> str | None:
    try:
        source = json.loads(source_bytes.decode("utf-8"))
        served = json.loads(served_bytes.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as error:
        return "build-info.json: invalid JSON: " + str(error)
    dynamic_fields = {
        "buildId", "packSha", "packCommit", "runtimeRepository", "runtimeRef",
        "runtimeCommit", "deploymentMode", "runtimeMachineQa", "machineQaCommit",
        "machineQaRunIds"
    }
    source_stable = {key: value for key, value in source.items() if key not in dynamic_fields}
    served_stable = {key: value for key, value in served.items() if key not in dynamic_fields}
    if source_stable != served_stable:
        return "build-info.json: stable source fields differ from the served artifact"
    expected = expected_runtime_commit or served.get("runtimeCommit")
    if expected is None:
        return None
    if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-f]{40}", expected):
        return "build-info.json: expected runtime commit is not a full Git SHA"
    identity_keys = ("buildId", "packSha", "packCommit", "runtimeCommit")
    if any(served.get(key) != expected for key in identity_keys):
        return "build-info.json: served build/pack/runtime identity does not match the exact Live-Pack Main SHA"
    if served.get("runtimeRepository") != "mobinabinshun-beep/Live-Pack" or served.get("runtimeRef") != "main":
        return "build-info.json: served runtime is not canonical Live-Pack@main"
    qa = served.get("runtimeMachineQa")
    run_ids = qa.get("runIds") if isinstance(qa, dict) else None
    run_urls = qa.get("runUrls") if isinstance(qa, dict) else None
    if not isinstance(qa, dict) or qa.get("status") != "PASS" or qa.get("commit") != expected:
        return "build-info.json: exact-SHA runtime Machine QA evidence is missing"
    if not isinstance(run_ids, list) or len(run_ids) < 2 or not isinstance(run_urls, list) or len(run_urls) != len(run_ids):
        return "build-info.json: Machine QA run IDs/URLs are incomplete"
    if not isinstance(served.get("machineQaRunIds"), list) or any(run_id not in served["machineQaRunIds"] for run_id in run_ids):
        return "build-info.json: exact Machine QA run IDs are not exposed in the public identity"
    return None


def capture(base_url: str, output: Path, source_runtime: Path, expected_runtime_commit: str | None = None) -> dict:
    base = base_url.rstrip("/")
    site, headers = output / "site", output / "headers"
    site.mkdir(parents=True, exist_ok=True); headers.mkdir(parents=True, exist_ok=True)
    paths = sorted(safe_path(p.relative_to(source_runtime).as_posix()) for p in source_runtime.rglob("*") if p.is_file())
    if not paths: raise RuntimeError("canonical source runtime inventory is empty")
    missing, mismatches, served = [], [], 0
    for relative in paths:
        status, data, response_headers = fetch(base + "/" + quote(relative, safe="/"))
        write_headers(headers / (relative.replace("/", "_") + ".headers.json"), status, response_headers)
        if status == 404:
            target = output / "404-responses" / relative
            target.parent.mkdir(parents=True, exist_ok=True); target.write_bytes(data); missing.append(relative); continue
        if status != 200: raise RuntimeError(f"{relative} returned unexpected HTTP {status}")
        target = site / relative
        target.parent.mkdir(parents=True, exist_ok=True); target.write_bytes(data); served += 1
        source_bytes = (source_runtime / relative).read_bytes()
        if relative == "build-info.json":
            identity_error = build_info_mismatch(source_bytes, data, expected_runtime_commit)
            if identity_error: mismatches.append(identity_error)
        else:
            expected = hashlib.sha256(source_bytes).hexdigest()
            actual = hashlib.sha256(data).hexdigest()
            if actual != expected: mismatches.append(f"{relative}: expected {expected}, received {actual}")
    for required in ("index.html", "build-info.json", "health.txt", "pixel-art-studio.html"):
        if not (site / required).is_file(): raise RuntimeError("required canonical runtime file missing: " + required)
    build_info = json.loads((site / "build-info.json").read_text(encoding="utf-8"))
    (output / "served-root.html").write_bytes((site / "index.html").read_bytes())
    (output / "source-paths.txt").write_text("\n".join(paths) + "\n", encoding="utf-8")
    (output / "missing-public-paths.txt").write_text("\n".join(missing) + ("\n" if missing else ""), encoding="utf-8")
    (output / "hash-mismatches.txt").write_text("\n".join(mismatches) + ("\n" if mismatches else ""), encoding="utf-8")
    unresolved = missing_local_references(site)
    (output / "missing-local-references.txt").write_text("\n".join(unresolved) + ("\n" if unresolved else ""), encoding="utf-8")
    kind = "SERVED_SINGLE_LIVE_PACK_RUNTIME_WITH_GAPS" if missing or mismatches or unresolved else "SERVED_SINGLE_LIVE_PACK_RUNTIME"
    identity = {
        "baselineKind": kind, "runtimeRepository": "mobinabinshun-beep/Live-Pack", "runtimeRef": "main",
        "buildId": build_info.get("buildId"), "packSha": build_info.get("packSha"),
        "runtimeCommit": build_info.get("runtimeCommit"), "sourceCommit": build_info.get("sourceCommit"),
        "packageVersion": build_info.get("packageVersion"), "humanQa": build_info.get("humanQa"),
        "ownerProductApproval": build_info.get("ownerProductApproval")
    }
    (output / "build-identity.json").write_text(json.dumps(identity, indent=2) + "\n", encoding="utf-8")
    summary = {
        "baseline_kind": kind, "browser_evidence": "CHROMIUM_SINGLE_LIVE_PACK_HOME_STUDIO",
        "runtime_file_count": served, "source_file_count": len(paths), "missing_file_count": len(missing),
        "hash_mismatch_count": len(mismatches), "unresolved_reference_count": len(unresolved),
        "baseline_source_commit": build_info.get("sourceCommit", "UNKNOWN")
    }
    (output / "capture-summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    return summary

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", required=True); parser.add_argument("--output", required=True)
    parser.add_argument("--source-runtime", required=True)
    parser.add_argument("--expected-runtime-commit")
    args = parser.parse_args()
    print(json.dumps(capture(args.base_url, Path(args.output), Path(args.source_runtime), args.expected_runtime_commit), indent=2))

if __name__ == "__main__":
    main()
