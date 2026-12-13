#!/usr/bin/env python3
"""Build a fail-closed, same-origin NUGS dual-pack QA site.

The hub performs full-page navigation. It never loads either runtime in the
background, and the two pack trees remain separately pinned and verifiable.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path, PurePosixPath


def git_head(root: Path) -> str:
    return subprocess.check_output(
        ["git", "-C", str(root), "rev-parse", "HEAD"], text=True
    ).strip()


def git_blob_sha(data: bytes) -> str:
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def safe_source_file(root: Path, relative: str) -> Path:
    pure = PurePosixPath(relative)
    if pure.is_absolute() or not pure.parts or ".." in pure.parts:
        raise ValueError(f"unsafe pack path: {relative}")
    candidate = root.joinpath(*pure.parts)
    if candidate.is_symlink() or not candidate.is_file():
        raise ValueError(f"missing, non-file or symlink pack asset: {relative}")
    resolved_root = root.resolve()
    resolved = candidate.resolve()
    if not resolved.is_relative_to(resolved_root):
        raise ValueError(f"pack asset escapes source root: {relative}")
    return candidate


def copy_exact(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, destination)


def read_json(path: Path) -> dict:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"expected JSON object: {path}")
    return value



def version_local_runtime_assets(path: Path, version: str) -> None:
    if not path.is_file():
        return
    html = path.read_text(encoding="utf-8")
    assets = ("nu-page-transition.css", "nu-page-transition.js", "nu-hex-gateway.css", "nu-hex-gateway.js", "nu-interaction-core.js", "nu-controller-pointer.js", "nu-launcher.js", "nu-games.js", "nu-wallet.js", "nu-player-ui.js", "nu-world.css", "nu-arcane-shield.css", "nu-pixel-art-studio.js", "nu-background-engine.js", "nu-graphics-runtime.js", "pack-gate.css", "pack-gate.js")
    for asset in assets:
        pattern = re.compile(r'((?:src|href)=")([^"]*' + re.escape(asset) + r')(?:\?[^"]*)?(")')
        html = pattern.sub(lambda match: match.group(1) + match.group(2) + "?v=" + version + match.group(3), html)
    path.write_text(html, encoding="utf-8")


def normalize_gateway_navigation(path: Path, version: str) -> None:
    if not path.is_file():
        return
    html = path.read_text(encoding="utf-8")
    match = re.search(r'<nav id="nu-hex-gateway"[^>]*>[\s\S]*?</nav>', html)
    if not match:
        return
    block = match.group(0)
    trigger = re.search(r'<button class="nu-gateway-trigger"[^>]*>[\s\S]*?</button>', block)
    hint = re.search(r'<span class="nu-gateway-hint"[^>]*>[\s\S]*?</span>', block)
    if not trigger or not hint:
        raise SystemExit(f"Gateway trigger/hint missing from {path.name}")
    nav = ('<nav id="nu-hex-gateway" aria-label="N.U in-pack navigation gateway">\n'
        + trigger.group(0) + '\n' + hint.group(0) + '\n'
        + '<div class="nu-gateway-items">\n'
        + '<button class="nu-gateway-item" type="button" data-action="profile" aria-label="Profile"><span>👤 PROFILE</span></button>\n'
        + '<button class="nu-gateway-item" type="button" data-action="menu" aria-label="List / Menu"><span>📋 MENU</span></button>\n'
        + '<button class="nu-gateway-item" type="button" data-action="back" aria-label="Home"><span>🏠 HOME</span></button>\n'
        + '</div>\n</nav>')
    html = html[:match.start()] + nav + html[match.end():]
    path.write_text(html, encoding="utf-8")
    version_local_runtime_assets(path, version)




def inject_standalone_gateway(path: Path, version: str) -> None:
    if not path.is_file():
        return
    html = path.read_text(encoding="utf-8")
    if 'id="nu-hex-gateway"' in html:
        return
    if "nu-hex-gateway.css" not in html:
        html = html.replace("</head>", '<link rel="stylesheet" href="./nu-hex-gateway.css">\n</head>', 1)
    if 'class="nu-gateway-scrim"' not in html:
        html = html.replace("</body>", '<div class="nu-gateway-scrim" aria-hidden="true"></div>\n</body>', 1)
    nav = (
        '<nav id="nu-hex-gateway" aria-label="N.U in-page navigation gateway">\n'
        '<button class="nu-gateway-trigger" type="button" aria-expanded="false" aria-label="Open N.U navigation gateway">'
        '<svg viewBox="0 0 58 58" role="img" aria-hidden="true"><polygon class="hex-core" points="16,3 42,3 55,29 42,55 16,55 3,29"/>'
        '<polygon class="hex-inner" points="18,9 40,9 49,29 40,49 18,49 9,29"/><text class="hex-mark" x="29" y="32" text-anchor="middle">N.U</text></svg></button>\n'
        '<span class="nu-gateway-hint">PROFILE · MENU · HOME</span>\n'
        '<div class="nu-gateway-items">\n'
        '<button class="nu-gateway-item" type="button" data-action="profile"><span>👤 PROFILE</span></button>\n'
        '<button class="nu-gateway-item" type="button" data-action="menu"><span>📋 MENU</span></button>\n'
        '<button class="nu-gateway-item" type="button" data-action="back"><span>🏠 HOME</span></button>\n'
        '</div>\n</nav>'
    )
    scripts = (
        '<script src="./nu-interaction-core.js"></script>\n'
        '<script src="./nu-controller-pointer.js"></script>\n'
        '<script src="./nu-hex-gateway.js"></script>\n'
    )
    html = html.replace("</body>", nav + "\n" + scripts + "</body>", 1)
    path.write_text(html, encoding="utf-8")
    version_local_runtime_assets(path, version)


def remove_gateway_from_launcher(path: Path) -> None:
    if not path.is_file():
        return
    html = path.read_text(encoding="utf-8")
    html = re.sub(r'<div class="nu-gateway-scrim"[^>]*></div>', '', html)
    html = re.sub(r'<nav id="nu-hex-gateway"[^>]*>[\s\S]*?</nav>', '', html)
    html = re.sub(r'<script src="./nu-hex-gateway\.js[^"]*"></script>', '', html)
    path.write_text(html, encoding="utf-8")




def remove_game_library_menu_item(path: Path) -> None:
    if not path.is_file():
        return
    html = path.read_text(encoding="utf-8")
    pattern = re.compile(
        r'<a\b(?=[^>]*class="menu-item")(?=[^>]*href="#library-section")[^>]*>[\s\S]*?</a>\s*',
        re.IGNORECASE,
    )
    html, removed = pattern.subn("", html)
    if removed > 1:
        raise SystemExit(f"Duplicate Game Library menu destinations found in {path}")
    if re.search(r'<a\b[^>]*href="#library-section"[^>]*>[\s\S]*?GAME LIBRARY', html, re.IGNORECASE):
        raise SystemExit(f"Game Library menu destination was not removed from {path}")
    path.write_text(html, encoding="utf-8")


def inject_page_transition(path: Path, asset_prefix: str, version: str) -> None:
    if not path.is_file():
        return
    html = path.read_text(encoding="utf-8")
    css_href = f'{asset_prefix}nu-page-transition.css?v={version}'
    js_src = f'{asset_prefix}nu-page-transition.js?v={version}'
    if "nu-page-transition.css" not in html:
        link = f'<link rel="stylesheet" href="{css_href}">\n'
        if "</head>" not in html:
            raise SystemExit(f"Page transition stylesheet insertion point missing from {path}")
        html = html.replace("</head>", link + "</head>", 1)
    if "nu-page-transition.js" not in html:
        script = f'<script src="{js_src}" defer></script>\n'
        if "</head>" not in html:
            raise SystemExit(f"Page transition script insertion point missing from {path}")
        html = html.replace("</head>", script + "</head>", 1)

    # Respect restrictive page CSPs while allowing only same-origin shared assets.
    csp = re.compile(
        r'(<meta\s+http-equiv="Content-Security-Policy"\s+content=")(.*?)(")',
        re.IGNORECASE | re.DOTALL,
    )
    match = csp.search(html)
    if match:
        directives = [part.strip() for part in match.group(2).split(";") if part.strip()]
        for name in ("script-src", "style-src"):
            directive = next((item for item in directives if item.split()[0].lower() == name), None)
            if directive is None:
                directives.append(name + " 'self'")
            elif "'self'" not in directive.split()[1:]:
                directives[directives.index(directive)] = directive + " 'self'"
        html = html[:match.start(2)] + "; ".join(directives) + html[match.end(2):]
    path.write_text(html, encoding="utf-8")


def inject_transition_into_tree(root: Path, site_root: Path, version: str) -> None:
    for page in sorted(root.rglob("*.html")):
        relative = page.relative_to(site_root)
        depth = len(relative.parent.parts)
        prefix = "../" * depth if depth else "./"
        inject_page_transition(page, prefix, version)

def inject_pack_gate(path: Path, version: str) -> None:
    html = path.read_text(encoding="utf-8")
    if not re.search(r'<main id="home-view"[^>]*>', html):
        raise SystemExit(f"Pack Home mount missing from {path}")
    if 'id="nu-pack-gate-mount"' not in html:
        intro = re.search(r'<div class="intro" id="intro">', html)
        if intro:
            html = html[:intro.start()] + '<div id="nu-pack-gate-mount" hidden data-gate-scope="home-only" aria-hidden="true" inert></div>\n' + html[intro.start():]
        else:
            html = html.replace("</body>", '<div id="nu-pack-gate-mount" hidden data-gate-scope="home-only" aria-hidden="true" inert></div>\n</body>', 1)
    if "../pack-gate.css" not in html:
        html = html.replace("</head>", '<link rel="stylesheet" href="../pack-gate.css">\n</head>', 1)
    if "../pack-gate.js" not in html:
        if "</body>" not in html:
            raise SystemExit(f"Pack Gate script insertion point missing from {path}")
        html = html.replace("</body>", '<script src="../pack-gate.js" defer></script>\n</body>', 1)
    path.write_text(html, encoding="utf-8")
    version_local_runtime_assets(path, version)

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--product-source", type=Path, required=True)
    parser.add_argument("--main-source", type=Path, required=True)
    parser.add_argument("--emergency-source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--product-source-sha", required=True)
    parser.add_argument("--main-pack-sha", required=True)
    parser.add_argument("--emergency-pack-sha", required=True)
    parser.add_argument("--main-machine-run-id", type=int, required=True)
    parser.add_argument("--main-validation-run-id", type=int, required=True)
    parser.add_argument("--expected-main-file-count", type=int)
    parser.add_argument("--expected-emergency-file-count", type=int)
    args = parser.parse_args()

    product = args.product_source.resolve()
    main_source = args.main_source.resolve()
    emergency_source = args.emergency_source.resolve()
    output = args.output.resolve()

    for label, root, expected in (
        ("Product", product, args.product_source_sha),
        ("Main Live-Pack", main_source, args.main_pack_sha),
        ("Emergency Live-Pack", emergency_source, args.emergency_pack_sha),
    ):
        actual = git_head(root)
        if actual != expected:
            raise SystemExit(f"{label} SHA mismatch: expected {expected}, got {actual}")

    if output.exists():
        shutil.rmtree(output)
    output.mkdir(parents=True)
    transition_js = safe_source_file(product, "nu-page-transition.js")
    transition_css = safe_source_file(product, "nu-page-transition.css")
    if not transition_js.read_bytes() or not transition_css.read_bytes():
        raise SystemExit("shared page-transition assets must be present and non-empty")
    copy_exact(transition_js, output / "nu-page-transition.js")
    copy_exact(transition_css, output / "nu-page-transition.css")

    config = read_json(product / "dual-pack-manifest.json")
    if config.get("schemaVersion") != "NUGS-DUAL-PACK/1.0":
        raise SystemExit("unsupported dual-pack manifest schema")
    if config.get("runtimePolicy") != "FULL_PAGE_NAVIGATION_ONE_ACTIVE_RUNTIME":
        raise SystemExit("dual-pack manifest does not enforce one active runtime")
    if config.get("deploymentMode") != "PUBLIC_QA_PREVIEW_ONLY":
        raise SystemExit("dual-pack deployment must remain QA-preview-only")
    ui_policy = config.get("navigationUiPolicy", {})
    if ui_policy.get("packGateVisibility") != "HOME_ONLY":
        raise SystemExit("Pack Gate visibility policy must be HOME_ONLY")
    if ui_policy.get("gameLibraryMenuEntry") != "OMITTED_GATEWAY_HOME_IS_RETURN_PATH":
        raise SystemExit("duplicate Game Library menu destination is not permitted")
    if ui_policy.get("pageTransitionScope") != "ALL_GENERATED_HTML_PAGES":
        raise SystemExit("neon page transition must cover every generated HTML page")

    main_config = config.get("main", {})
    emergency_config = config.get("emergency", {})
    if main_config.get("repository") != "mobinabinshun-beep/Live-Pack":
        raise SystemExit("unexpected Main Live-Pack repository")
    if main_config.get("packCommit") != args.main_pack_sha:
        raise SystemExit("Main pack SHA differs from the owner-pinned manifest")
    if emergency_config.get("repository") != "mobinabinshun-beep/Emergency-Live-Pack":
        raise SystemExit("unexpected Emergency Live-Pack repository")
    if emergency_config.get("packCommit") != args.emergency_pack_sha:
        raise SystemExit("Emergency pack SHA differs from the owner-pinned manifest")

    allowlist_path = product / main_config.get(
        "runtimeAllowlist", ".github/security/publication-guard/runtime-allowlist.txt"
    )
    allowlist = [
        line.strip()
        for line in allowlist_path.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    expected_main_count = args.expected_main_file_count or int(main_config.get("expectedRuntimeFileCount", 0))
    if expected_main_count <= 0 or len(allowlist) != expected_main_count or len(set(allowlist)) != len(allowlist):
        raise SystemExit(
            f"Main allowlist count/uniqueness mismatch: {len(allowlist)} "
            f"(expected {expected_main_count})"
        )

    main_output = output / "main"
    main_output.mkdir()
    main_hashes = {}
    for relative in allowlist:
        source_file = safe_source_file(main_source, relative)
        product_file = safe_source_file(product, relative)
        source_bytes = source_file.read_bytes()
        product_bytes = product_file.read_bytes()
        # build-info contains volatile provenance and QA state; every other
        # allowlisted runtime asset must match Product source exactly.
        if relative != "build-info.json" and source_bytes != product_bytes:
            raise SystemExit(f"Product/Main runtime drift: {relative}")
        target = main_output / PurePosixPath(relative)
        copy_exact(source_file, target)
        main_hashes[relative] = hashlib.sha256(source_bytes).hexdigest()

    normalize_gateway_navigation(main_output / "index.html", args.product_source_sha)
    normalize_gateway_navigation(main_output / "pixel-art-studio.html", args.product_source_sha)
    normalize_gateway_navigation(main_output / "launcher.html", args.product_source_sha)
    normalize_gateway_navigation(main_output / "casino.html", args.product_source_sha)
    inject_standalone_gateway(main_output / "sim-pixel-demo.html", args.product_source_sha)
    normalize_gateway_navigation(main_output / "sim-pixel-demo.html", args.product_source_sha)
    for relative in ("index.html", "pixel-art-studio.html", "launcher.html", "casino.html", "sim-pixel-demo.html"):
        if (main_output / relative).is_file():
            main_hashes[relative] = sha256_file(main_output / relative)

    emergency_active = emergency_config.get("candidateStatus") == "ACTIVE_TEST_CANDIDATE"
    if emergency_active:
        if emergency_config.get("deploymentMode") != "PUBLIC_QA_PREVIEW_ONLY" or not emergency_config.get("ownerScopeAmendment"):
            raise SystemExit("Active Emergency candidate lacks QA-only deployment mode or owner scope evidence")
        gate_source = product / "pack-hub"
        copy_exact(safe_source_file(gate_source, "pack-gate.js"), output / "pack-gate.js")
        copy_exact(safe_source_file(gate_source, "pack-gate.css"), output / "pack-gate.css")
        inject_pack_gate(main_output / "index.html", args.product_source_sha)
    remove_game_library_menu_item(main_output / "index.html")
    main_hashes["index.html"] = sha256_file(main_output / "index.html")

    main_build = read_json(main_output / "build-info.json")
    main_version = (
        main_build.get("packageVersion")
        or main_build.get("version")
        or main_build.get("buildVersion")
        or "UNSPECIFIED"
    )
    if not (main_output / "index.html").is_file():
        raise SystemExit("Main Live-Pack entrypoint is missing")

    emergency_manifest_path = safe_source_file(
        emergency_source, "emergency-pack-manifest.json"
    )
    emergency_manifest = read_json(emergency_manifest_path)
    emergency_files = emergency_manifest.get("files")
    if not isinstance(emergency_files, list):
        raise SystemExit("Emergency manifest has no file list")
    expected_emergency_count = args.expected_emergency_file_count or int(emergency_config.get("expectedFileCount", 0))
    if expected_emergency_count <= 0 or len(emergency_files) != expected_emergency_count:
        raise SystemExit("Emergency manifest file count mismatch")
    if emergency_manifest.get("sourceFileCount") != len(emergency_files):
        raise SystemExit("Emergency manifest sourceFileCount mismatch")
    if emergency_manifest.get("packId") != "NUGS-EMERGENCY-LIVE-PACK":
        raise SystemExit("unexpected Emergency pack identity")

    emergency_output = output / "emergency"
    emergency_output.mkdir()
    emergency_hashes = {}
    for entry in emergency_files:
        if not isinstance(entry, dict):
            raise SystemExit("invalid Emergency manifest entry")
        relative = str(entry.get("path", ""))
        source_file = safe_source_file(emergency_source, relative)
        data = source_file.read_bytes()
        if len(data) != entry.get("bytes"):
            raise SystemExit(f"Emergency byte-count mismatch: {relative}")
        if git_blob_sha(data) != entry.get("gitBlobSha"):
            raise SystemExit(f"Emergency Git blob mismatch: {relative}")
        target = emergency_output / PurePosixPath(relative)
        copy_exact(source_file, target)
        emergency_hashes[relative] = hashlib.sha256(data).hexdigest()

    normalize_gateway_navigation(emergency_output / "index.html", args.product_source_sha)
    normalize_gateway_navigation(emergency_output / "pixel-art-studio.html", args.product_source_sha)
    normalize_gateway_navigation(emergency_output / "launcher.html", args.product_source_sha)
    normalize_gateway_navigation(emergency_output / "casino.html", args.product_source_sha)
    inject_standalone_gateway(emergency_output / "sim-pixel-demo.html", args.product_source_sha)
    normalize_gateway_navigation(emergency_output / "sim-pixel-demo.html", args.product_source_sha)
    if emergency_active:
        inject_pack_gate(emergency_output / "index.html", args.product_source_sha)
    remove_game_library_menu_item(emergency_output / "index.html")
    for relative in ("index.html", "pixel-art-studio.html", "launcher.html", "casino.html", "sim-pixel-demo.html"):
        generated_path = emergency_output / relative
        if not generated_path.is_file():
            continue
        generated_bytes = generated_path.read_bytes()
        entry = next((item for item in emergency_files if item.get("path") == relative), None)
        if entry is None:
            raise SystemExit(f"Emergency manifest does not declare {relative}")
        entry["bytes"] = len(generated_bytes)
        entry["gitBlobSha"] = git_blob_sha(generated_bytes)
        emergency_hashes[relative] = hashlib.sha256(generated_bytes).hexdigest()

    verifier_source = safe_source_file(emergency_source, "emergency-demo.html")
    copy_exact(verifier_source, emergency_output / "emergency-demo.html")

    # One shared, theme-aware loading frame is injected into every generated page.
    inject_transition_into_tree(main_output, output, args.product_source_sha)
    inject_transition_into_tree(emergency_output, output, args.product_source_sha)
    for page in sorted(main_output.rglob("*.html")):
        main_hashes[page.relative_to(main_output).as_posix()] = sha256_file(page)
    for page in sorted(emergency_output.rglob("*.html")):
        relative = page.relative_to(emergency_output).as_posix()
        emergency_hashes[relative] = sha256_file(page)
        entry = next((item for item in emergency_files if item.get("path") == relative), None)
        if entry is not None:
            data = page.read_bytes()
            entry["bytes"] = len(data)
            entry["gitBlobSha"] = git_blob_sha(data)

    generated_manifest = emergency_output / "emergency-pack-manifest.json"
    generated_manifest.write_text(json.dumps(emergency_manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    emergency_hashes["emergency-pack-manifest.json"] = sha256_file(generated_manifest)
    emergency_build = read_json(emergency_output / "build-info.json")
    emergency_version = emergency_manifest.get("packVersion", "UNSPECIFIED")

    hub_source = product / "pack-hub"
    copy_exact(safe_source_file(hub_source, "index.html"), output / "index.html")
    inject_page_transition(output / "index.html", "./", args.product_source_sha)
    hub_html = (output / "index.html").read_text(encoding="utf-8")
    if "./main/index.html" not in hub_html:
        raise SystemExit("Canonical tester entry must open Main by default")

    registry = {
        "schemaVersion": "NUGS-DUAL-PACK/1.0",
        "registryId": config["registryId"],
        "runtimePolicy": config["runtimePolicy"],
        "deploymentMode": config["deploymentMode"],
        "canonicalTesterUrl": config["canonicalTesterUrl"],
        "productSourceSha": args.product_source_sha,
        "packs": {
            "main": {
                "id": "NUGS-MAIN-LIVE-PACK",
                "name": "Main Live-Pack",
                "line": "MAIN · LINE 3",
                "description": "Primary N.U Studio test environment.",
                "entry": "./main/index.html",
                "repository": main_config["repository"],
                "packCommit": args.main_pack_sha,
                "baseProductCommit": main_build.get("sourceCommit", "UNSPECIFIED"),
                "version": main_version,
                "machineQaStatus": "PASS",
                "machineQaRunId": args.main_machine_run_id,
                "destinationValidationRunId": args.main_validation_run_id,
                "humanQaStatus": "PENDING",
                "releaseStatus": "QA ONLY · NOT PRODUCTION",
                "fileCount": len(main_hashes),
            },
            "emergency": {
                "id": emergency_manifest["packId"],
                "name": "Emergency Live-Pack",
                "line": "EMERGENCY · LINE 2",
                "description": "Independent Emergency test environment.",
                "entry": "./emergency/emergency-demo.html",
                "repository": emergency_config["repository"],
                "packCommit": args.emergency_pack_sha,
                "sourceRuntimeCommit": emergency_manifest.get("sourceRuntimeCommit"),
                "version": emergency_version,
                "machineQaStatus": "PASS",
                "integrityStatus": "PASS",
                "availabilityStatus": emergency_config.get("candidateStatus", "INACTIVE"),
                "candidateSummary": emergency_config.get("candidateSummary", ""),
                "sessionIdleTtlHours": emergency_config.get("sessionIdleTtlHours", 24),
                "machineQaRunId": emergency_config["machineQaRunId"],
                "integrityRunId": emergency_config["integrityRunId"],
                "humanQaStatus": "PENDING",
                "releaseStatus": "QA ONLY · NOT PRODUCTION",
                "publicQaAuthorization": emergency_config.get("ownerScopeAmendment", []),
                "fileCount": len(emergency_hashes),
            },
        },
    }
    (output / "pack-registry.json").write_text(
        json.dumps(registry, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    (main_output / "pack-passport.json").write_text(
        json.dumps(
            {
                "packId": "NUGS-MAIN-LIVE-PACK",
                "packCommit": args.main_pack_sha,
                "productSourceSha": args.product_source_sha,
                "machineQaRunId": args.main_machine_run_id,
                "destinationValidationRunId": args.main_validation_run_id,
                "humanQaStatus": "PENDING",
                "releaseStatus": "QA_ONLY_NOT_PRODUCTION",
                "files": main_hashes,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    (emergency_output / "pack-passport.json").write_text(
        json.dumps(
            {
                "packId": emergency_manifest["packId"],
                "packCommit": args.emergency_pack_sha,
                "sourceRuntimeCommit": emergency_manifest.get("sourceRuntimeCommit"),
                "machineQaRunId": emergency_config["machineQaRunId"],
                "integrityRunId": emergency_config["integrityRunId"],
                "humanQaStatus": "PENDING",
                "releaseStatus": "QA_ONLY_NOT_PRODUCTION",
                "deploymentMode": emergency_config.get("deploymentMode", "PUBLIC_QA_PREVIEW_ONLY"),
                "ownerScopeAmendment": emergency_config.get("ownerScopeAmendment", []),
                "files": emergency_hashes,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    (output / ".nojekyll").write_text("", encoding="utf-8")
    (output / "404.html").write_text(
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0;url=./index.html"><title>404 · N.U</title></head><body><a href="./index.html">Open N.U Studio Test Hub</a></body></html>\n',
        encoding="utf-8",
    )
    inject_page_transition(output / "404.html", "./", args.product_source_sha)
    (output / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        '  <url><loc>https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html</loc></url>\n'
        '  <url><loc>https://mobinabinshun-beep.github.io/mobinabinshun-beep/main/index.html</loc></url>\n'
        '  <url><loc>https://mobinabinshun-beep.github.io/mobinabinshun-beep/emergency/emergency-demo.html</loc></url>\n'
        '</urlset>\n',
        encoding="utf-8",
    )

    files = sorted(
        path for path in output.rglob("*")
        if path.is_file() and path.name != "dual-pack-site-manifest.json"
    )
    site_manifest = {
        "schemaVersion": "NUGS-DUAL-PACK-SITE/1.0",
        "productSourceSha": args.product_source_sha,
        "mainPackSha": args.main_pack_sha,
        "emergencyPackSha": args.emergency_pack_sha,
        "mainFileCount": len(main_hashes),
        "emergencyFileCount": len(emergency_hashes),
        "files": {
            path.relative_to(output).as_posix(): sha256_file(path)
            for path in files
        },
    }
    (output / "dual-pack-site-manifest.json").write_text(
        json.dumps(site_manifest, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(
        {
            "status": "PASS",
            "output": str(output),
            "mainFileCount": len(main_hashes),
            "emergencyFileCount": len(emergency_hashes),
            "hubEntry": "index.html -> main/index.html",
            "gatePack": emergency_active,
            "runtimePolicy": registry["runtimePolicy"],
            "productSourceSha": args.product_source_sha,
            "mainPackSha": args.main_pack_sha,
            "emergencyPackSha": args.emergency_pack_sha,
        },
        indent=2,
    ))


if __name__ == "__main__":
    main()
