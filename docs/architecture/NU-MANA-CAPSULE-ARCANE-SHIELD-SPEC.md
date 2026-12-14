# N.U Generation 1 — Mana Containers, N-BI Cannon, Arcane Shield & Wave Rules
**Status:** Owner-confirmed product rules, 2026-11-18  
**Scope:** Generation 1 only. This document supersedes older provisional wording where it conflicts with the owner-confirmed rules below. It does not authorize changes to Generation 2, the adaptive/network engine, or locked classic HUD regions.

## 1. Terminology and resource model
- A **Mana container / capsule** is one independently refillable storage unit with a fixed capacity of **10 Mana**.
- A **container-capacity upgrade level** determines the number of 10-Mana containers, not the capacity of an individual container.
- Levels run from 1 through 9: level 1 = 1 container = 10 Mana; level 9 = 9 containers = 90 Mana.
- Mana Collector fills available container capacity. Each successful collection adds 1 Mana; filling one container does not change the fixed 10-Mana capacity of any other container.
- Emptying a container does not destroy the permanent container slot and does not require buying a replacement empty capsule. It becomes available to be refilled by future Mana collection.
- Total stored Mana must never exceed (container level × 10). Overflow collections at full capacity are not successful collections and must not advance successful-interaction counts or rewards.
- Container-capacity upgrades and N-BI cannon upgrades are separate upgrade tracks. Do not infer one from the other.

| Container level | Number of containers | Total Mana capacity | Level-1 N-BI shots available if all Mana is spent on shots | Full shield charges available if all Mana is spent on shield |
|---:|---:|---:|---:|---:|
| 1 | 1 | 10 | 1 | 1 |
| 2 | 2 | 20 | 2 | 2 |
| 3 | 3 | 30 | 3 | 3 |
| 4 | 4 | 40 | 4 | 4 |
| 5 | 5 | 50 | 5 | 5 |
| 6 | 6 | 60 | 6 | 6 |
| 7 | 7 | 70 | 7 | 7 |
| 8 | 8 | 80 | 8 | 8 |
| 9 | 9 | 90 | 9 | 9 |

The final two columns are alternative uses of the same Mana balance, not cumulative entitlements. Mana spent on a shot cannot also be spent on a shield charge.

## 2. N-BI cannon consumption
- At **N-BI cannon level 1**, one successful shot costs exactly 10 Mana (one full 10-Mana container).
- The 10 Mana is consumed atomically for the shot. The UI plays a short, lightweight, smooth Mana-drain animation from the relevant container/balance to zero; the animation is presentation only and must not delay or duplicate the underlying transaction.
- A shot is not fired and no shot cost is recorded unless a full required cost is available.
- A successful N-BI shot neutralizes one Chaos mass and awards **+3 XP**, consistent with the existing Generation 1 economy specification. Failed/missed input does not spend Mana or award XP.
- Existing historical worklog text describes a separate cannon-upgrade progression in which levels 0–9 reduce the Mana cost by one per level. Keep cannon level/cost configuration separate from container-capacity level. The confirmed 10-Mana price in this document is specifically cannon level 1; do not silently apply the level-1 cost to higher cannon levels or rewrite the historical cost curve without a separate owner decision.

