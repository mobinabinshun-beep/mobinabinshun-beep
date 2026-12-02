# N.U Studio Changelog

## 0.1.0-preview — initial native prototype
- Windows Forms launcher, basic Tiny World grid, save/open, read-only hardware and game discovery.
- This build failed child-first usability testing and is retained as historical prototype evidence only.

## 0.2.0-preview.2 — child-first integration candidate
- Home screen has three large actions: Build a new world, My games, Play and learn. Grown-up tools are grouped separately.
- Native Tiny World includes Meadow/Island/Sky/Empty presets, vector objects, click/drag, eraser, Undo, Build/Play modes, keyboard/on-screen movement and star collection.
- Tiny World writes schema 2, imports schema 1, saves automatically under Documents/N.U Projects and keeps a .bak when replacing an existing project.
- Shared LanguageContext validates and persists eight language codes, falls back to Windows UI culture when saved preference is invalid, and passes the selection to child tools.
- Pixel Workshop is a 16×16 native sketchpad with starter stencils, role metadata, .nupixel save/open and PNG export.
- Hardware Inventory and Game Discovery remain read-only and do not update drivers, launch installers or modify GTA.
- Package has a single root Setup.cmd entry point; runtime is nested under app/ and installed per-user.
- CI builds a multi-resolution N.U ICO and checks parser, language persistence, package allowlist and artifact hashes.

## Known limitations — must not be represented as implemented
- This is not a full game engine, professional 2D editor, layer/timeline editor, 3D tool, sprite animator or collaboration platform.
- The browser-based professional Pixel Art Studio is a separate frozen reference and is not included in the offline package.
- GTA Optimizer is not implemented. Game Discovery is read-only.
- Windows 7 SP1 x86/x64 and other Windows versions remain target platforms pending physical-device validation.
- RTL layout, installation, upgrade, save/open, schema migration, uninstall and child usability require human/device acceptance.
- Product license and public redistribution rights remain to be confirmed.

## Current release decision
Internal Preview only. CI package success does not equal runtime or child-usability acceptance. Do not publish a canonical Live-Pack or announce public readiness until all critical QA gates pass.


## 0.2.0-preview.2-hotfix — launcher recovery and team handoff (2026-12-03)
- Fixed the PowerShell case-insensitive variable collision between the language code and language-picker control that caused startup failure.
- Added a non-interactive Windows launcher smoke mode covering form initialization and live fa → en language switching.
- Added persistent setup/launcher diagnostics under `%LOCALAPPDATA%\N.U\Logs`.
- Replaced scenic background-derived icon with a purpose-built transparent N.U mark generated in seven ICO sizes; corrected ICO mask byte indexing.
- CI now extracts the standalone package, runs Setup, checks shortcut target/icon and smoke-tests the installed launcher.
- Added a durable Persian team handoff with the current branch, test evidence, open QA gates, role suggestions, log paths, recovery rules and next actions.
- Latest checked package evidence at handoff authoring: Windows CI run #240; see `QA-RESULTS-fa.md` and the team handoff for exact artifact identity.
- Still internal preview: physical-device GUI, Save/Open, RTL visual QA, uninstall/data preservation, Windows 7 and renewed human child-first acceptance remain pending.
