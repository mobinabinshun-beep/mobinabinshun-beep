# N.U.G.S WorldCraft — Product Continuity and Delivery Plan

- Document ID: NUGS-WORLDCRAFT-CONTINUITY-001
- Status: ACTIVE WORKING BASELINE — not a release approval
- Created: 2026-12-05
- Product owner direction: build a real, installable, beginner-friendly game creation studio; do not substitute mockups or a toy drawing screen for functional authoring tools.
- Audience: N.U.G.S contributors, maintainers, implementers, QA, and future assistant sessions.

## 0. Read this first — continuity rule

This is the canonical handoff document for the WorldCraft workstream. Every contributor and future work session must read this file before changing product code.

Update this document in the same pull request as any material architecture, scope, implementation, test, or release change. Never rely on chat history as the only record. Do not mark a feature complete unless its acceptance test has been executed and its evidence linked here.

The user is a creative product contributor, not a programmer or Git operator. Do not ask them to run commands, resolve merge conflicts, inspect source code, or perform technical setup. Give them a usable installer/build and simple visual instructions when a test is ready. Do not describe planned work as completed work.

## 1. Product intent

WorldCraft is intended to be a locally installed, portable game-creation studio in which a beginner — including a child with little or no reading ability — can create a world and then play it.

The intended experience includes:
- guided, visual, multilingual onboarding with arrows, focus highlights, short looping demonstrations, and optional narration;
- three presentation levels: Beginner, Creator, Advanced. These are progressive views of the same capabilities, not three separate products;
- usable starter assets and a Skip action at every tutorial step;
- image/pixel-art creation, layers, palettes, selection and transformations;
- object, material and texture creation;
- characters, skeletons, joints, unrestricted custom animation states and timelines;
- worlds, terrain, houses, nature, props, NPCs, enemies, shops, vehicles and interactive objects;
- data-driven behaviors, actions, combat, roles, relationships and economy;
- playtesting the created world in the same product;
- local save, autosave, recovery, history, portable export/import and migration between computers;
- a straightforward installer, uninstaller and cleanup process.

The user's described gameplay systems (NPC roles and relationships, production/economy, enemy waves, house damage/repair, looping/streamed world regions, weather/day-night, vehicles, defenses, farms, workshops, etc.) are product vision. They are not implemented merely because they appear in this list.

## 2. Current verified repository facts

The existing file `prototypes/worldcraft-first-playable/README.md` describes a dependency-free HTML sandbox prototype and says it includes:
- side-view 2D pixel-style world and camera follow;
- movement, jumping and preview states (idle/walk/sleep/sit/crawl);
- illustrative punch/combo feedback;
- coins, house, trees, rocks, neighbor NPC and training dummy;
- Beginner / Creator / Professional presentation and a detail slider;
- basic object placement/erase;
- local browser save and JSON export/import.

The same README explicitly says:
- animation buttons are preview states, not a full rig/timeline authoring system;
- combo feedback is illustrative, not full combat;
- grappling, weapons, boss AI, NPC schedules, economy, procedural city growth and world streaming are not implemented;
- the prototype is a single HTML file and is not a signed Windows installer;
- Windows 98–11 compatibility and the 1 GB hardware target are not claimed and require separate builds and real-device testing.

Important discrepancy to resolve immediately: the README's run instructions say to download `index.html`, but a repository fetch of that exact path returned NOT_FOUND on 2026-12-05. Treat the prototype as NOT VERIFIED RUNNABLE until the actual file is located and launched successfully. Do not claim a playable build based on README text alone.

The repository also has a separately documented Pixel Art Studio and previous automated test results have been reported in chat. Those reports are not a substitute for re-running the relevant workflow on the current target commit and preserving a direct link to the run and its job logs.

## 3. Architecture direction (decision, not yet proof of integration)

Prefer integrating proven tools over recreating complex professional editors from scratch:

| Capability | Candidate foundation | Integration responsibility |
|---|---|---|
| 2D/3D scene authoring, runtime, physics, animation playback and export | Godot Engine | Primary project/runtime foundation; validate target versions and platforms |
| Pixel art, spritesheets and frame animation | Pixelorama and/or existing N.U Pixel Art Studio | Reuse the existing N.U implementation if it meets acceptance; do not create a duplicate editor |
| 3D modelling, rigging and animation | Blender | Optional specialist authoring tool; not a dependency of low-end game runtime |
| Procedural materials/textures | Material Maker | Optional specialist tool; export standard asset formats |
| Guided shell, project manager, asset library, tutorials, language, portability and tool adapters | N.U.G.S-owned integration | Own the product experience and portable project contract |