## 3. Arcane Shield charging and operation
- Arcane Shield is a real gameplay defense, not a decorative overlay. It is purple, has its own charge indicator, and is visible/active only during Chaos Attack.
- One full 10-Mana container is transferred/attached to the shield charging interface. On successful application, that container's Mana balance becomes zero and the shield immediately activates at **10 defense/charge units**.
- The consumed Mana is not also available to the cannon. A single 10-Mana container funds either one level-1 shot or one full shield charge.
- Each incoming Chaos hit consumes one shield charge unit. The existing Generation 1 Chaos breach rule applies 1 HP per unblocked mass hit; after shield depletion, each subsequent mass applies that existing 1 HP damage. Do not change the existing damage amount as part of this feature.
- Shield does not automatically refill. A partially charged shield carries its exact remaining charge into the next Wave. No automatic refill and no stacking/top-up over an existing non-zero shield charge.
- If the shield reaches zero, later hits in that same Wave damage HP. The player cannot activate a second shield charge in the same Wave, even if the first charge is depleted.
- **Shield charge limit:** one successful shield activation per gameplay Wave ID. This limit remains in force at every shield upgrade level.
- **Shield level 1:** charging is Store-only/pre-round. No in-game recharge control is available. If the shield depletes during the Wave, remaining hits damage HP.
- **Shield level 2:** unlocks one in-game manual charge action per gameplay Wave, using the floating/holographic shield control near the Mana bar. It still consumes one full 10-Mana container, activates immediately, and cannot be used a second time in that Wave. The control must be disabled when a shield charge already exists, the per-Wave activation has been used, or a full container is unavailable.
- Shield upgrade levels beyond level 2, shield-upgrade prices, and any further defensive effects are not specified here; keep unavailable tiers hidden and do not invent values.

## 4. Chaos Attack resolution and player navigation
- Each Chaos mass is one independently resolved target/attack event under the existing Chaos Attack round.
- A successful N-BI shot neutralizes one mass and grants +3 XP.
- Arcane Shield absorbs incoming Chaos hits by consuming charge; shield absorption itself does not award N-BI XP.
- All remaining/live Chaos masses must still be resolved when the player leaves the visible game canvas/view or navigates away from the game surface. Leaving the view must not silently cancel their damage calculation. Resolve and persist the remaining hit/damage consequences exactly once before closing/settling the active Wave.
- The shield is applied before HP damage. For each hit, consume shield capacity first; only the unabsorbed damage reaches HP.
- Duplicate close, navigation, reload-recovery, and settlement events must not apply the same Chaos hit or damage twice. Use stable per-Wave/per-target idempotency identifiers.

## 5. Wave: preserve the existing dual meaning
The existing canonical Wave document defines two separate meanings; this feature preserves both:
1. **HP-economy Wave:** one gameplay round/mission, completed by 10 successful target interactions in a core Generation 1 game. Current prototype completion reward remains +1 HP, capped at 10.
2. **Wallet-income Wave:** the aggregation boundary for successful incoming/outgoing asset movements during one game run. Rewards/costs are aggregated by asset/category and settled once using idempotency keys.

For Arcane Shield, the per-Wave activation limit is keyed to the **gameplay Wave ID created when the Chaos Attack round starts**, not to the number of wallet ledger rows, page views, or transaction aggregates. A new launch/restart creates a new gameplay Wave ID and a new one-activation allowance. A Wave may still be incomplete for HP completion while its earned/spent wallet movements are settled normally.

## 6. Store, wallet, and transaction accounting
- Mana collected is an incoming Mana movement in the active Wallet-income Wave.
- N-BI shot cost is an outgoing Mana movement; shield charge cost is also an outgoing Mana movement, with a distinct category such as `ARCANE_SHIELD_CHARGE`.
- Mana container count/capacity is an upgrade attribute, not a consumable inventory count. Do not decrement the number of permanent containers when a shot or shield charge consumes Mana.
- Each actual Mana spend is recorded exactly once. Failed shots, failed shield activation, insufficient Mana, and missed interactions create no spend row.
- The Mana Collector, Wallet balance, container display, and Store upgrade display must all derive from one normalized wallet state; no separate shadow Mana balance.
- Historical Store prices and upgrade-credit curves must be recovered from archived project records before implementation. Do not fabricate prices.

## 7. UI and protected surfaces
- Use a separate shield-specific UI surface/overlay for the purple shield meter and holographic control. Do not alter the locked classic LV/XP/Mana HUD markup/styles or protected selectors without explicit authorization.
- Keep the Mana-drain animation short, low-cost, reduced-motion aware, and non-blocking. State/ledger mutation is authoritative; animation must never be the source of truth.
- Keep Generation 2 and the adaptive/network engine untouched.

