# N.U Bubble Hunt — native Generation 1 port work

- Work item: L2-G1-BUBBLE-HUNT-NATIVE-001
- State: GEN1-ABI-REGISTERED / HOST-PLAYABLE-PROTOTYPE / NUDb-WALLET-STORE-IMPLEMENTED / LOCAL-WALLET-TEST-PASS / CI-READBACK-PENDING / NUPK-DYNAMIC-BINDING-PENDING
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

- native/nu_bubble_hunt.h and native/nu_bubble_hunt.c: portable C90 deterministic model; source-aligned 10-target placement (height-derived 26–44 px margin, 70 px top spawn, 48 px spacing with 23 px fallback), radius 25–39, fractional horizontal/vertical drift, vertical bounce at 55 px and height-radius-40, and hit radius+10.
- native/nu_gen1_game.h: versioned Generation 1 adapter ABI (generation, ABI major/minor, state size, init/tick/activate/snapshot callbacks and generic render/event structures).
- native/nu_bubble_hunt_adapter.c and native/nu_gen1_registry.c/.h: official ID nu.gen1.bubble-hunt registered behind the adapter ABI; the host resolves by ID and consumes generic snapshots rather than calling the game model directly. NU_G1ResolveManifest matches parsed manifest ID/generation/ABI metadata to a registered adapter, but does not authenticate it and is not yet called by Package Manager.
- native/nu_bubble_gdi.h and native/nu_bubble_gdi.c: Win32 GDI renderer consumes only the generic Generation 1 render snapshot.
- native/win32_host.c: Play Bubble Hunt entrypoint, host-owned 33 ms simulation timer, client-coordinate input mapping and mouse activation. This does not alter the browser Gateway/controller contract.
- Ten moving targets per wave, deterministic seeded target generation, fractional pixel drift and wall reflection; bubble radii follow the source range (25–39 logical pixels).
- Coordinate activation with circular hit testing using the source's radius + 10 interaction margin and invalid-coordinate rejection. A target is consumed once and is not respawned during the wave.
- Ten initial targets, matching the browser round's ten target objects.
- Explicit event output for hit identity, XP delta, wave completion and optional HP restoration.
- native/nu_bubble_wallet.c and .h: two-phase wallet state transitions for begin-wave, per-target idempotent +1 XP, level thresholds, wave settlement and conditional +1 HP.
- NUWB/2 fixed 3072-byte wallet-state encoding with CRC32 and strict decoder; 24-entry transaction ledger (aggregated XP/HP wave settlements using GAME_REWARD and WAVE_HP_COMPLETION categories), 500 settled-wave idempotency IDs, monotonic wave IDs and UTC transaction timestamps. Valid NUWB/1 84-byte saves are decoded and migrated automatically. State changes are returned as a next-state copy so the host can persist before committing in-memory state.
- native/nu_wallet_store_win32.c: per-user path under %APPDATA%/N.U/Save/profile.nudb; NUDb/1 Wallet-class wrapping; sibling temporary write, FlushFileBuffers, and MoveFileEx replace/write-through.
- Startup recovery settles any persisted active wave exactly once: partial wave XP remains, but no HP completion reward is granted; a 10-hit wave receives the conditional HP reward. Corrupt Wallet files are fail-closed and not overwritten.
- native/tests/test_bubble_wallet.c: XP threshold, duplicate-target rejection, 10-hit settlement, HP cap, two-phase rollback boundary, active-state round-trip and NUDb/1 Wallet-entry round-trip.
- native/tests/test_gen1_registry.c: official-ID lookup, unknown-ID rejection, ABI compatibility, state-size validation and generic adapter dispatch through all ten hits.
- native/nu_wallet_store_win32.c and native/tests/test_wallet_store_win32.c: per-user file persistence, atomic replacement failure, old-save preservation, corruption rejection and repair-path tests; Windows execution is being added to CI.
- native/tests/test_bubble_hunt.c: deterministic seed, invalid initialization/input, 10-hit reward, wave transition and HP cap checks.
- CMake/CTest registration is wired into the portable core build.

## Deliberate non-claims

The host now has a playable **engineering prototype**: start Bubble Hunt, click the ten moving bubbles, and complete a ten-hit wave. XP/level/HP Wallet state is persisted in a per-user NUDb/1 file, using the NUWB/1 schema and atomic write-before-commit transitions. This is Wallet-only persistence: Save/Profile/User Assets, full transaction history, browser localStorage migration, keyboard target navigation, replay parity, independent NUPK/1 module payload/manifest binding and human Windows testing remain open. The game adapter is still statically registered in the host rather than discovered/loaded from a NUPK/1 payload by the Package Manager.

## Next L2 acceptance gates

1. Confirm the new Windows-runner CTest job executes nu_wallet_store_tests with assertions enabled in Release mode; prove failed atomic replacement preserves the previous valid profile.
2. Inject write/flush failures and test restart recovery on real Windows; add a native transaction-history view and replay tests for duplicate wave/target IDs, transaction sequence rollover and 500-wave retention.
3. Extend the NUDb bundle with separate Save, Profile, User Assets and Settings entries while preserving unknown/existing entries during Wallet updates.
4. Implement browser localStorage export/import with preview, schema validation and explicit merge/replace confirmation.
5. Add keyboard target navigation and compare input semantics with the browser source.
6. Add replay fixtures from the browser implementation and compare wave, XP, level and HP transitions.
7. Replace static registry discovery with validated NUPK/1 package/module loading through Package Manager while retaining the adapter ABI; bind the official ID nu.gen1.bubble-hunt only after manifest, digest, dependency and package tests pass.
8. Human test the installed launcher and game on the supported Windows test matrix, including crash/restart recovery and uninstall data preservation.

No step above is considered complete without reproducible test evidence.
