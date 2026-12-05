# NU WorldCraft — Desktop packaging and first installable build

- **Record:** NU-WORLDCRAFT-DESKTOP-PACKAGING-ADR-2026-12-05
- **Date:** 2026-12-05
- **Product source:** `mobinabinshun-beep/mobinabinshun-beep`
- **Canonical product requirements:** [WorldCraft Product Master (Persian)](https://github.com/mobinabinshun-beep/Documentation/blob/docs/worldcraft-product-master-20261205/worldcraft/WORLDCRAFT-PRODUCT-MASTER-fa.md)
- **Related first-playable candidate:** [PR #277](https://github.com/mobinabinshun-beep/mobinabinshun-beep/pull/277)
- **Status:** IMPLEMENTATION DECISION PROPOSED — NOT IMPLEMENTED / NOT A RELEASE

## 1. User outcome

The first delivery must be an actual Windows desktop application that a non-technical user can install, open from the Start menu or desktop shortcut, use offline after installation, save a world, export it to a portable project package, move that package to another computer, import it, and continue. A source HTML file or a browser tab is not an installable product.

The first package is a **Stage 0 desktop workspace and playable 2D slice**, not a claim that the full WorldCraft vision is complete.

## 2. Existing assets to reuse

Follow the product rule **Reuse → Extend → Integrate**:

- Existing `pixel-art-studio.html` and `nu-pixel-art-studio.js`: the current 2D pixel editor and its local import/export workflows.
- Existing `nu-studio-pro-tools.js`: tested 2D selection, brush, gradient and layer operations.
- Existing `sim-pixel-demo.html` and `sim-pixel-simulation-core.js`: isolated movement and multi-agent path/reservation prototype.
- Existing workspace-mode layer, when present on the selected candidate: beginner / visual Creator / Professional presentation over the existing editor.
- The WorldCraft first-playable prototype in PR #277 is a visual/gameplay reference and a candidate, not proof of a complete editor or engine.

Do not fork a second pixel editor, duplicate the simulation core, or replace the frozen `nu-engine.js`. Any adapter must be isolated and versioned.

## 3. Desktop host decision

### 3.1 First target: Windows 10/11

**Recommended first packaging route: Tauri 2 desktop host with the existing local web UI bundled as application assets and the operating-system WebView2 runtime.**

Reasons:
- Produces a real desktop window and Windows installer rather than asking users to open an HTML file.
- Reuses the existing HTML/JavaScript editor and prototype instead of rewriting all UI before the first installable test.
- Keeps the native host small; it does not bundle a second full Chromium browser by default.
- Provides a controlled native boundary for file dialogs, project folders and import/export.
- Supports Windows installer generation (NSIS and/or MSI) and a separate portable build where appropriate.

This is a packaging/host decision only. It does **not** select Tauri as the final WorldCraft game engine or rendering engine. The renderer and simulation remain replaceable behind documented interfaces.

### 3.2 Runtime and offline policy

- Bundle all WorldCraft application UI, icons, starter assets, tutorials and required local scripts in the installer.
- No network request is required to open the installed workspace or create/play a local world.
- WebView2 is an operating-system runtime dependency. The installer must detect it and show a clear install path. An online bootstrapper is not an offline installer; an offline WebView2 installer may be bundled as a separately measured option.
- Do not silently download game assets, send project data, or enable cloud accounts.
- Disable automatic updates for the first prototype. Updates must be explicit, versioned and recoverable.
- No Electron/Chromium bundle is proposed for this first low-footprint packaging pass.

### 3.3 Legacy systems are separate targets

The first Tauri/WebView2 package is **not** claimed to support Windows 98, XP, Vista or Windows 7/8.1. Those systems require separate compatibility investigation and likely a distinct native 2D runtime/build profile. Do not make one installer claim universal Windows compatibility.

Windows 10/11 are the first installable QA targets. Windows 98 and XP remain research targets until a separate runtime, toolchain, API set and real-device test matrix are approved and demonstrated.

## 4. Hardware and performance contract

The product master's 1 GB RAM / one CPU core / approximately 1 GB disk target is a **benchmark goal**, not a verified minimum specification.

The package must:
- Start with a low-resolution 2D scene and small starter assets.
- Keep 3D tools, high-resolution previews, particles and complex simulation disabled until requested.
- Use one shared capability profile; do not launch competing hardware stress tests.
- Pause nonessential animation when minimized or hidden.
- Keep persistent project data separate from disposable render/cache data.
- Record cold start time, idle RAM, active editing RAM, frame-time distribution, install size and project size on named reference machines.
- Report each OS/hardware result separately. A Windows 11 result must not be used as evidence for Windows 98, and vice versa.

No minimum hardware claim is allowed until measured results and human QA exist.

## 5. Installer and application behavior

The first Windows installer must provide:
- Product name, version and publisher text consistent with the approved N.U naming boundary.
- Install directory selection, Start-menu shortcut and optional desktop shortcut.
- Clear WebView2 dependency detection and an explicit recovery message if unavailable.
- Clean uninstall that removes application binaries but **does not delete user worlds by default**.
- A separate, clearly labelled optional action to remove user data.
- No administrator permission unless the chosen install location or dependency genuinely requires it.
- A portable package option for compatible systems, without claiming it is a replacement for the installer.
- A visible About/Diagnostics page with version, runtime profile, project format version and support/QA links.

Code signing is not assumed to exist. If the package is unsigned, document the Windows warning accurately; do not imply a verified publisher identity.

## 6. Portable project and save contract

The installer and project data are separate. Proposed initial layout:

```text
WorldCraft/
  app/                 # installed program files; replaceable on update
  user-data/
    projects/
      <project-id>/
        project.json   # schema version and stable project identity
        world/
        characters/
        assets/
        animations/
        audio/
        npc/
        economy/
        mods/
        history/
        thumbnails/
    backups/
    settings/
```

The exact on-disk location is OS-managed and must be shown in the UI. Do not hard-code an absolute user path into a project.

Initial portable exchange format: `.nuworld` (a ZIP container with a manifest and relative paths). It must include:
- Project ID, project schema version, application compatibility range and creation/update metadata.
- World, character, asset, animation, audio, NPC and economy data that actually exists in that project.
- Relative asset paths, sizes and SHA-256 hashes.
- Optional history and tutorial progress, with explicit inclusion controls.
- No passwords, machine identifiers, absolute paths or hidden personal data.

Import must validate the manifest, reject path traversal and unsupported schema versions, stage the package before replacing an existing project, and preserve the original project on failure. Save writes must be atomic or recoverable; autosave and backup must never be conflated with cache.

## 7. First installable Stage 0 scope

Included:
1. Native Windows application window and install/uninstall flow.
2. First-run welcome screen in Persian with language selection and large icon-led actions.
3. Beginner, visual Creator and Professional workspace modes over one project model.
4. Existing 2D Pixel Art Studio reuse for character/object artwork.
5. A small playable 2D world slice with movement and object placement.
6. Save, reopen, export `.nuworld`, import on a second Windows user profile/device.
7. Tutorial overlay with arrows/focus and skip/replay controls.
8. Diagnostics page and clear capability profile.

Not included in Stage 0:
- Complete 3D First Person renderer.
- Full skeleton/bone editor and unrestricted timeline animation.
- Complete audio synthesizer.
- Full house blueprint/building editor.
- NPC relationship graph, professions and daily schedules.
- Economy, combat, boss AI, city growth and infinite chunk streaming.
- Untrusted mod execution or a signed plugin marketplace.
- Windows 98/XP support or a claim that 1 GB RAM has passed.

These remain in the canonical Product Master roadmap and must not be silently removed from it.

## 8. Proposed project structure

Keep the native host and UI separate:

```text
desktop/
  src-tauri/
    Cargo.toml
    tauri.conf.json
    capabilities/
    src/
      main.rs
      commands/
        project_files.rs
        diagnostics.rs
  web/
    index.html
    app/
    styles/
    assets/
  packaging/
    windows/
      installer-notes.md
  tests/
    project-package/
    desktop-smoke/
```

The actual implementation must first inspect the repository's current build/test conventions and avoid creating duplicate project files if an equivalent host already exists.

Native commands must be allowlisted and narrowly scoped: choose project folder, read/write a project within the managed project root, import/export a package, and report diagnostics. Do not expose arbitrary shell execution or unrestricted filesystem access to UI code. No plugin may run arbitrary native code in Stage 0.

## 9. Machine validation and human QA

Required machine checks:
- Rust/Tauri build and Windows installer generation on the exact candidate SHA.
- JavaScript syntax and existing Pixel Art Studio tests.
- Project schema validation and package round-trip tests.
- Import rejection tests: corrupt manifest, bad hash, path traversal, unsupported schema, oversized package and interrupted import.
- Save/reopen/recovery tests and uninstall-data-preservation tests.
- No network request during ordinary offline editing/play after installation.
- Static check that protected/frozen engine files and unrelated Generation 1 modules are unchanged.

Required human checks on Windows 10 and Windows 11:
- Install, launch, close, relaunch, update/repair if available, uninstall and reinstall.
- Verify project data survives normal uninstall and is removed only after explicit user choice.
- Create a world, save, close, reopen, export, copy to another device/profile, import and continue.
- Test Persian RTL, a second language, keyboard, mouse, touch where supported, reduced motion and screen-reader labels.
- Observe memory, CPU, frame pacing, disk use and startup on named hardware.
- Test a clean machine with and without WebView2 preinstalled.

Machine PASS is not human acceptance. The QA package must show the exact candidate SHA, installer hash, OS build, runtime version and known limitations.

## 10. Required delivery artifacts

A completed Stage 0 candidate is not complete until the repository contains:
- Source code and reproducible build instructions.
- Windows installer artifact (`.exe` NSIS and/or `.msi`) and portable archive if supported.
- SHA-256 checksum and version/build manifest.
- Install/uninstall and troubleshooting guide in Persian and English.
- Project format specification and migration policy.
- Tests and exact GitHub Actions run evidence.
- Human QA report template and recovery instructions.
- A change record linked to the exact candidate and its verified backup.

Never link a guessed installer path. Link only an artifact successfully produced by the exact candidate build.

## 11. Implementation sequence

1. **Baseline and scope:** capture the actual live public-demo runtime snapshot; record deployed identity and exact source baseline. If the live build cannot be identified/captured, keep runtime changes blocked and document the missing evidence.
2. **Native host spike:** create a minimal Tauri window loading a bundled local page; prove offline startup on clean Windows 10/11.
3. **Project storage:** implement versioned project model, atomic save, autosave, backup and `.nuworld` import/export.
4. **Integrate existing editor:** connect Pixel Art Studio and the current 2D playable slice without forking their algorithms.
5. **Installer:** produce NSIS/MSI, dependency detection, uninstall preservation and portable build.
6. **Performance:** measure on reference hardware; optimize from measured bottlenecks.
7. **QA candidate:** machine tests → exact-candidate backup → QA-only demo/controlled tester handoff under the repository protocol → human QA.
8. **Acceptance:** owner reviews the exact build and QA evidence. Product release/promotion requires a separate direct instruction.

## 12. Current execution status and blocker

- Existing browser prototype: present on [PR #277](https://github.com/mobinabinshun-beep/mobinabinshun-beep/pull/277); it is not a desktop installer. At candidate SHA `310fecd9913880e08288ffb438accd55c8a657a9`, the graphics preview check passed, but the Live-Pack pre-transfer gate and Pixel Art Studio machine/browser checks failed. The observed Playwright failure is that the color-mixing brush is hidden in the default Beginner workspace while the existing browser smoke test tries to click it. PR #277 is therefore NOT machine-approved; fix the test/interaction contract on a successor candidate and rerun the affected suites before merge.
- Existing reusable editor and simulation components: present in the product source branch; see `pixel-art-studio.html`, `nu-pixel-art-studio.js`, `nu-studio-pro-tools.js`, `sim-pixel-demo.html` and `sim-pixel-simulation-core.js`.
- Frozen adaptive runtime: `nu-engine.js` remains read-only.
- The single live runtime is hosted from [Live-Pack](https://github.com/mobinabinshun-beep/Live-Pack), not from this Product Source repository. Its current `build-info.json` reports source commit `2b80544b35e2be4145c6b696521859fcc46399d6`, status `TEST CANDIDATE — NOT HUMAN-APPROVED`, machine QA `ALL-SUCCESS`, and human QA / owner approval `PENDING`. It also points to archived baseline commit `a9668afc7f806aae634b0fd361f724a46a1f00b4` and candidate archive commit `ffb728488fe0412f17179434f9ebf3f1eb03328c`.
- A prior decomposed runtime baseline and candidate archive therefore exist, but the public Pages URL could not be independently fetched during this task and the archived 2026-11-26 baseline has not been proven byte-identical to the currently served build. Treat current live identity as **UNVERIFIED**, not as a fresh snapshot.
- Runtime code changes and demo deployment: **BLOCKED** until the current deployed build is identified and the existing snapshot is verified as its exact baseline, or a new decomposed snapshot is captured. This documentation-only decision does not change runtime behavior.
- Documentation PR #278: pre-transfer regression and graphics preview workflows passed on initial documentation commit `ddad01e91fbb488c6ca6411d76b9565325eec9b9` (runs 47500852321 and 47500852315). A later documentation-only amendment at `af8ffedb050373976beaa1accf01a18f3c24b483` was fetched back successfully; no workflow result is yet recorded for that exact amended SHA.
- Windows installer: **NOT BUILT**.
- Windows 10/11 installation QA: **NOT RUN**.
- Windows 98/XP/7/8.1: **NOT SUPPORTED / NOT TESTED** by the proposed first package.
- 1 GB RAM target: **NOT BENCHMARKED**.

## 13. Decision record

The Tauri 2 + WebView2 route is selected as the recommended **first packaging experiment** because it reuses the current UI and avoids shipping a full Chromium copy. It is not yet a final engine commitment. The spike must be measured for install size, idle/active RAM, CPU use, startup and offline behavior. If it misses the economic hardware budget, stop and compare a native 2D host rather than lowering the acceptance criteria or claiming unsupported performance.

The owner may change the platform priority or package format through a direct product decision. The canonical product requirements remain in the Product Master; this file is the technical implementation plan, not a competing product specification.