## 8. Automated acceptance requirements
1. Container levels 1–9 normalize to 10–90 Mana capacity in 10-Mana increments; invalid levels clamp/reject safely.
2. One Mana collection adds exactly 1 Mana until capacity; overflow does not count as a successful interaction.
3. A level-1 N-BI shot requires and spends exactly 10 Mana once, empties one full container, neutralizes one mass, and awards +3 XP once.
4. A shield charge requires one full 10-Mana container, spends it once, activates 10 charge immediately, and produces no cannon XP.
5. One Chaos hit consumes one shield unit; after zero, damage passes to HP.
6. Partial shield charge carries across gameplay Wave IDs unchanged; no auto-refill or top-up.
7. At most one shield activation is accepted per gameplay Wave ID at all shield levels.
8. Level 1 cannot charge in-game; level 2 can charge once in-game through the holographic control.
9. A second charge attempt in the same Wave, an attempt with no full container, or an attempt while shield charge is non-zero is rejected without a wallet spend.
10. Leaving the visible game view resolves all remaining Chaos hits once; repeated exit/reload events cannot duplicate damage.
11. Wallet settlement remains idempotent and keeps HP completion eligibility separate from wallet aggregation.
12. No regression to HP capsules, casino transactions, existing Wave settlement, accessibility, mobile touch, or protected HUD/engine areas.

## 9. Human demo acceptance
Test on the public demo candidate on desktop and mobile/touch:
- levels 1, 2, and 9 container capacity and Mana Collector fill behavior;
- one-container N-BI shot drain animation and exact 10-Mana debit;
- shield attachment, instant activation, purple meter, hit-by-hit depletion and HP overflow;
- Store-only level 1 and once-per-Wave level 2 in-game charge;
- partial shield carry-over, no top-up, and one-charge-per-Wave gate;
- leaving the game view with live Chaos masses and verifying all residual damage is applied exactly once;
- Wave ID and Wallet ledger rows, no duplicate settlements;
- reduced-motion/accessibility and narrow mobile viewport.

A green CI run is not human acceptance. Do not publish/deploy the candidate until automated checks pass, a reviewer inspects the diff, and the human demo checklist is completed.

## 10.1 Owner directive — 10-interaction Chaos challenge (2026-12-14)
The owner has confirmed that Chaos Attack is a 10-successful-interaction challenge. Every round must present ten target opportunities; target count must not be reduced to the currently affordable number of shots. The player is expected to manage assets and progressively improve the N-BI cannon, Mana-container capacity, and Arcane Shield.

**Unresolved economy gate — do not silently implement a guess:** the current level-1 cannon rule costs 10 Mana per successful shot, so ten shots require 100 Mana. The current capsule-level ceiling is nine containers / 90 Mana. The existing source also derives Chaos target count from min(9, floor(mana / 10)), which contradicts the owner's ten-interaction challenge. A valid completion path must be specified for the tenth interaction and the 100-vs-90 gap. Candidate mechanisms include a documented cannon-upgrade cost curve, a documented in-wave Mana recovery mechanic, or an explicitly designed shield/target-resolution rule; none may be assumed without owner-approved values and acceptance tests. Until resolved, keep the 10-interaction product requirement recorded but mark the implementation economy-blocked. Do not claim a playable, completable 10-interaction build.

Cannon level, capsule capacity, and shield level remain separate upgrade tracks. Any Store UI must expose only upgrades that are actually available and affordable, and the wallet remains authoritative. Every cost/reward must be atomic, idempotent, and reflected once in the ledger. A failed shot does not count as a successful interaction or award XP.

## 10.2 Delivery and human-test gate
A CI pass is not human acceptance. Human QA may begin only after a public, accessible URL is supplied for the exact deployed build; the game loads, controls work, and the deployment is traceable to a commit SHA. If no such URL/build exists, status is NOT-HUMAN-TESTABLE or DEPLOYMENT-BLOCKED. Record URL, commit, deployment/artifact identity, browser/device, scenarios, and human results. Never ask a tester to validate an unavailable or non-playable build.

## 10.3 Repository workflow constraint
For this product, do not create a clone, fork, parallel repository, or new parallel branch. Continue on the canonical repository and its existing primary branch. If branch protection or permissions prevent a safe direct update, stop and report the blocker; do not create a parallel branch to bypass it. Existing historical branches are not to be deleted or merged without owner direction.