This is a candidate architecture, not a claim that the tools have been downloaded, bundled, localized, integrated, tested, or approved for redistribution. Before packaging any third-party tool, verify exact version, supported operating systems, license, notices, dependencies, update policy and redistribution terms.

Do not fork upstream projects as a first move. Prefer stable extension points, editor plugins, importers, templates and documented external-tool adapters. Keep native professional interfaces available for advanced users.

## 4. Hardware and platform policy

Do not promise one editor build that runs on 1 GB RAM, one CPU core and Windows 98 through Windows 11. Modern authoring tools and old operating systems have fundamentally different requirements.

Separate and name these targets:
1. **Creator workstation:** machine that runs the authoring application and selected external tools.
2. **Low-spec game runtime:** exported game with explicit CPU, RAM, GPU, resolution, asset and entity budgets.
3. **Legacy compatibility:** separately pinned toolchains and builds for any older Windows target; only claim support after real-device testing.
4. **Portable project:** project files and user assets can be copied to another compatible computer without reinstalling the editor, subject to documented tool/version constraints.

For each claimed platform, record exact OS edition/build, CPU, RAM, GPU, graphics API/driver, storage, app version, test procedure, result and known limitations. Never infer Windows 98 support from Windows 11 success.

## 5. Product UX contract

### Beginner mode
- One visible task at a time; large icons and visual instructions.
- Arrows, focus highlights, short looping GIF-like demonstrations and localized audio/text.
- A working default asset for each step; Skip inserts that default and proceeds.
- Undo/redo, autosave, recovery and visible progress.
- No mandatory reading, scripting or manual file management for basic creation.

### Creator mode
- Real layers, asset browser, scene tree, inspector, timeline, palettes, tilemaps, material previews and templates.
- Show references/usage so users can see where an asset is used.
- Reversible operations and clear warnings before destructive changes.

### Advanced mode
- Expose full native controls and technical properties where available: rig/bone data, keyframes, animation curves, shader/material graphs, import/export settings, scene structure and scripting.
- Beginner mode must not impose hidden limitations on project data or custom animation length.

## 6. Animation and interaction requirements

Animation must be user-authored data, not a hard-coded menu of preview poses.

Required model:
- arbitrary named states and clips (idle, long idle, walk, run, sit, lie, sleep, crawl, jump, climb, swing, attack, defend, interact and user-created states);
- arbitrary frame/key counts and user-defined duration;
- loop modes: loop, once, hold, ping-pong;
- preview, scrub, pause, speed control and event markers;
- transitions with conditions and priorities;
- input/action maps supporting single click, double click, multi-step combos and user-defined sequences;
- reusable behavior graphs for NPC roles;
- starter loops as examples only, never as a limit on custom animation.

## 7. Project and portability contract

Proposed folder structure (revise only through a documented migration decision):

```text
MyWorld/
  project.nu-world.json
  assets/
    sprites/
    models/
    materials/
    audio/
    animations/
    tiles/
  worlds/
  characters/
  behaviors/
  mods/
  saves/
  history/
  thumbnails/
  exports/
  manifests/
```

Requirements:
- project-relative references; no absolute machine paths in portable content;
- source assets separated from generated/import cache;
- tool versions, asset hashes, import settings and schema version recorded;
- autosave and recoverable snapshots;
- versioned save migration;
- export/import round-trip must preserve asset references and world state;
- no credentials or machine-specific secrets in a project;
- project can be copied to a second compatible computer and reopened without reinstalling the editor, where supported.

## 8. Delivery sequence and acceptance gates

Do work in this order. Do not skip ahead to a large feature list before the previous gate passes.

### Gate 0 — repository/source inventory
- Map the canonical repository, product owner, branch rules and existing implementations.
- Find Pixel Art Studio source, tests, launchers, runtime, packaging and existing project/save formats.
- Identify duplication and reuse opportunities.
- Record paths and commit SHAs in a reuse register.
- Confirm maintainers' ownership boundaries before changing unrelated code.

**Pass evidence:** source inventory, reuse register, owner/repository map, current CI links.

### Gate 1 — runnable baseline
- Locate or restore the actual WorldCraft HTML prototype entry file.
- Launch it in a real browser, verify no console/runtime errors, exercise controls, build mode, save, export and import.
- Record browser/OS, commit SHA, screenshots or video, and test result.
- Fix README run instructions if they do not match actual files.

**Pass evidence:** working build artifact and reproducible test record.

### Gate 2 — N.U.G.S desktop shell and real tool launch
- A local launcher opens a real Godot project and the selected pixel-art tool.
- Project creation/open, recent projects, tool handoff and failure messages work.
- No fake editor panes or buttons that do nothing.

**Pass evidence:** packaged test build, screen recording, launch and handoff tests.

