# Owner live-QA correction record — runtime identity, Gateway, Mana capsule and game scope

- **Record ID:** NUGS-OWNER-QA-2026-12-11-001
- **Date:** 2026-12-11
- **Authority:** direct repository-owner browser test and correction in the project conversation
- **Status:** OWNER-REPORTED / SOURCE-CANDIDATE-COMMITTED / MACHINE-QA-IN-PROGRESS / PUBLIC-DEPLOYMENT-NOT-STARTED / HUMAN-RETEST-REQUIRED
- **Scope:** Main Live-Pack, Emergency Live-Pack, Product dual-pack builder, Launcher, Home menu, Generation 1 HUD and Brain learning record
- **Branch rule:** no new branch was created; changes were made on the repositories' existing default lines
- **Safety rule:** no save schema, XP progression, LV layout, Mana economy, shield cost, cannon cost or game-rule redesign was intended by the focused display corrections

## 1. Owner's observed failures

The owner entered the public tester route and directly reported:

1. Gate Pack did not announce which pack was currently running.
2. Launcher → Identities did not identify the exact pack currently serving the tester.
3. Launcher Gateway had disappeared, so the tester could not reach Profile, Menu or Home from that page.
4. The Mana capsule appeared to empty when it reached full and the empty container disappeared after a spend.
5. The Emergency HUD needed the existing approved health-pill and Arcane Shield SVG assets and the Shield control in the correct HUD position.
6. The Home hero's Launcher, Library and Casino calls-to-action created visual clutter; Launcher and Casino belong in the menu, and the Library route should also be discoverable there.
7. Menu choices need both short words and recognizable visual cues for children and people with limited reading ability.
8. SIM PIXEL is still not the full SIM PIXEL product; its design documents must be recovered and followed.
9. Casino is a Generation 1 product. Earlier Generation 2 attribution was an assistant interpretation error, not an owner-approved product decision.
10. A future visual-background surgery must be kept on the work plan; the owner referenced interactive visual notifications, colored/neon numbers, smoke/vapor and related game-space effects.

The owner also confirmed that the existing LV/XP placement and size are accepted and that the Mana bar's placement/appearance is accepted. These accepted areas are preservation constraints, not redesign invitations.

## 2. Root causes found in source

### 2.1 Gate Pack had no current-runtime passport label

The previous portal rendered only its visual control. It checked the Emergency candidate passport but did not show a separate, persistent identity for the pack currently serving the page.

### 2.2 The dual-pack builder actively removed Launcher Gateway

scripts/build_dual_pack_site.py called remove_gateway_from_launcher(...) for both Main and Emergency. The browser smoke test also asserted that Launcher must not mount Gateway. This made the missing navigation a build/test contract, not just a CSS issue.

### 2.3 Launcher identity was sourced only from build-info

nu-launcher.js populated candidate/public identities from build-info.json; it did not resolve the actual runtime pack from the root pack-registry.json and the page-local pack-passport.json.

### 2.4 Mana capsule progress wrapped at the capacity boundary

The Generation 1 HUD used state.save.mana % 10 for the capsule fill. At exactly 10 Mana the visible fill wrapped to zero. The same renderer hid the Mana bar at zero and hid the only empty capsule slot, so a spent container could not remain visible as an empty refillable container.

The wallet transaction functions already own the actual shield/shot costs. This correction is deliberately limited to display state; the drain animation remains after successful persistence.

### 2.5 Emergency Shield control was outside the HP frame

Emergency had the approved Arcane Shield SVG and control markup, but the panel was mounted outside the HP frame rather than alongside the health-pill control as in Main. It is now docked inside the HP frame.

## 3. Source corrections committed

### Product builder and Gate Pack
- Gate Pack now displays a separate current-pack identity label beside the text-free portal.
- The portal remains text-free and retains its hold-to-open interaction.
- The portal is positioned on the right side of Home.
- Identity is shown only when the current pack passport matches the corresponding registry pack commit; otherwise the label says PACK IDENTITY UNVERIFIED.
- Both Main and Emergency Launcher pages are normalized to exactly three Gateway actions in this order: profile, menu, back (Home).
- The old build-time Gateway removal is no longer called.
- The dual-pack browser smoke now requires the current pack label and the three Launcher Gateway destinations.

### Launcher
- The Identities tab now has a distinct Current runtime section.
- It resolves the active pack from ../pack-registry.json and verifies it against ./pack-passport.json.
- It displays the actual pack SHA separately from historical source candidates.
- Launcher Gateway Menu and Profile routes now return to the same pack's Home and open the real Menu/Profile view; they no longer fall back to the Library anchor.

### Home and accessibility
- The three large hero calls-to-action were removed from the hero area.
- Game Library, Launcher and N.U Casino are now available in the Home menu.
- Menu entries have topic-related emoji cues in addition to concise text.
- The public SIM PIXEL link is labelled SIM PIXEL · TEST SLICE so the current movement prototype is not represented as the completed product.

### Mana and Shield
- The first Mana capsule fill is clamped at 10 rather than wrapping with modulo.
- The Mana bar remains visible at zero, and the empty capsule slot remains visible for refill.
- The Mana display value refers to the first capsule (0–10); additional capsule slots continue to show their own fill.
- The drain animation remains after a successful wallet-state persistence for both Shield charge and N-BI shot.
- Emergency Shield panel is now docked inside the HP frame and uses the existing assets/material/nu-arcane-shield.svg.
- The existing assets/nu-hp-pill-golden-pixel.svg remains the HP capsule asset.

## 4. Preservation and no-change constraints

