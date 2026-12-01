# N.U Bubble Hunt — native Generation 1 port work

- Work item: L2-G1-BUBBLE-HUNT-NATIVE-001
- State: HOST-PLAYABLE-PROTOTYPE / TWO-PHASE-WALLET-MODEL-IMPLEMENTED / LOCAL-C90-TEST-PASS / WINDOWS-CI-PENDING / DURABLE-SAVE-PENDING / PACKAGE-BINDING-PENDING
- Branch: feat/nu-native-g1-branding-installer-entrypoints
- PR: https://github.com/mobinabinshun-beep/mobinabinshun-beep/pull/269

## Source behavior used

The browser source in mobinabinshun-beep/Live-Pack/nu-games.js and nu-wallet.js was read as the behavior reference. The established Bubble Hunt rule set carried into this first native slice is:

- A wave completes after 10 successful target interactions.
- Each successful hit earns exactly +1 XP.
- At wave completion, HP increases by +1 only when below the shared maximum of 10.
- Targets move and bounce within the logical playfield.
- The game model emits XP/HP deltas; the host and shared Wallet/Save layer remain responsible for durable persistence and presentation.

The native port must preserve the shared economy and must not mutate the locked HUD or Gateway/controller input contract.

## Implemented in this slice

- native/nu_bubble_hunt.h and native/nu_bubble_hunt.c: portable C90 deterministic model.
- native/nu_bubble_gdi.h and native/nu_bubble_gdi.c: Win32 GDI renderer for the ten moving bubbles.
- native/win32_host.c: Play Bubble Hunt entrypoint, host-owned 33 ms simulation timer, client-coordinate input mapping and mouse activation. This does not alter the browser Gateway/controller contract.
- Ten moving targets per wave, deterministic seeded target generation, fractional pixel drift and wall reflection; bubble radii follow the source range (25–39 logical pixels).
- Coordinate activation with circular hit testing using the source's radius + 10 interaction margin and invalid-coordinate rejection. A target is consumed once and is not respawned during the wave.
- Ten initial targets, matching the browser round's ten target objects.
- Explicit event output for hit identity, XP delta, wave completion and optional HP restoration.
- native/nu_bubble_wallet.c and .h: two-phase wallet state transitions for begin-wave, per-target idempotent +1 XP, level thresholds, wave settlement and conditional +1 HP.
- NUWB/1 fixed 84-byte wallet-state encoding with CRC32 and strict decoder; state changes are returned as a next-state copy so a future durable writer can persist before committing in-memory state.
- native/tests/test_bubble_wallet.c: XP threshold, duplicate-target rejection, 10-hit settlement, HP cap, round-trip and corruption tests.
- native/tests/test_bubble_hunt.c: deterministic seed, invalid initialization/input, 10-hit reward, wave transition and HP cap checks.
- CMake/CTest registration is wired into the portable core build.

## Deliberate non-claims

The host now has a playable **engineering prototype**: start Bubble Hunt, click the ten moving bubbles, and complete a ten-hit wave. A separate two-phase Wallet model now applies XP/level/HP rules and can encode its state as NUWB/1, but the host does not yet write it to durable storage or wrap it in a NUDb/1 bundle. XP and HP therefore remain session-only. The game is currently linked into the host as a prototype rather than loaded through a NUPK/1 package. Durable file persistence, NUDb/1 Save/Wallet integration, transaction history, keyboard target navigation, full behavior parity/replay tests, NUPK/1 payload, manifest binding and human Windows testing remain open.

## Next L2 acceptance gates

1. C90 -Wall -Wextra -Werror -pedantic build and CTest pass.
2. Add a host-owned presentation adapter without changing the protected Gateway/controller contract.
3. Render moving targets and route pointer/keyboard activation into this model.
4. Connect event deltas to a transactional Save/Wallet adapter; prove save failure does not award transient balances.
5. Add replay fixtures from the browser implementation and compare wave, XP and HP transitions.
6. Build a NUPK/1 package and bind the official ID nu.gen1.bubble-hunt only after manifest, digest, dependency and package tests pass.
7. Human test the installed launcher and game on the supported Windows test matrix.

No step above is considered complete without reproducible test evidence.
