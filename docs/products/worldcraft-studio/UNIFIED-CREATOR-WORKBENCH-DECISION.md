# N.U.G.S Unified Creator Workbench — Integration Decision

- Document ID: NUGS-WCS-ADR-002
- Status: PROPOSED — implementation gate pending source inventory and maintainer review
- Date: 2026-12-05
- Product scope: N.U.G.S creator workstation for the WorldCraft concept
- This document does not approve or modify drivers, DirectX components, operating-system layers, or unrelated N.U products.

## 1. Decision

Do not write a new drawing application, 3D modeller, material editor, animation editor, or game engine from scratch.

Build a localized N.U.G.S workbench around proven open-source authoring tools, with one project format, one asset library, one guided workspace, and explicit adapters between tools.

The initial technical candidate is:

| Work area | Candidate | Intended responsibility |
|---|---|---|
| Game runtime, 2D/3D scenes, tilemaps, animation playback, physics, export | Godot Engine | Primary project/runtime foundation and scene integration |
| Pixel art, sprite sheets, frame animation, tile art | Pixelorama | Dedicated pixel-art authoring; import/export through documented formats |
| 3D modelling, rigging, skeletal animation | Blender | Advanced 3D authoring; optional external editor, not embedded in the low-memory runtime |
| Procedural materials and texture graphs | Material Maker | Optional specialist material authoring; export standard textures/material assets |
| N.U.G.S shell, onboarding, language, project management, portability, presets and tutorials | N.U.G.S-owned integration layer | One child-friendly entry point; tool discovery and handoff; preserve native editors for advanced work |

This is an integration decision, not a claim that the tools have already been bundled, tested together, or approved for distribution. Exact versions, license notices, dependency manifests, export formats, and redistribution permissions must be checked before packaging.

## 2. Why this is the right starting point

The requested product spans several distinct disciplines. A single new editor would require years of work to reach the maturity of existing drawing, modelling, rigging, material, animation, and runtime tools.

Godot already provides a unified 2D/3D engine editor, scene/node composition, 2D tilemap workflow, animation facilities, and asset import paths. Pixelorama specializes in pixel art and frame animation. Blender is a mature 3D modelling/rigging/animation tool. Material Maker specializes in node-based procedural material authoring.

The N.U.G.S product should differentiate itself through:
- a visual, child-friendly guided workflow;
- consistent project/asset packaging and portable saves;
- presets and skip-with-default behavior at every tutorial step;
- beginner / creator / advanced workspace modes;
- asset validation and conversion;
- a single launch, update, uninstall, and project migration experience;
- low-end runtime profiles and measurable performance budgets.

## 3. Critical hardware truth

The previously suggested target of 1 GB RAM, 1 GB GPU memory, one CPU core, and Windows 98 through Windows 11 cannot honestly be promised for one modern authoring workstation.

The current Godot editor documentation lists 4 GB RAM as its native-editor minimum and Windows 10 for the current native editor. Blender's current Windows minimum lists Windows 8.1 64-bit, 8 GB RAM, four CPU cores, and a 2 GB graphics card. These current authoring tools therefore do not meet the 1 GB / Windows 98 target.

Consequently, separate the product into explicit profiles:

1. **Creator workstation:** runs the authoring tools on hardware supported by the selected versions.
2. **Low-spec game runtime:** exported games use a deliberately constrained renderer, asset budgets, small textures, limited simultaneous entities, and compatibility tests.
3. **Legacy compatibility research:** old Windows releases are a separate engineering target requiring pinned historical toolchains and isolated QA. Do not promise current editor compatibility on Windows 98.
4. **Portable project:** project data and user assets remain in a documented folder structure and can be copied without reinstalling the editor, subject to tool-version compatibility.

No compatibility claim is accepted without automated checks plus real-device human QA.

## 4. UX contract

### Beginner workspace
- Large visual actions, icons, arrows, focus highlights, short looping demonstrations, narrated/localized prompts.
- One active task at a time; no requirement to read code.
- A usable default asset at every stage; Skip applies the default and continues.
- Undo, redo, autosave, recovery, and a persistent progress/history trail.
- Never hide the professional capability; progressive disclosure changes presentation, not project capability.

