# N.U-G.S (Andreas) — GTA Standalone Mod Product Plan

Status: IMPLEMENTATION PLAN — NOT A RELEASE BUILD
Product class: Independent third-party compatibility/performance mod for an existing GTA installation.
Initial target assumption: Grand Theft Auto: San Andreas Classic PC, 32-bit Windows. The installer MUST identify the exact executable/version before installing. Other editions are unsupported until separately validated.

## User promise

The user should only need to:
1. Download the N.U-G.S (Andreas) Setup.
2. Run Setup and select the folder containing gta_sa.exe (or let Setup find it).
3. Press Install / Optimize.
4. Launch GTA using the normal game shortcut or the N.U-G.S shortcut.
5. If something goes wrong, send one diagnostic report.

No source-code editing, command line, or manual configuration should be required.

## Product boundaries

N.U-G.S (Andreas) is an independent mod/tool. It is not a Rockstar product and does not include GTA game files. The user must own and install a compatible copy of the game. Setup installs only N.U-G.S files and approved open-source dependencies.

## Runtime architecture

- Setup / Compatibility Scanner: locate the game, identify executable version, architecture, language/build where detectable, installed ASI loader and conflicting plugins; refuse unsupported or ambiguous installations.
- Safe Installer: stage files, verify hashes, back up every file it replaces, write a manifest, install atomically, and roll back on failure. Never overwrite user saves.
- ASI integration: load a version-gated plugin into the supported 32-bit game process. Keep game-specific offsets behind version adapters; no blind memory patching.
- Performance Controller: configurable frame-rate target, conservative frame pacing, optional resolution/display presets, distance/detail options only where supported by the selected game build. Changes are reversible and default to conservative settings.
- Resource Watcher: sample process CPU/RAM, frame timing and available GPU telemetry where supported. Distinguish advisory budgets from enforceable hardware caps. Never claim to hard-cap GPU use if the driver/API cannot do so.
- Crash Guard: validate configuration and plugin compatibility before enabling hooks; isolate optional features; disable a failing feature and restore defaults where safe. Do not attempt to continue after corrupted process memory or an unsafe engine state.
- Diagnostics: timestamped rotating logs, game/build/plugin inventory, performance samples, last known feature state, exception code and crash dump where permitted. Provide a one-click export that excludes personal files and save-game contents by default.
- Recovery: safe mode disables optional hooks, restores last known-good settings and offers rollback/uninstall.

## Performance policy

1. Start with a conservative preset suitable for low-end PCs.
2. Apply one change at a time and record before/after frame-time and memory samples.
3. Prefer reversible configuration and supported runtime controls over invasive patches.
4. Frame-rate limiting must use a supported presentation/timing path and be tested for input latency and game-speed coupling.
5. Resolution and render-distance changes must respect the game's supported settings and avoid corrupting saves.
6. No promise of a specific FPS or universal crash prevention. Hardware and game builds vary.

## Crash and failure reporting

Every failure report should include:
- N.U-G.S version and configuration profile ID
- GTA executable version/hash (hash only; never upload the executable)
- Windows version and process architecture
- installed plugin inventory and compatibility results
- last 2000 lines of rotating diagnostic log
- exception code, faulting module and crash dump if successfully captured
- CPU/RAM/frame-time samples before failure where available
- action taken: feature disabled, safe mode, rollback, or game shutdown

Reports must not include passwords, account tokens, documents, screenshots or save files unless the user explicitly chooses to attach them.

## Release gates

- G0: confirm target executable/build and supported Windows versions.
- G1: build a clean x86 plugin and pass static/unit tests.
- G2: install/uninstall/rollback tests on a disposable clean game copy.
- G3: verify frame pacing and low-resource presets on at least one low-end physical PC and one reference PC.
- G4: inject controlled faults; verify logs, dump capture, safe mode and recovery.
- G5: human gameplay QA over multiple sessions; check save integrity and no new crashes.
- G6: signed/hashed Setup, release notes, known limitations and rollback instructions.

## Explicit non-claims until proven

- No claim that current N.U Launcher is already a GTA mod.
- No claim that GPU load can be hard-capped on every system.
- No claim that every crash can be prevented or repaired while the game continues.
- No claim of support for Definitive Edition, Steam/Rockstar variants, or other GTA titles until individually tested.
- No release installer until the GTA integration plugin, installer, rollback and real-game QA all pass.

## First implementation milestones

1. Create a version/build detector for the initial GTA SA Classic PC target.
2. Create the x86 ASI plugin skeleton with safe startup/shutdown and rotating log.
3. Implement read-only diagnostics and a one-click report exporter.
4. Add safe-mode and backup/restore settings.
5. Add frame pacing and supported graphics controls behind feature flags.
6. Build a guided installer/uninstaller with backup and rollback.
7. Test on real game copies and weak hardware before publishing.

## User-facing setup experience

The final Setup should have three simple actions: Install, Optimize, and Repair/Remove. Advanced settings remain hidden behind an optional Advanced button. The default profile must be conservative and must never change game files without a backup and a recorded manifest.
