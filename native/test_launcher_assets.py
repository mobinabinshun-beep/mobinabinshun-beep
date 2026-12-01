#!/usr/bin/env python3
"""Machine acceptance for canonical N.U launcher artwork and setup wiring."""
import base64
import hashlib
import pathlib
import struct

ROOT = pathlib.Path(__file__).resolve().parents[1]
ASSETS = ROOT / "native" / "assets"
DIST = ROOT / "dist"
ICON_SOURCE = ASSETS / "nu-launcher-icon.ico.b64"
ICON_OUTPUT = DIST / "nu-launcher.ico"
EXPECTED_GIT_BLOB_SHA1 = "406ef454dffc37eea840d9c6a7cc837332e71929"


def git_blob_sha1(data):
    header = b"blob " + str(len(data)).encode("ascii") + b"\0"
    return hashlib.sha1(header + data).hexdigest()


def read_ico(data):
    assert len(data) >= 6, "ICO is shorter than its header"
    reserved, image_type, count = struct.unpack_from("<HHH", data, 0)
    assert reserved == 0, "ICO reserved header field must be zero"
    assert image_type == 1, "Resource must be a Windows ICO"
    assert count > 0, "ICO must contain at least one image"
    directory_end = 6 + count * 16
    assert directory_end <= len(data), "ICO directory is truncated"
    entries = []
    for index in range(count):
        offset = 6 + index * 16
        width, height, colors, entry_reserved, planes, bits, size, image_offset = (
            struct.unpack_from("<BBBBHHII", data, offset)
        )
        assert entry_reserved == 0, "ICO entry reserved field must be zero"
        assert size > 0, "ICO image payload must not be empty"
        assert image_offset >= directory_end, "ICO image overlaps its directory"
        assert image_offset + size <= len(data), "ICO image payload is out of bounds"
        entries.append((width or 256, height or 256, bits, size))
    return entries


def main():
    encoded = "".join(ICON_SOURCE.read_text(encoding="ascii").split())
    source_bytes = base64.b64decode(encoded, validate=True)
    actual_blob_sha = git_blob_sha1(source_bytes)
    assert actual_blob_sha == EXPECTED_GIT_BLOB_SHA1, (
        "Canonical N.U ICO provenance mismatch: " + actual_blob_sha
    )
    source_entries = read_ico(source_bytes)
    assert ICON_OUTPUT.is_file(), "Build did not emit dist/nu-launcher.ico"
    output_bytes = ICON_OUTPUT.read_bytes()
    assert output_bytes == source_bytes, "Built ICO differs from canonical source"
    output_entries = read_ico(output_bytes)

    resource = (ROOT / "native" / "nu_launcher.rc").read_text(encoding="utf-8")
    assert '1 ICON "dist/nu-launcher.ico"' in resource

    setup = (ROOT / "native" / "installer" / "N.U-Launcher.iss").read_text(
        encoding="utf-8"
    )
    required_setup_tokens = (
        "PrivilegesRequired=lowest",
        "SetupIconFile=..\\..\\dist\\nu-launcher.ico",
        "UninstallDisplayIcon={app}\\{#MyAppExeName}",
        'Name: "{autoprograms}\\N.U Launcher"',
        'Name: "{autodesktop}\\N.U Launcher"',
        "Tasks: desktopicon",
        "Flags: postinstall nowait skipifsilent",
    )
    for token in required_setup_tokens:
        assert token in setup, "Installer contract missing: " + token

    print("PASS: canonical N.U ICO provenance and directory bounds")
    print("PASS: executable resource and setup/shortcut icon wiring")
    print("ICO image entries: %d; dimensions/depth/bytes: %r" % (
        len(source_entries), source_entries
    ))


if __name__ == "__main__":
    main()