### Creator workspace
- Scene tree, layers, inspector, asset browser, animation timeline, palettes, tilemaps, material previews, and reusable templates.
- Visible links between an asset and every scene/entity using it.
- Reversible operations and clear warnings before destructive changes.

### Advanced workspace
- Native Godot, Pixelorama, Blender, and Material Maker controls where appropriate.
- Script, shader, graph, rig, animation, import and export settings.
- Advanced tools remain optional and do not block beginner workflows.

## 5. Animation and behavior data model

Treat animation as data, not a fixed list of canned motions:
- named states (idle, long-idle, walk, run, sit, lie, sleep, crawl, jump, climb, swing, attack, defend, interact);
- clips with arbitrary frame/key counts and user-defined duration;
- loop modes: loop, once, hold, ping-pong;
- transitions with conditions and priorities;
- action sequences and input mappings (single click, double click, multi-step combos);
- reusable behavior graphs for NPC roles;
- preview, scrub, pause, speed control, and event markers.

Starter clips are examples only. They must never impose a hard limit on custom animation length or user-defined states.

## 6. Portable project layout (proposal)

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

All project-relative references must be relocatable. Avoid absolute machine paths. Record tool versions, asset hashes, import settings, and schema version. Use migrations for future project format changes. Do not store credentials or machine-specific secrets in a project.

## 7. Integration architecture

- N.U.G.S shell launches the selected native tool or Godot project with explicit arguments.
- Each adapter declares supported file types, import/export actions, tool version, and failure handling.
- Use standard interchange formats where appropriate (PNG, WAV/OGG, glTF, JSON, sprite sheets); do not invent a proprietary format until a demonstrated need exists.
- Keep source assets separate from generated/imported cache.
- Keep game runtime dependencies separate from authoring-tool dependencies.
- Bundle third-party software only after license and redistribution review.
- Do not fork upstream projects as a first step. Prefer extension points, editor plugins, importers, templates, and external process adapters.

## 8. Required source audit before implementation

The repository contains an existing Generation 1 browser game hub and separate runtime files. This work must not replace or silently alter those files.

Before the first product-code commit:
1. Inventory all source branches and relevant project files.
2. Locate any existing Pixel Art Studio, launcher, native runtime, editor, import/export, save, packaging, and QA implementations.
3. Identify existing owners and canonical repositories for each component.
4. Reuse an existing implementation where it meets the contract; extend rather than duplicate.
5. Record exact file paths, commit SHAs, tests, and ownership in a reuse register.
6. Confirm the product repository and branch with maintainers before changing runtime or packaging.

## 9. Delivery gates

- Gate A — source inventory and reuse map complete.
- Gate B — upstream version/license/dependency matrix approved.
- Gate C — a working local launcher opens a real Godot project and Pixelorama project; no mock editor.
- Gate D — import/export round-trip test preserves a sprite, animation, scene, and asset references.
- Gate E — beginner tutorial creates and plays a small 2D world using real assets.
- Gate F — portable copy to a second machine restores project and save history.
- Gate G — low-spec runtime benchmark and human QA on named hardware.
- Gate H — installer/uninstaller, cleanup, rollback, and package integrity checks.

A gate is not passed by documentation alone.

## 10. References checked on 2026-12-05

- Godot features: https://godotengine.org/features/
- Godot system requirements: https://docs.godotengine.org/en/stable/about/system_requirements.html
- Pixelorama features: https://pixelorama.org/
- Blender system requirements: https://www.blender.org/download/requirements/
- Material Maker: https://www.materialmaker.org/

## 11. Evidence and limits

This ADR is a technical direction based on official feature and requirement pages. It is not proof that the tools have been downloaded, built, integrated, tested, or bundled. Tool versions and exact licenses must be revalidated at implementation time. The existing N.U.G.S repository boundaries and product ownership rules remain in force.
