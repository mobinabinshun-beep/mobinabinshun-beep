# N.U Wave & Wallet Transaction Economy
**Status:** Canonical archived economy specification / future implementation reference  
**Date:** 2026-11-15  
**Scope:** Generation 1 game modules, HP economy, Global N.U Wallet, transaction history and store spending  
**Authority:** This document fixes the meaning of *Wave* in two separate economic contexts. It documents intended product rules; it does not claim that every rule is already implemented in the current prototype.

## 1. Core rule: Wave has two distinct economic meanings

The word **Wave** is intentionally used in two related but different ways. Implementations and documentation MUST keep these meanings separate.

### 1.1 HP-economy Wave: completed mission unit

An HP Wave is the successful completion of the full mission for one game interaction page/round.

- In the three core Generation 1 random games, one full mission consists of **10 successful interactions**.
- These 10 interactions are positive/successful interactions. There are no negative interactions in the core trio's interaction counter.
- A missed click or unsuccessful attempt does not count toward the 10 successful interactions.
- Completing all 10 successful interactions completes the HP Wave.
- The current Generation 1 prototype awards **+1 HP** on round completion, capped at the maximum HP of 10. This is the existing prototype rule and must not be confused with wallet transaction aggregation.
- Leaving, closing or abandoning a round before the full mission is complete does not complete an HP Wave and does not earn the completion HP.
- A new launch/restart creates a new round/Wave identity; progress from separate rounds must not be combined to complete one HP Wave.

This definition is about mission completion and HP eligibility, not the number of wallet ledger rows.

### 1.2 Wallet-income Wave: aggregate receipts by asset/reward category

For incoming wallet transactions, a Wave is the aggregation boundary for all successfully earned units in each reward/asset category during that game run.

- Count every successful earning interaction during that Wave.
- On Wave settlement/exit, aggregate the earned amount for each asset/reward category into one incoming transaction row per category.
- Do not create a separate wallet-history row for every click, tap, bubble, shot or other low-level interaction.
- The player may leave at any time. Successfully earned amounts up to that point are retained and settled; incomplete/unsuccessful interactions earn nothing.
- An abandoned/incomplete HP Wave can still have incoming wallet receipts for successful interactions. HP completion eligibility and wallet-income settlement are independent.
- A Wave with no successful earning interaction produces no zero-value income row.
- Each aggregate is settled once only, using a stable idempotency key based on the player, game, Wave ID and asset/category.

Examples:
- Bubble Hunt: 5 successful bubbles = one incoming row of **+5 XP** for that Wave.
- Mana Collector: 7 successful Mana collections = one incoming row of **+7 Mana**.
- Chaos Attack: 4 successful shots = one incoming row of **+12 XP** (4 × 3 XP). Its Mana cost is recorded separately as an outgoing expense (see section 3).

A Wave can therefore produce more than one aggregate row if it affects more than one asset/category (for example, XP earned and Mana consumed). The aggregation key is the Wave plus the asset and transaction direction/category, not the raw interaction.

## 2. Core Generation 1 game reward rules

| Game | Successful interaction | Incoming reward |
|---|---|---:|
| Bubble Hunt | One bubble successfully hunted | +1 XP |
| Mana Collector | One Mana successfully collected | +1 Mana |
| Chaos Attack | One Chaos mass successfully neutralized by an N-BI shot | +3 XP |

- Each core round has a maximum of 10 successful target interactions.
- Missed/unsuccessful interactions do not advance the successful-interaction count and do not earn rewards.
- At **N-BI cannon upgrade level 0**, a successful shot costs **10 Mana**. The owner-confirmed upgrade curve is defined in Section 11: each purchased level reduces the per-shot cost by exactly 1 Mana, down to a minimum of 1 Mana. The cost is therefore `max(1, 10 - upgradeLevel)`; do not treat the base-level price as universal after an upgrade.
- For a Wave with (n) successful Chaos shots, the incoming reward is +(3n) XP and the outgoing Mana cost is `-(n × currentNbiShotCost)`, recorded as separate aggregates.

## 3. The wallet has two transaction directions / models

The Global N.U Wallet transaction history MUST distinguish these two directions:

### 3.1 Incoming / received (positive)

Money-like or game assets credited to the player:
- XP earned from eligible game interactions;
- Mana collected;
- HP granted for completing an HP-economy Wave, where HP is represented in the wallet ledger;
- other explicitly configured game rewards, grants, refunds or incoming transfers.

Incoming records use a positive signed amount and a clear **Received / Incoming** classification.

### 3.2 Outgoing / spent (negative)

Assets deducted from the player:
- XP spent to buy a Golden HP Capsule or another Store item;
- Mana consumed by N-BI shots or other explicitly priced game actions;
- assets spent in purchases, exchanges, fees or other authorized costs.