## 10.4 اجرای قواعد پیشرفت Chaos و N-BI — 2026-12-14

این بخش، وضعیت اجرایی بند 10.1 را پس از دستور مستقیم مالک در 2026-12-14 به‌روز می‌کند. مالک تأکید کرد داده‌های ارتقا قبلاً تعریف شده‌اند و باید عملیاتی شوند؛ بنابراین مقادیر بازیابی‌شده از رکورد تاریخی N-BI برای اجرای مسیر توپ به‌کار گرفته شدند.

### قرارداد فعال N-BI
- فیلد `upgrade` تعداد پله‌های خریداری‌شده است: ۰ تا ۹.
- توپ پایه با `upgrade=0` هزینهٔ ۱۰ Mana برای هر شلیک دارد؛ هر پلهٔ ارتقا ۱ Mana از هزینه کم می‌کند: `shotCost = 10 - upgrade`.
- پس از ۹ پله، هزینهٔ شلیک ۱ Mana است.
- هزینهٔ خرید هر پلهٔ ارتقای N-BI برابر ۱۰ N Credit است؛ این قیمت فقط برای توپ است و به سپر تعمیم داده نمی‌شود.
- هر شلیک موفق یک Chaos mass را خنثی و ۳ XP اعطا می‌کند. miss، شلیک مسدود یا ذخیره‌سازی ناموفق، تعامل موفق محسوب نمی‌شود و XP نمی‌دهد.

### قرارداد فعال X/N و کپسول Mana
- هر ۱۰ Player Level، یک X Credit اعطا می‌کند.
- تبدیل ۱۰۰ X Credit به ۱ N Credit فقط با اقدام صریح بازیکن انجام می‌شود؛ تبدیل یک‌طرفه، اتمیک و idempotent است.
- ارتقای ظرفیت Mana همچنان ۱ X Credit هزینه دارد، یک کپسول دائمی ۱۰-Mana اضافه می‌کند و ۱۰ Mana اولیه اعطا می‌کند؛ سقف ۹ کپسول / ۹۰ Mana بدون تغییر است.
- قاعدهٔ تاریخی ۵۰ X برای یک Mana Capsule جدید/پرکردن کپسول به‌عنوان قیمت فعال استفاده نمی‌شود؛ تصمیم قدیمی آن مسیر را حل‌نشده گذاشته بود.

### حل تعارض ۱۰ هدف و سقف ۹۰ Mana
- هر Wave در Chaos دقیقاً ۱۰ فرصت هدف دارد؛ تعداد هدف‌ها دیگر بر اساس Mana موجود کوتاه نمی‌شود.
- با یک پلهٔ ارتقای توپ، هزینهٔ هر شلیک ۹ Mana است؛ ۱۰ شلیک موفق دقیقاً ۹۰ Mana مصرف می‌کند و با ۹ کپسول ممکن است.
- با دو پلهٔ ارتقای توپ، ۱۰ شلیک ۸۰ Mana مصرف می‌کند؛ در صورت داشتن Shield Level 2، بازیکن می‌تواند ۱۰ Mana دیگر برای یک شارژ سپر خرج کند. بنابراین ۱۰ شلیک + یک شارژ ۱۰ دفاعی در سقف ۹۰ Mana جا می‌شود.
- شارژ سپر همچنان ۱۰ Mana برای ۱۰ واحد دفاع است، حداکثر یک بار در هر Wave و با انتقال شارژ باقی‌مانده طبق قرارداد فعلی.

### مرز حل‌نشدهٔ سپر
در اسناد canonical بررسی‌شده و Issue #204، قیمت و روش خرید Shield Level 2 ثبت نشده است. منطق شارژ درون Wave برای save دارای Level 2 موجود و تست‌پذیر است، اما مسیر خرید Level 2 تا بازیابی قیمت معتبر پنهان می‌ماند؛ هیچ قیمت توپ یا کپسول به سپر تعمیم داده نمی‌شود.

