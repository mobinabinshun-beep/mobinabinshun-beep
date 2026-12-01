#!/usr/bin/env python3
"""Extract the single canonical N.U background image for the XP-first host."""
import base64
import pathlib
import re
import struct
from io import BytesIO
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1]
SOURCE = ROOT / "assets" / "backgrounds" / "niroo-universe-background.svg"
DIST = ROOT / "dist"
ICON_SOURCE = ROOT / "native" / "assets" / "nu-launcher-icon.ico.b64"

def main():
    if not SOURCE.is_file():
        raise SystemExit("Canonical N.U SVG background is missing.")
    svg = SOURCE.read_text(encoding="utf-8")
    match = re.search(r"data:image/png;base64,([A-Za-z0-9+/=]+)", svg)
    if not match:
        raise SystemExit("Canonical SVG has no embedded PNG payload.")
    png_bytes = base64.b64decode(match.group(1), validate=True)
    image = Image.open(BytesIO(png_bytes)).convert("RGB")
    if image.size != (1536, 1024):
        raise SystemExit("Unexpected canonical image dimensions: %r" % (image.size,))
    DIST.mkdir(parents=True, exist_ok=True)
    image.save(DIST / "background.bmp", format="BMP")
    if not ICON_SOURCE.is_file():
        raise SystemExit("Canonical N.U launcher ICO source is missing.")
    icon_text = "".join(ICON_SOURCE.read_text(encoding="ascii").split())
    icon_bytes = base64.b64decode(icon_text, validate=True)
    if len(icon_bytes) < 22 or icon_bytes[:4] != b"\x00\x00\x01\x00":
        raise SystemExit("Canonical N.U launcher ICO header is invalid.")
    reserved, icon_type, icon_count = struct.unpack_from("<HHH", icon_bytes, 0)
    if reserved != 0 or icon_type != 1 or icon_count < 1 or len(icon_bytes) < 6 + icon_count * 16:
        raise SystemExit("Canonical N.U launcher ICO directory is invalid.")
    (DIST / "nu-launcher.ico").write_bytes(icon_bytes)
    (DIST / "README.txt").write_text(
        "N.U Native Runtime candidate\n"
        "Single canonical still background image; no animated layers or browser runtime.\n"
        "The host includes a Bubble Hunt prototype with a per-user NUDb/1 Wallet save; browser migration and NUPK/1 module binding are not yet implemented.\n"
        "Windows XP SP3 x86 runtime compatibility is not yet certified.\n",
        encoding="utf-8",
    )
    print("Extracted canonical static background: %dx%d; validated N.U launcher icon (%d bytes)" % (image.size[0], image.size[1], len(icon_bytes)))

if __name__ == "__main__":
    main()