Outgoing records use a negative signed amount and a clear **Spent / Outgoing** classification.

Example: purchasing one Golden HP Capsule at the current prototype price creates one outgoing XP transaction of **-10 XP**. The purchased capsule is a separate credited inventory item if the wallet ledger tracks item inventory; do not mislabel the XP deduction as an incoming reward.

**Important:** “positive/negative” describes the direction of asset movement in the wallet. It does not describe positive or negative gameplay interactions. The three core games' successful-interaction counter remains positive-only.

## 4. Transaction record contract

Each aggregate wallet row should contain, at minimum:

- transaction ID;
- player/profile ID;
- game or service source;
- Wave/session ID when applicable;
- asset/currency code (XP, Mana, HP, Credits, etc.);
- direction: INCOMING or OUTGOING;
- signed amount;
- category/reason (GAME_REWARD, WAVE_HP_COMPLETION, GAMEPLAY_COST, STORE_PURCHASE, EXCHANGE, REFUND, etc.);
- successful interaction count and reward/cost rate when applicable;
- timestamp and resulting balance;
- settlement status and idempotency key.

A store purchase or exchange operation is its own completed economic operation, not a game-interaction Wave. It still creates the appropriate outgoing and/or incoming ledger entries.

## 5. Settlement lifecycle and integrity

1. Create a unique Wave ID when a game round starts.
2. Track successful interactions and earned/spent amounts by asset/category in the active Wave.
3. On player exit, round completion or other terminal event, freeze the Wave result.
4. Settle each non-zero asset/category aggregate exactly once.
5. Separately evaluate whether the HP-economy mission was completed (10 successful interactions in the core trio); if complete, apply the configured HP completion reward once.
6. Mark the Wave settled/closed. Repeated exit events, reload recovery or retry requests must not duplicate rewards, costs or HP.
7. A new launch creates a new Wave ID; it must never resume or merge a previously closed Wave unless an explicit recovery policy says so.

The wallet is the authoritative cross-game ledger. A game-scoped asset profile is only a projection of that game's assets and must not independently mint, duplicate or re-settle wallet balances.

## 6. Worked examples

| Scenario | HP Wave complete? | Incoming aggregate | Outgoing aggregate |
|---|---|---|---|
| Bubble Hunt: 1 successful hunt, then exit | No | +1 XP | — |
| Bubble Hunt: 5 successful hunts, then exit | No | +5 XP | — |
| Bubble Hunt: 10 successful hunts | Yes; +1 HP under current prototype rule | +10 XP | — |
| Mana Collector: 7 successful collections, then exit | No | +7 Mana | — |
| Chaos Attack: 4 successful shots, then exit | No | +12 XP | -40 Mana |
| Chaos Attack: 10 successful shots at N-BI upgrade 0 | Yes; +1 HP under current prototype rule | +30 XP | -100 Mana |
| Chaos Attack: 10 successful shots at N-BI upgrade 1 | Yes; +1 HP under current prototype rule | +30 XP | -90 Mana |
| Chaos Attack: 10 successful shots at N-BI upgrade 2 | Yes; +1 HP under current prototype rule | +30 XP | -80 Mana |
| Enter a game and exit without a successful interaction | No | No row | No row |
| Buy one Golden HP Capsule | Not a game Wave | Capsule inventory credit if tracked | -10 XP |

The HP reward shown above follows the current prototype's round-completion behavior. If the product owner changes the HP reward amount or eligibility, update this canonical specification and the game economy configuration together.

## 7. Implementation boundaries and current-state warning

This document is the **canonical specification**. The public demo candidate on branch `feat/public-demo-wave-wallet-human-test-2026-11-15` now implements a browser-local Wave settlement path for the three Generation 1 core games: each launch creates a Wave ID; successful rewards and N-BI Mana costs are aggregated by asset/category; exit, new round, ten-success completion, page unload and interrupted-session recovery close the Wave; and settlement rows carry direction, signed amount, interaction count, resulting balance and an idempotency key. The Wallet transaction view presents Incoming / Received and Outgoing / Spent records. Store purchase and capsule-use movements are represented as separate asset-direction rows.

This is a **local demo implementation only**, not production wallet infrastructure. It uses localStorage, a bounded local transaction history and client-side idempotency. It does not provide server authority, cross-device consistency, authenticated ownership, tamper resistance, cloud recovery or production-grade durable idempotency. Manual browser/device acceptance is pending. Do not claim operational financial or online-wallet compliance.

Do not:
- create one history row for every low-level click;
- combine HP mission completion with wallet income aggregation into one meaning;
- discard successfully earned rewards merely because the player exits before 10 interactions;
- grant HP for an incomplete HP Wave;
- treat a gameplay cost as a negative interaction;
- settle a Wave more than once;
- duplicate a game reward in both the game profile and the global wallet.

