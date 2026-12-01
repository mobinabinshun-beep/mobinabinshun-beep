# N.U Native Runtime — Generation 1

Status: engineering candidate; not a public installer or playable release.

## Canonical project documents

- [Master engineering index and repository consolidation](../docs/architecture/NU-MASTER-ENGINEERING-INDEX-fa.md)
- [Unified Generation 1 runtime specification](../docs/architecture/NU-GEN1-UNIFIED-ENGINEERING-SPEC.md)
- [Pack 1 install / upgrade / uninstall contract](../docs/architecture/NU-PACK-1-USER-LIFECYCLE.md)
- [Generation 1 pack manifest](NU-GEN1-PACK-MANIFEST.json)
- [Translator, Pulse and resource-control contract](NU-LAUNCHER-GEN1-TRANSLATOR-RESOURCE-ARCHITECTURE-fa.md)
- [Machine and human acceptance checklist](NU-LAUNCHER-MACHINE-ACCEPTANCE-fa.md)
- [Generation 1 module contract](NUVM-1-GENERATION-1-MODULE-CONTRACT.md)

Only this master index determines document precedence. Dated reports and parallel PR descriptions are historical evidence, not competing normative specifications.

## Current code

- Portable C90 core, bounded NUVM bytecode interpreter and Generation 1 IR translator subset.
- Disk-backed FIFO cache with CRC-protected chunks (max 64 KiB) and quota enforcement.
- Unsigned NUPK/1 development-container builder carrying NUVM/1 bytecode; structural manifest parser.
- Fail-closed crypto-provider boundary; no production signing keys/trust roots.
- Bounded dependency resolver, cleanup planner, component reconciliation, in-memory journal state model, and NUDb/1 user-data bundle builder/parser for Save/Wallet/Profile/Assets/Settings classes.
- Minimal Win32/GDI host targeting XP-era subsystem metadata; loads one canonical still BMP from beside the executable and scales it with GDI. It also hosts a mouse-playable Bubble Hunt engineering prototype with a separate GDI renderer and per-user Wallet storage. No browser, Canvas, WebGL or shader runtime is used.

## Important format compatibility warning

Parallel candidate branches used the label `NUVM/1` for incompatible text and binary formats. This branch now separates the NUPK/1 package container from the NUVM/1 bytecode ISA and rejects the old binary container magic. Text-based modules from the old shell branches still require an explicit translator/importer and must not be passed directly to this runtime.

## Not yet implemented

No production NUPK/1 game modules for Bubble Hunt, Mana Collector or Chaos Attack (Bubble Hunt exists only as a host-linked prototype); no complete translator registry/canonical IR; no production signature verification; no full filesystem-transactional Package Manager; no three-stage installer/uninstaller; no data-bundle export/import or browser-save migration; no complete RAM-ledger integration; no native GPU renderer; no actual Windows XP runtime certification.

The Win32 executable is included in a per-user Setup engineering candidate and contains one host-linked Bubble Hunt prototype. It is not a three-game pack and Bubble Hunt is not loaded through the Package Manager/NUPK/1 yet. The build extracts the canonical SVG's embedded PNG to a single BMP; the host draws that still image and the prototype's bubbles using software GDI. This is not a GPU game renderer. PE subsystem 5.01 is not XP certification.

Build artwork: `python3 native/build.py` (requires Pillow). Its host artifact contains `NULauncher.exe`, `background.bmp`, `README.txt` and `SHA256SUMS.txt`; this is the portable test payload. The separate `installer-candidate` CI job compiles the per-user Inno Setup candidate.

NUDb/1 entries carry their own schema major/minor as well as the data-class ID, stable entry ID, length and CRC32. The bundle has a product tag and independent container version. This allows Save and Wallet migrations to evolve separately.


## N.U launcher identity and setup candidate

- The original N.U launcher artwork is reused from [Repository commit c5e0b861e5a84df2f7df80ec3e954041dc30b74e](https://github.com/mobinabinshun-beep/Repository/commit/c5e0b861e5a84df2f7df80ec3e954041dc30b74e); see [icon provenance](assets/ICON-PROVENANCE.md) and [engineering report](../docs/operations/2026-12-01/NU-LAUNCHER-BRANDING-SETUP-CANDIDATE-fa.md).
- The editable SVG source is retained under `native/assets`; the original ICO bytes are validated and decoded during `python3 native/build.py`.
- The native EXE embeds the icon resource. The Inno Setup candidate uses the same ICO for the setup wizard, uninstaller identity, Start Menu shortcut and optional-by-choice desktop shortcut (selected by default on first install).
- The setup is a per-user, non-elevated **engineering candidate**. It contains the native host, static artwork and a host-linked Bubble Hunt prototype with per-user Wallet persistence; it is not yet a three-game pack, a signed production installer, or Windows XP runtime certification.


## Native Bubble Hunt port — first host-playable prototype

- A portable C90 Bubble Hunt model is implemented in `nu_bubble_hunt.c` / `nu_bubble_hunt.h`; `nu_bubble_gdi.c` renders it and the Win32 host exposes a Play Bubble Hunt button with mouse input and a host-owned timer.
- Its CTest target is registered in `CMakeLists.txt`; the scope and remaining acceptance gates are documented in `NU-BUBBLE-HUNT-NATIVE-PORT.md`.
- This is a playable engineering prototype, not a production module: Wallet XP/level/HP persist per-user, but transaction-history UI, separate Save/Profile/User Assets/Settings data, browser migration, NUPK/1 module binding, full behavioral parity and human Windows tests remain open.

- A two-phase Bubble Wallet model (NUWB/2, fixed 3072-byte CRC-protected state, 24 recent transactions and 500 settled-wave IDs with UTC timestamps; valid NUWB/1 saves migrate automatically) applies per-target idempotent XP, level thresholds, wave settlement and conditional HP restoration. The Win32 host stores it as a Wallet entry in NUDb/1 under `%APPDATA%\\N.U\\Save\\profile.nudb`, using a flushed sibling temp file and write-through replacement. Browser-save migration, transaction-history UI, and separate Profile/Save/User Assets/Settings entries remain open.

- Interrupted active waves are recovered on startup: partial waves retain already-persisted XP without a completion HP reward; a persisted 10-hit wave receives its HP reward once during settlement. Corrupt Wallet files are rejected and are not overwritten automatically.

- Bubble Hunt is registered under the official ID `nu.gen1.bubble-hunt` through the versioned `NU_G1GameAdapter` ABI. The Win32 host and GDI renderer consume generic adapter snapshots; the registry is still statically linked and NUPK/1 dynamic module loading remains open.

- `NU_G1ResolveManifest` performs ID/generation/ABI metadata matching only. It is not a signature verifier and is not yet part of Package Manager activation; `NU_ManifestVerify` remains fail-closed without a real crypto provider.