### پیاده‌سازی و شواهد ماشینی
- Canonical runtime: [Live-Pack](https://github.com/mobinabinshun-beep/Live-Pack), branch `main`.
- Candidate SHA: `f5b263011075160d8cea87978641d31a83971ff2`.
- Foundation tests + Playwright browser smoke: [run 49384599187](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49384599187) — PASS؛ شامل ۱۰ تعامل موفق Chaos.
- Exact-pack push validation: [run 49384599305](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49384599305) — PASS.
- این شواهد Machine QA هستند؛ Human QA فقط پس از انتشار و read-back همان SHA از URL عمومی مجاز است.


## 10.5 انتشار عمومی و مرز پذیرش انسانی — 2026-12-14

- URL عمومی canonical: https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html
- Build ID / Pack SHA / Runtime Commit سرو‌شده: `f5b263011075160d8cea87978641d31a83971ff2`.
- Deployment/read-back: [49384891146](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49384891146) — SUCCESS.
- Same-SHA browser + foundation: [49384599187](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49384599187) — PASS.
- وضعیت: `PUBLIC-LINK-AVAILABLE / HUMAN-QA-PENDING / OWNER-APPROVAL-PENDING`. تست انسانی اکنون روی همین لینک و همین SHA قابل انجام است؛ هیچ نتیجهٔ انسانی به‌جای مالک ثبت نشده است.


## 10.6 Owner clarification — cross-game progression and nine named N-BI levels (2026-12-15)

This owner clarification supersedes Section 10.4 only where the previous zero-based cannon cap/cost curve and X/N progression order conflict with the latest direct owner explanation. Other unaffected Mana-container, Shield-charge, Chaos 10-target and transaction-safety rules remain in force.

### N-BI named levels
- The owner-defined visible progression has **nine named levels**: Level 1 costs 10 Mana per successful shot; Level 2 costs 9; continuing one Mana less per level; Level 9 costs 2 Mana.
- The 1-Mana Level 10 endpoint in the earlier zero-based `upgrade=0..9` implementation is not part of this nine-level owner-defined curve.
- The previously confirmed 10 N Credit per cannon upgrade remains the recorded purchase cost unless the owner supersedes it; it does not define any Shield price.

### XP and credit progression
- Each 100 XP accumulation converts automatically into one Player Level; consumed XP resets to zero and never becomes negative.
- The latest owner-defined progression chain is **Level → N Credit → X Credit**.
- X Credit is the highest-value credit/token in the N.U network. Credits are convertible/reversible so the player can choose how to hold and use them.
- The historic rule in Section 10.4 (every 10 Levels → 1 X and 100 X → 1 N) conflicts with the latest order and is retained only as historical evidence, not as the active progression rule.
- The exact Level→N and N→X thresholds and the reverse N↔X conversion rate were not numerically restated on 2026-12-15. Do not infer them from historical ratios, Cannon price or Mana-capacity price.

### Cross-game scope
- Rewards from successful play are automatic. Eligible assets may be transferred/converted between Segane and SIM PIXEL under explicit asset mappings; game-local XP/Level/Save/world time do not merge.
- Pixel Art Studio can generate XP/asset value for other games; the reverse path into Studio-specific XP is not part of the owner-defined design.
- The complete matrix, code audit and unresolved mappings are maintained in [the N.U cross-game economy master reference](https://github.com/mobinabinshun-beep/Repository/blob/main/Operations/2026-12-15/NU-UNIVERSE-CROSS-GAME-ASSET-ECONOMY-MASTER-REFERENCE-fa.md).

### Shield Level 2 interpretation boundary
- The owner confirms one-click manual charging during a Run after the Shield Level 2 technical upgrade. The previous technical rule and current runtime limit successful activation to one per Wave. Whether the in-Run charge replaces the Store-prepared charge or is an additional second charge remains unresolved.
- Shield Level 2 purchase price/method remains UNKNOWN; no price or Store CTA is invented.

### Runtime status
The current canonical runtime has not yet been changed to this latest credit order or nine named N-BI levels. This section records the owner specification; it is not an implementation or QA claim.