## 7.1 Casino betting is a separate wallet operation

N.U Casino bets are not core-game Waves. Each casino round is an independent operation with a round ID: the wager is recorded as an outgoing/spent wallet row, and any non-zero payout is a separate incoming/received row. The casino uses spendable assets from the shared wallet and does not mint a separate casino-only balance. The betting ladder and existing mini-game payout rules are defined in [NU-CASINO-WALLET-BETTING-ECONOMY.md](NU-CASINO-WALLET-BETTING-ECONOMY.md). All casino values remain local virtual demo assets with no monetary value.

## 8. Canonical terminology

- **HP-economy Wave:** one completed 10-successful-interaction mission in a core Generation 1 game round.
- **Wallet-income Wave:** the per-game-run aggregation boundary for incoming earned assets, grouped by asset/reward category.
- **Incoming / Received:** positive asset movement into the player's wallet.
- **Outgoing / Spent:** negative asset movement out of the player's wallet.
- **Game Asset Profile:** game-specific projection of assets.
- **Global N.U Wallet:** authoritative cross-game asset balances and consolidated transaction ledger.

This document is the canonical reference whenever future design, implementation, QA, or code review asks what a Wave means or how positive and negative wallet transactions are recorded.

## 10. Owner-confirmed Mana / Arcane Shield extension (2026-11-18)
This extension preserves Sections 1–9 and the dual Wave meanings above. The detailed implementation contract is [Mana Capsule, N-BI Cannon & Arcane Shield Specification](NU-MANA-CAPSULE-ARCANE-SHIELD-SPEC.md).

- A gameplay Wave is the round ID created at game launch; the HP-economy completion threshold remains 10 successful interactions. Wallet-income aggregation remains a separate settlement concern.
- Arcane Shield's one-activation-per-Wave limit is keyed to that gameplay Wave ID, never to the number of ledger rows or page visits.
- Mana container level 1–9 means 1–9 permanent refillable containers, each with fixed 10-Mana capacity (10–90 total). Mana Collector refills them; spending empties Mana but does not destroy a container slot.
- One full container pays for one level-1 N-BI shot (10 Mana) or one full shield charge (10 Mana). These are mutually exclusive uses of the same resource.
- A shield charge activates 10 defense immediately. Each Chaos hit consumes one charge unit; remaining charge carries to the next Wave, with no auto-refill or top-up.
- Shield level 1 charges through Store only. Shield level 2 enables one manual holographic charge during gameplay per Wave. All charge attempts consume one full container.
- Shield spend is a separate outgoing Mana transaction category from N-BI shot cost. Failed actions create no spend.
- Remaining Chaos masses must resolve their damage when the player leaves the visible game surface; target resolution and wallet settlement must be idempotent.
- Historical Wave settlement, +3 XP per successful N-BI neutralization, +1 HP for a completed 10-success HP Wave, and all existing wallet aggregation rules remain intact.


## 11. Owner-confirmed upgrade progression and Chaos 10-target economy (2026-12-14)

This section incorporates the detailed owner-confirmed contract in [NU-MANA-CAPSULE-ARCANE-SHIELD-SPEC.md](NU-MANA-CAPSULE-ARCANE-SHIELD-SPEC.md), especially its upgrade/progression sections. It supersedes the earlier base-level-only N-BI cost wording and any reading of the 10-shot / -100 Mana example as applying to every cannon level.

### 11.1 Ten successful interactions

- Every Chaos Attack Wave has exactly **10 target opportunities**.
- A Wave completes its HP-economy mission only after **10 successful N-BI neutralizations**.
- Misses, blocked shots, insufficient-Mana attempts and failed persistence do not count as successful interactions and earn no XP.
- Every successful N-BI neutralization earns **+3 XP**.

### 11.2 N-BI cannon progression

- Wallet field `upgrade` is the cannon's purchased upgrade level, from **0 through 9**.
- Each upgrade step costs **10 N Credits** and reduces the cost of each successful N-BI shot by **1 Mana**.
- Current shot cost is `max(1, 10 - upgrade)` Mana.
- At level 0, ten shots cost 100 Mana; at level 1, they cost 90; at level 2, they cost 80; at level 9, they cost 10.
- Cannon upgrades are Store operations outside an active Wave, recorded as outgoing N Credit transactions with idempotency.

### 11.3 Mana capacity and credit progression

- Mana capacity is **1–9 permanent refillable containers**, each holding 10 Mana; maximum capacity is 90 Mana.
- Each capacity upgrade costs **1 X Credit**, adds one permanent container and grants its initial **+10 Mana**. Spending Mana empties the balance; it does not destroy a container.
- Each 10th Player Level grants **1 X Credit**.
- The player may explicitly convert **100 X Credits into 1 N Credit**, one-way only. Conversion is not automatic and is recorded as separate outgoing/incoming credit transactions.
- Mana Collector grants **+1 Mana** per successful collection, subject to the capacity ceiling.

