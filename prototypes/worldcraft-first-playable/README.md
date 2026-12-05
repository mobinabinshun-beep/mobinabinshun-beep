# N.U WorldCraft — First Playable

A lightweight, dependency-free local sandbox/editor prototype for the first hands-on WorldCraft experience.

## Run it
1. Download `index.html` from this folder.
2. Open it in a modern desktop browser (Chrome, Firefox, Edge, or Safari).
3. No installer, account, network access, or external assets are required.

## Controls
- Move: A/D or Left/Right arrows
- Run: Shift + movement
- Jump: Space, W, or Up
- Action: J
- Switch between Play and Build modes in the top toolbar.
- In Build mode, choose an object and click the ground to place it.
- Switch camera between Side, Isometric 45°, Top Down, and First Person preview.
- Change workspace between Beginner, Creator, and Professional.
- Create a custom animation loop by naming it, setting its duration, and choosing Loop / Once / Hold / Ping-pong.
- Select one of five editable-by-design action-sequence presets and preview its steps.
- Save stores a local browser copy. Export creates a portable JSON world file; Import restores it on another device.

## Included in this prototype revision
- Side-view 2D pixel-style world with camera follow.
- Top-down and isometric 2D camera previews.
- A separate First Person perspective preview (not a full 3D runtime).
- Beginner / Creator / Professional workspace presentation and adjustable detail.
- Character movement, jump, idle, long idle, walk, run, sleep, sit, crawl, fall, grab, swing and wave preview states.
- User-defined animation loop records with duration and loop mode.
- Five action-sequence presets: punch; double punch + kick; grab + throw; draw + fire; fire + jump + melee.
- Coins, house, trees, rocks, neighbor NPC, training dummy and basic placement/erase.
- Local save plus JSON export/import.

## Deliberate limitations
This is an early playable prototype, not the finished WorldCraft editor or engine. First Person is a perspective drawing preview, not true 3D camera/rendering. Animation states and custom loops are previews, not a full rig/bone, frame, graph or timeline authoring system. Action sequences are illustrative presets, not a complete combat, weapon, hitbox, damage, grapple or boss system. NPC schedules, relationships, economy, procedural city growth, world streaming and mod sandboxing are not implemented. The current project is a single HTML file and is not yet a signed Windows installer. Windows 98–11 compatibility and the 1 GB hardware target are not claimed; these require separate runtime builds and real-device testing.

## Next implementation milestones
1. Real sprite-sheet timeline, rig/bone editor and arbitrary-length animation authoring.
2. Data-driven action graph, input remapping, hitboxes, cancel windows and combat simulation.
3. True 3D First Person renderer and shared world-coordinate camera adapters.
4. NPC roles, relationships, schedules, buildings and economy.
5. Portable project package with assets, history, versioned saves and safe mod permissions.
6. Windows packaging and measured low-spec compatibility profiles.
