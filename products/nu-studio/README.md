# N.U Studio Standalone — 0.2.0 preview candidate

A small, offline-first Windows workbench prototype. The main Tiny World experience is a native Windows Forms application and does not launch a browser.

## User-facing package
The release ZIP is assembled from an explicit allowlist only:
- Root entry point: `Setup.cmd` (the only `.cmd` file at ZIP root), `Setup.ps1`, `N.U-Studio.ico` and `START-HERE.txt`.
- Runtime files and child tools are staged under `app/` to keep the extracted folder understandable. Setup copies the allowlisted runtime into the installed per-user program folder.
- User guide, QA plan, test report, changelog, dependency/license note, product manifest and `SHA256SUMS.txt` remain at ZIP root.
- Hardware and game discovery scripts are included under `app/modules/` and remain read-only.

No repository archive, backup, browser profile, credentials, team archive, prototype HTML, or unrelated module is included.

## Member testing documents
- `QA-PLAN-fa.md`: repeatable test cases and platform matrix.
- `TEST-REPORT-fa.md`: fillable per-device feedback form.
- `CHANGELOG.md`: preview scope and known limitations.
- `DEPENDENCIES-AND-LICENSES-fa.md`: runtime dependencies and current license status.

These documents are included in the standalone ZIP for offline testing. `QA-RESULTS-fa.md` remains the repository-side evidence ledger.

## Install and data safety
- Per-user install under LocalAppData; no administrator permission intended.
- Installer copies only known N.U-owned files and does not erase the existing install directory.
- Uninstaller removes only known N.U-owned files and preserves unrelated files.
- User projects are saved through a native Save dialog to a location selected by the user; they are not saved to Downloads by default.
- No network or browser is needed for the Tiny World core test.
- Hardware and game discovery modules are read-only and optional.

## Platform and limitations
Windows PowerShell and .NET Windows Forms are Windows components. Windows 7 SP1 x86/x64 is a target requiring physical-device validation, not a verified compatibility claim. This is a starter prototype, not the complete N.U native engine, Windows emulator, DirectX installer, driver updater, or automatic optimizer for third-party games.

## Build
Workflow: `.github/workflows/nu-studio-package.yml`. Successful run publishes the artifact `N.U-Studio-Standalone`. Install only after the workflow completes successfully.


## Human usability gate (2026-12-01)
The first human usability test failed the child-first experience: install/start discovery was unclear, visual cues were insufficient, the builder/game flow was confusing, and letter-based grid symbols were not meaningful to the tester. Public release is paused. See CHILD-FIRST-UX-REDESIGN-fa.md and HUMAN-TEST-REPORT-2026-12-01-02-fa.md. CI packaging success is not a usability pass.


## Pixel Workshop 0.2 — first creative step
The primary creation entry opens `NU-Pixel-Workshop.ps1`. It provides a 16×16 paint canvas, color swatches, editable starter stencils (hero/tree/rock), native `.nupixel` save/open and PNG export. It is an initial 2D asset sketchpad, not yet a full game engine, animation timeline, 3D model editor, SVG importer, camera system or multiplayer collaboration tool. Those are tracked as future increments; do not advertise them as implemented.


## Human test 2 — 2026-12-01: release blocked
The second owner test is recorded in `HUMAN-TEST-REPORT-2026-12-01-02-fa.md`. Result: FAIL. Critical blockers include missing official N.U installer/shortcut icon, language changes that terminate or fail to propagate to child tools and reports, hard-coded Persian in the Pixel Workshop, confusing package/file identity, insufficient professional-tool visual language, unclear character-template role, and no GTA optimizer in this package. The package currently includes read-only game discovery only. Do not describe it as a GTA optimizer.

The mandatory P0–P3 remediation plan and non-regression gates are in the second human-test report and QA-PLAN-fa.md. Public release remains paused until all critical gates pass on real target devices. Existing professional 2D tool inventory is documented at `docs/creative-studio/NU-2D-STUDIO-TOOL-INVENTORY-AND-ICON-EXPORT-2026-11-16.md`; use it as the reference for professional editor structure, without claiming its browser implementation is already part of this standalone build.


## Language and character-role remediation candidate (2026-12-01)
The working branch now persists the selected launcher language in the current user's LocalAppData and passes it to Pixel Workshop, Hardware Intelligence and Game Discovery. Pixel Workshop, Game Discovery and Hardware Inventory have localized UI/report text for the eight product languages. Pixel Workshop also stores a selectable Player/NPC/Companion/Enemy/Neutral role in .nupixel metadata. These changes still require CI parsing, package inspection and real Windows runtime/RTL testing; they are not yet a verified release.
