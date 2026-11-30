# N.U Game Creator and Shareable Mod Packages — Architecture v0.1

**Status:** product design and data contract; no mod editor or game patcher is implemented yet.

## User promise
A child or beginner can choose a game they are allowed to modify, create a personal experience preset, test it safely, and share only their own configuration/mod package with a friend. The recipient can inspect it, preview its effects, and apply it to their own separately obtained game installation.

## Safety and rights boundaries
- Never bundle, copy, or redistribute commercial game executables, original assets, music, maps, or other copyrighted game data.
- Export only N.U manifests, user-authored configuration, and files the creator has the right to distribute.
- Each package declares supported game title/version, platform, architecture, required dependencies, changed paths, and provenance.
- Do not overwrite original files. Work on a separate user-selected copy or a game-supported mod folder.
- Back up every changed file; include a one-click rollback manifest.
- Reject path traversal, absolute paths, symlinks/reparse-point escapes, executable payloads by default, and unexpected file types.
- Display a plain-language change summary before import; require adult/owner confirmation for system-wide or executable changes.
- Offline sharing via folder/ZIP is a first-class mode; no account or cloud is required.

## Package format (draft)
A package is a ZIP containing:
- manifest.json — schema version, package ID, display name, creator alias (optional), target game/version, supported OS/architecture, dependencies, declared files and SHA-256 hashes, license, and safety classification.
- profile/ — user-created settings in a documented, game-specific schema.
- assets/ — only creator-owned or redistributable assets.
- README.txt — plain-language install, preview, and removal steps.
- preview/ — optional screenshots created by the author.

Import must validate the schema and hashes before showing the package. Unknown schema versions fail closed. No code runs during preview.

## First adapter: GTA San Andreas
The first experiment must identify the exact game edition and executable version. Start with documented configuration and reversible settings. Do not patch executable bytes, inject code, or redistribute game files. Graphics options that the game itself exposes are preferred. Draw-distance, population and LOD changes are only offered when a known, tested adapter supports them.

## Accessibility
- Large illustrated steps: Choose game → Make a copy → Choose a preset → Preview → Apply to copy → Share.
- Pair each icon with a short label and spoken/help explanation.
- Show a before/after preview and a plain-language explanation.
- Beginner mode uses safe presets; advanced mode exposes detailed values.
- Never label a package “safe” solely because it passes hash/schema validation.

## Roadmap
1. v0.1: read-only hardware inventory and GUI prototype.
2. v0.2: local game detection (read-only) and game version report.
3. v0.3: backup/copy workspace and restore test.
4. v0.4: one reversible profile adapter for a verified game version.
5. v0.5: package export/import with schema validation and hashes.
6. v0.6: child-friendly guided creator and offline share workflow.
7. Later: curated adapter SDK and compatibility providers.

## Acceptance criteria before public release
- Tests on supported Windows versions and 32/64-bit architectures.
- No writes to the source game folder in default workflow.
- Import/export round trip preserves hashes.
- Malformed and hostile archives are rejected in tests.
- Backup restoration reproduces original files.
- Rights/license review for all bundled content.
- Clear warning that emulation and graphics virtualization do not guarantee support for every game or device.