### Gate 3 — pixel art and asset round-trip
- Draw/edit a sprite with real tools, layers and palette.
- Export/import sprite and spritesheet.
- Verify transparency, dimensions, animation frames and references survive.
- Reopen project and confirm assets remain linked.

**Pass evidence:** test project and automated round-trip report.

### Gate 4 — character animation
- Create/edit character frames and rig where supported.
- Create arbitrary-duration animation clips and loop modes.
- Preview and play animations in the actual game runtime.
- Verify action mapping and combo editor data drives runtime behavior.

**Pass evidence:** sample project, animation data and playback tests.

### Gate 5 — world-building first game
- Build a small playable world with ground, house, tree, rock, character and at least one interactive object.
- Play it inside the same product.
- Save, close, reopen and continue.
- Starter defaults and Skip must work through the tutorial.

**Pass evidence:** installable build and a user-created sample game.

### Gate 6 — portability, history and migration
- Export project package, copy it to a second compatible computer/user folder, import and reopen.
- Verify save, asset references, history and thumbnails.
- Test backup, recovery and schema migration.

**Pass evidence:** two-machine round-trip report.

### Gate 7 — installer, uninstaller and QA
- Install and uninstall without leaving project/user data unless explicitly chosen.
- Verify repair/rollback, package integrity and clean reinstall.
- Run automated tests plus manual QA on named low-spec machines.
- Publish known limitations and supported OS matrix.

**Pass evidence:** signed or otherwise verifiable package, checksums, test report and installation instructions.

## 9. Minimum first-game definition

The first user-created game is not a mock screenshot. It must be a locally runnable build in which the user can:
1. choose a starter character or create/edit a sprite;
2. choose or draw a simple ground tile;
3. place a house, tree, rock and one interactive object;
4. preview and control the character in the world;
5. save the project, close it, reopen it and continue;
6. export a portable project copy.

No claim of completion until all six steps pass on a clean test profile.

## 10. Scope discipline — do not silently expand

The long-term vision includes combat and weapon animation, boss fights, police/defense roles, doctors, mechanics, families/relationships, shops, hospitals, farms, mines, factories, vehicles, robots, turrets, economy and production, NPC spawning, enemy raids, house destruction/repair, weather, day/night and looping/streamed world regions.

Keep these as a versioned backlog. Each feature needs its own behavior specification, data model, UI workflow, runtime integration and tests. Do not cram them into the first playable release or claim them implemented based on mock controls.

## 11. Required contributor workflow

For every change:
1. Read this document and relevant repository rules first.
2. Inspect existing code and tests before writing new code.
3. Reuse existing modules where practical; document why any duplication is necessary.
4. Work in a feature branch; do not push directly to protected/default branch.
5. Add/update tests with implementation.
6. Run targeted tests, full relevant regression tests and build/package checks.
7. Record exact commit SHA, changed paths, test commands/results and artifact links.
8. Open a PR with scope, evidence, known limitations and rollback notes.
9. Update this document and the release checklist in the same PR.
10. Do not mark PR merged/released unless GitHub confirms it.

## 12. Honest status ledger (as of 2026-12-05)

| Area | Status | Evidence / next action |
|---|---|---|
| Product vision | Captured | This document and user's detailed product brief |
| Architecture candidates | Proposed | Section 3; tool/version/license review still required |
| Existing Pixel Art Studio | Exists according to repository references; exact capabilities need current source/test audit | Inventory source and rerun tests |
| First-playable prototype | README exists; runnable entry file not verified | README references index.html, but fetch of that path returned 404; locate actual file |
| Full rig/timeline authoring | Not verified / not complete | Gate 4 |
| Full NPC/economy/combat/world streaming | Not implemented per prototype README | Backlog; not first release |
| Portable project format | Proposed, not implemented/verified | Gate 6 |
| Windows installer/uninstaller | Not complete/verified | Gate 7 |
| 1 GB RAM and Windows 98–11 support | Not established | Separate targets and real hardware tests |
| Integrated professional workbench | Not complete | Gates 2–7 |
| First user-created playable game | Not delivered | Gate 5 |

## 13. Change log

- 2026-12-05: Created canonical continuity and delivery plan. Captured product vision, candidate architecture, hardware constraints, existing prototype README claims and its missing-entry-file discrepancy, delivery gates, minimum first-game definition, contributor workflow and honest status ledger.

## 14. Next action (single owner task)

The next implementation task is **Gate 0 + Gate 1**: inspect the current repository tree and CI, locate the actual Pixel Art Studio source and WorldCraft entry file, run the real prototype and tests, correct the README/run path, and publish a reproducible runnable baseline. Do not start a parallel new editor or engine implementation before this audit is complete.
