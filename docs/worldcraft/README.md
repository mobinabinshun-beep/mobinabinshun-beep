# NU WorldCraft — product implementation entry point

WorldCraft is a proposed N.U Game Studio product for building, playing, editing and transferring user-created worlds.

## Canonical requirements
- [WorldCraft Product Master (Persian)](https://github.com/mobinabinshun-beep/Documentation/blob/docs/worldcraft-product-master-20261205/worldcraft/WORLDCRAFT-PRODUCT-MASTER-fa.md) — the single source of product requirements, learning flow, editor levels, cameras, character/animation, building, world simulation, economy, mods, saves and hardware goals.
- [Desktop packaging decision and Stage 0 implementation plan](DESKTOP-PACKAGING-ADR-2026-12-05.md) — proposed Windows desktop host, installer, portable project format, tests and current blockers.

## Existing components to reuse
- `pixel-art-studio.html` + `nu-pixel-art-studio.js`: existing 2D pixel editor.
- `nu-studio-pro-tools.js`: existing 2D professional editing operations.
- `sim-pixel-demo.html` + `sim-pixel-simulation-core.js`: isolated movement and multi-agent path/reservation prototype.
- `nu-engine.js`: frozen adaptive runtime baseline; do not edit in WorldCraft feature work.

## Current prototype evidence
- [PR #277](https://github.com/mobinabinshun-beep/mobinabinshun-beep/pull/277) contains a standalone HTML first-playable experiment and a README. Its static-validation workflow passed, but it is not an installer and is not human-accepted.
- The HTML experiment is a reference for the first playable interaction, not the architecture or source of truth for the complete product.

## Product boundaries
- Product source: `mobinabinshun-beep/mobinabinshun-beep`.
- N.U.G.S means N.U Game Studio. The independent project N.U-G.S (Andreas) is outside this product.
- `N.U_G_S_Tools` is for internal repository automation, not the installable WorldCraft product.
- Prefer Reuse → Extend → Integrate. Do not create a parallel editor or simulation engine before checking existing interfaces.
- Keep app binaries, user projects, assets, saves, history, backups and caches separate.
- A cache cleanup must never delete user projects or persistent saves.

## Status
**Product specified / browser prototype candidate exists / desktop packaging proposed / installer not built / runtime baseline not captured / human QA pending.** Do not describe the product as complete, installed, supported on legacy Windows, or verified for 1 GB RAM until exact evidence exists.