### 11.4 Arcane Shield progression and current implementation boundary

- One full Shield charge costs **10 Mana** and immediately activates **10 defense units**.
- Each incoming Chaos hit consumes one defense unit; any remaining charge carries into the next Wave. No automatic refill or top-up is allowed.
- Shield Level 1 is charged through Store. Shield Level 2 unlocks one manual in-game charge per gameplay Wave. Each successful activation consumes the same 10 Mana; it is mutually exclusive with using that Mana for N-BI shots.
- The canonical Shield specification and historical QA issue #204 do **not** define a purchase price or purchase method for Shield Level 2. The inspected Live-Pack runtime contains the Level-2 state gate and charge action, but no Shield-Level upgrade purchase function or Store CTA. Therefore Level-2 acquisition remains unavailable/UNKNOWN; do not invent a cost, infer one from N-BI pricing, or mutate the save to bypass the gate.
- No Shield tiers beyond Level 2 or additional defensive effects are specified.

### 11.5 Feasibility examples under the 90-Mana capacity

- **N-BI level 1 upgrade:** 10 shots × 9 Mana = 90 Mana; this completes the ten-success mission with nine full containers.
- **N-BI level 2 upgrade + Shield Level 2:** 10 shots × 8 Mana = 80 Mana, plus one 10-Mana Shield charge = 90 Mana. This demonstrates the shared-resource choice; it does not define how Shield Level 2 is purchased.
- At cannon level 0, the player cannot complete ten shots from a 90-Mana balance. Progression through the already-defined cannon upgrade and Mana-capacity systems is the intended economy path; do not reduce target opportunities to hide the shortfall.

### 11.6 Verified runtime evidence — 2026-12-14

- Canonical runtime: `mobinabinshun-beep/Live-Pack@main`.
- Exact deployed Pack SHA / Build ID / Runtime Commit: `f5b263011075160d8cea87978641d31a83971ff2`.
- Same-SHA foundation tests and Playwright browser smoke: [run 49384599187](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49384599187) — PASS; includes 10 Chaos target opportunities and ten successful browser interactions with one N-BI upgrade.
- Same-SHA pack push validation: [run 49384599305](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49384599305) — PASS.
- Canonical public deployment and build-identity read-back: [run 49384891146](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49384891146) — SUCCESS. The deployment log confirms the exact public URL and stamps Build ID, Pack SHA, packCommit and runtimeCommit to the SHA above.
- Public human-test URL: https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html
- Human QA and Owner Product Approval remain separate and PENDING. This is a QA preview, not production release.


## 12. Owner clarification — cross-game asset economy (2026-12-15)

This section adds the cross-game economy rules and supersedes Section 11 only for the latest owner-defined progression order and named N-BI levels; Wave identity, reward aggregation, positive/negative ledger directions, idempotency and the ten-success Chaos requirement remain separate and unchanged.

- Automatic Generation 1 rewards: each successful Bubble Hunt bubble = +1 XP; each successful Chaos/N-BI neutralization = +3 XP; each successful Mana collection = +1 Mana.
- Every 100 XP is automatically consumed into one Level and the XP accumulator resets to zero without going negative.
- The latest progression path is Level → N Credit → X Credit; X Credit is the highest-value token/credit. Credits can be converted/reversed at the player's choice. Exact thresholds and reverse rates were not restated and must not be guessed.
- The earlier rule every 10 Player Levels → 1 X Credit and manual 100 X → 1 N Credit is now historical where it conflicts with the latest order; it is not the active progression reference.
- N-BI has nine named levels: Level 1 = 10 Mana per shot through Level 9 = 2 Mana per shot. The earlier implementation's extra 1-Mana endpoint is outside this named-level curve.
- Eligible assets may move between Segane and SIM PIXEL through explicit mappings; local Save, world time and game-specific progression remain independent.
- Pixel Art Studio XP is an outbound source for other games; incoming game assets do not become Studio-specific XP.
- Brick challenge games use their own run score; 10 score = one Rank/Level/Star = 1 X Credit by the owner's exchange rule, with difficulty thresholds allowed to vary by game.
- Canonical detailed reference: [NU-UNIVERSE-CROSS-GAME-ASSET-ECONOMY-MASTER-REFERENCE-fa.md](https://github.com/mobinabinshun-beep/Repository/blob/main/Operations/2026-12-15/NU-UNIVERSE-CROSS-GAME-ASSET-ECONOMY-MASTER-REFERENCE-fa.md).

The runtime audit in that reference records the current mismatches. This section does not claim that cross-game transfer, reversible X/N conversion, Brick-game payout or the new cannon cap are already implemented.
