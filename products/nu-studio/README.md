# N.U Studio Starter 0.1.0

A self-contained, offline-first Windows workbench prototype. The package includes a per-user installer, desktop shortcut, multilingual PowerShell/WinForms launcher, the Tiny World Lab HTML prototype, and read-only hardware/game discovery modules.

## Package layout
- Setup.cmd / Setup.ps1
- NU-Studio.cmd / NU-Studio.ps1
- Uninstall.cmd / Uninstall.ps1
- USER-GUIDE-fa.md
- modules/ (copied from tools/nu-hardware-intelligence)
- prototypes/tiny-world-lab.html

Windows PowerShell and .NET Windows Forms are Windows components. No third-party game engine, network, administrator permission, or driver package is required for the starter workbench. Windows 7 SP1 x86/x64 compatibility is a target requiring physical-device validation, not yet a verified claim. The HTML prototype requires a browser with the APIs used by the prototype.

This is a starter workbench, not the native N.U engine, a general emulator, or an automatic optimizer for third-party commercial games.

Package validation is defined in .github/workflows/nu-studio-package.yml. A successful CI run uploads the N.U-Studio-Offline ZIP artifact.
