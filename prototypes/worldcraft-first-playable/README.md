# NU WorldCraft — First Playable

A lightweight, dependency-free 2D sandbox prototype for the first hands-on WorldCraft experience.

## Run it
1. Download `index.html` from this folder.
2. Open it in a modern desktop browser (Chrome, Firefox, Edge, or Safari).
3. No installer, account, network access, or external assets are required.

## Controls
- Move: A/D or Left/Right arrows
- Jump: Space, W, or Up
- Action: J
- Switch between Play and Build modes in the top toolbar.
- In Build mode, choose an object and click the ground to place it.
- Save stores a local browser copy and restores it the next time the prototype opens in the same browser. Export creates a portable JSON world file; Import restores it on another device.

## Included in this first playable
- Side-view 2D pixel-style world with camera follow.
- Character movement, jump, idle/walk/sleep/sit/crawl preview states, simple punch/combo feedback.
- Coins to collect, house, trees, rocks, neighbor NPC, training dummy.
- Beginner / Creator / Professional workspace presentation and Creator detail slider.
- Simple world-building tools and erase.
- Local save plus JSON export/import.

## Deliberate limitations
This is an early playable prototype, not the finished WorldCraft editor or engine. The animation buttons are preview states, not a full rig/timeline authoring system. Combo feedback is illustrative and does not yet implement combat damage, grappling, weapons, boss AI, NPC schedules, economy, procedural city growth, or world streaming. The current project is a single HTML file and is not yet a signed Windows installer. Windows 98–11 compatibility and the 1 GB hardware target are not claimed; these require separate runtime builds and real-device testing.

## Next implementation milestones
1. Proper sprite-sheet animation and frame timeline.
2. Rig/bone editor and unrestricted user-authored animation states.
3. Data-driven action maps and combo editor.
4. NPC roles, relationships, schedules, buildings and economy.
5. Portable project package with assets, history and versioned saves.
6. Windows packaging and measured low-spec compatibility profiles.
