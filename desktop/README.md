# NU WorldCraft Desktop — Stage 0

This is an early desktop packaging candidate, not a finished game engine. It creates a native Windows desktop shell and bundles the existing first-playable, Pixel Art Studio and SIM PIXEL modules rather than forking their logic.

## Build
Run the GitHub Actions workflow named **WorldCraft Windows Installer**. It builds the Tauri 2 NSIS installer on Windows and uploads the EXE as a workflow artifact. The artifact is unsigned. WebView2 is required (normally already present on supported Windows 10/11 installations).

## Current scope
- Native desktop shell with Persian RTL workspace.
- Existing first-playable, Pixel Art Studio and SIM PIXEL modules.
- Local project metadata save and `.nuworld` JSON export/import in the shell.

## Limitations
The first-playable's own save remains separate from shell project metadata. Stage 0 does not unify editor assets, character animation rigs, economy, NPC professions or infinite streaming. It does not claim Windows 98–11 support or the 1 GB RAM goal. Human QA must verify offline launch and uninstall preservation.