- LV position, size and XP rail design are owner-accepted; do not change them as part of this correction.
- Mana bar position and overall design are owner-accepted; only the full/empty capsule display bug is corrected.
- Do not change XP/Mana earning formulas, wallet economics, shield costs, cannon costs, game rules, save keys or save schema.
- Do not create a new branch.
- Do not replace or rewrite the canonical background artwork as part of this correction.
- The full visual-background surgery is a separately tracked future task and must be designed against the owner's complete historical instructions before code changes.

## 5. SIM PIXEL — correct scope and canonical sources

The current public page is only an isolated movement test slice, not the complete SIM PIXEL product. The authoritative design sources are in mobinabinshun-beep/Repository:

- RESEARCH/SIM-PIXEL-GAME-CONCEPT-fa.md — owner design and confirmed decisions.
- RESEARCH/SIM-PIXEL-DECISION-REGISTER-fa.md — decision index (DEC-004 through DEC-047 plus the demo-release decision).
- RESEARCH/SIM-PIXEL-PROJECT-ATLAS-fa.md — coverage audit and scope boundaries.
- RESEARCH/SIM-PIXEL-IMPLEMENTATION-AND-QA-RECORD-fa.md — current public slice and QA evidence.
- RESEARCH/SIM-PIXEL-CONTINUATION-HANDOFF-fa.md — continuation state.
- GOVERNANCE/SIM-PIXEL-DOCUMENTATION-AND-NO-REPEAT-PROTOCOL-fa.md — no-repeat documentation protocol.

The public movement slice must not be presented as a completed simulation, nor confused with nu-pixel-world.js, Pixel Art Studio or other similarly named systems. The full SIM PIXEL product remains OPEN against its canonical decision register. No unrequested connection to the shared Runtime/Manifest/Save/Wallet is introduced by this correction.

## 6. Casino — Generation 1 correction and remaining work

- The current Casino page and the existing Casino wallet/betting specification identify Casino as Generation 1.
- The prior attribution of its games to Generation 2 was an assistant misunderstanding and must not be repeated as project fact.
- The latest owner backlog's CAS-01 through CAS-13 requirements remain the active work reference. They include player-selected wallet asset and wager, a 50/50 result contract with gross 2× payout on win, progressive doubling after a win when the player continues, per-game windows, explicit Start, exactly-once settlement, a three-stage animation, centered result notification, background blur/focus, transaction IDs and virtual-only wallet boundaries.
- CAS-04 (loss-cycle reset details) and CAS-13 (the exact role of Casino Credits) must not be guessed. Preserve their unresolved status until an explicit owner decision or an authoritative later record is found.
- Moving Casino into the menu and preserving its Generation 1 identity does not mean the Casino redesign is complete or accepted.

## 7. Background visual surgery — deferred, not forgotten

Create a future work item for the owner-described visual pass:
- interactive and responsive background behavior;
- classic game-space notifications and interactive visual feedback;
- colored/neon numeric effects;
- smoke/vapor and related ambient effects;
- preservation of the accepted LV/XP/Mana HUD geometry and low-end-device performance.

Known related references:
- NU-WORLD-VISUAL-BIBLE-G1.5.md
- NU-WORLD-VISUAL-BIBLE-G1.6.md
- docs/background-assets-inventory-2026-11-14.md
- assets/backgrounds/README.md
- docs/operations/CLASSIC-XP-MANA-RESOURCE-HUD-RESTORE-2026-11-14.md
- docs/operations/GEN1-HUD-CAPSULE-LAYOUT-2026-11-14.md

The exact earlier owner wording for the full background surgery has not yet been reconstructed from every conversation/archive source. This record preserves the newly restated requirements but does not claim that the historical specification is complete. Do not edit the canonical background SVG until that source recovery and a focused visual plan are complete.

## 8. Historical issue/report recovery

The following existing issue records were identified as relevant historical references during this investigation: #179, #187, #204, #210 and #237. They remain references for a source-by-source audit; this correction does not silently close them or claim that all historical reports have been recovered. Continue matching each issue/report to its canonical document, implementation commit, test evidence, deployment identity and human acceptance.

## 9. Machine validation and release status

- Main Live-Pack push validation for source commit a4588853b7f45ec56d226cf744d44d29c55e2c11: SUCCESS.
- Product dual-pack machine gate, Arcane Shield/Mana regression, publication security and export regression were running at the time this record was prepared; see the linked Actions runs in the handoff summary.
- Emergency candidate integrity passed for the source state before the final shield-panel relocation; Emergency machine QA was running.
- The Emergency repository's Pages deployment workflow is explicitly disabled by its owner-scope workflow. The canonical Product dual-pack publication workflow is the release owner.
- No claim of public deployment or live verification is made for these new source commits. The current public page must not be treated as updated until the canonical dual-pack workflow publishes these exact Product/Main/Emergency SHAs and the served pages are read back.
- After deployment, rerun browser smoke for Main, Emergency, Launcher, Gateway order, exact pack identity, Mana 10/10 → spend → empty → refill, HP pill and Shield control; then request owner Human QA.

## 10. Brain learning record

This owner report is a candidate supervised example for the NUGS Brain:
- preserve the original human request and its scope;
- identify the exact source cause before proposing a fix;
- separate owner-confirmed behavior from assumptions;
- make the smallest reversible change on existing authorized lines;
- update tests and source manifests;
- distinguish source commit, machine QA, deployment verification and human acceptance;
- never claim that a model was trained merely because a report was registered.

The structured example and source-manifest entry are recorded in NU-Brain-Repository-NUGS as NOT_INGESTED until the controlled ingestion pipeline actually processes and verifies them. No model-weight training is claimed.

---
This record is additive. It does not erase the earlier reports, historical failures, unresolved Casino requirements, SIM PIXEL design decisions or the pending background visual specification.
