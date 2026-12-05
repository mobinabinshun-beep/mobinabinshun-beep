# WorldCraft — implementation entry point

The canonical product requirements are maintained in the N.U Documentation repository:

- [WorldCraft Product Master (Persian)](https://github.com/mobinabinshun-beep/Documentation/blob/docs/worldcraft-product-master-20261205/worldcraft/WORLDCRAFT-PRODUCT-MASTER-fa.md)

**Status:** proposed product / work in progress. The name WorldCraft is a working name and is not the separate member project N.U-G.S (Andreas).

## Existing implementation reused
- `pixel-art-studio.html` + `nu-pixel-art-studio.js`: existing 2D editor.
- `nu-studio-pro-tools.js`: existing professional 2D editing operations.
- `sim-pixel-demo.html` + `sim-pixel-simulation-core.js`: existing isolated movement and multi-agent simulation prototype.

## Current change
- `nu-studio-workspace-modes.js`: adds a beginner-first and professional workspace presentation layer over the existing Pixel Art Studio.
- `tests/nu-studio-workspace-modes.test.js`: static regression tests for the mode switch and guide wiring.

This change does not implement the complete WorldCraft vision, a 3D First Person renderer, world streaming, character rigging, full animation, NPC economy, mod sandbox, native installer, or cross-device project migration. Those remain planned and must be implemented in scoped, testable stages.

## Protected boundaries
- Do not modify the frozen adaptive runtime `nu-engine.js`.
- Do not alter the existing Studio import/export contracts or their recovery branches.
- Do not modify SIM PIXEL simulation or its isolation contract in this workspace-mode change.
- Reuse and extend existing components before proposing parallel implementations.
