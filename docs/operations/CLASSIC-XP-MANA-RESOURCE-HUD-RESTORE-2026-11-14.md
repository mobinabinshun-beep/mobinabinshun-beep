# Classic XP / Mana resource HUD restoration

**Date:** 2026-11-14  
**Baseline:** current default branch at 2026-11-15  
**Backup:** `backup/pre-classic-resource-bars-restore-2026-11-14`  
**Candidate:** `fix/classic-resource-bars-current-base-2026-11-15`  
**Status:** Refreshed candidate; automated CI and human desktop/mobile QA pending

## Source review
- Reviewed the default branch and the exact pre-layout snapshot `backup/pre-hud-capsule-layout-2026-11-14`.
- Reviewed merged PR #78, its implementation record, and conversation archive.
- The classic reference keeps the original XP/Mana bar rails, labels above the bars, and values inside the rails; LV is the leading level indicator.
- The current merged HUD had changed this to a compressed horizontal three-column lower rail with labels and values embedded inside the bars.

## Applied change
- Restore a vertical lower-left resource stack: LV first, XP bar below it, Mana bar below XP.
- Restore classic labels above each bar and values centered within each rail.
- Keep the classic bar fill gradients and state-driven values.
- Preserve mana capsule count display.
- Keep the stack responsive on narrow screens.
- Bump only the `nu-world.css` cache key in `index.html`.

## Explicit preservation
- No changes to `nu-games.js`, `nu-engine.js`, renderers, game rules, XP/Mana calculations, wallet, save data, HP capsule behavior, or shield state.
- No changes to Gateway, Home, Library, Casino, Launcher, Studio, or other routes.
- No N-BI meter is introduced; absent shield state remains absent.

## Files changed
- `nu-world.css`
- `index.html` (stylesheet cache key only)
- `tests/nu-hud-layout.test.js`
- this operations record

## Validation
- Regression assertions updated for the classic stacked layout.
- Dedicated HUD layout regression: queued for the refreshed current-base candidate.
- Graphics integrity: PASS.
- Graphics preview smoke: PASS.
- Wallet/profile and Studio export gates: FAIL in existing wallet/profile and Lore-asset assertions; no wallet or Studio files were changed by this candidate.
- Human desktop/mobile browser review: PENDING.
- Not merged and not deployed. Public demo remains unchanged pending required checks.

## Rollback
Restore `backup/pre-classic-resource-bars-restore-2026-11-14` or revert this scoped PR. Do not reset the default branch or force-push.


## Owner acceptance addendum — 2026-12-11

The repository owner directly confirmed that the current LV/XP placement and size are accepted and that the Mana bar's placement and visual design are accepted. Preserve these dimensions and do not reopen the layout redesign under the Mana capsule defect.

The new owner-reported defect is limited to the fill/display lifecycle at capsule capacity:
- a full 10/10 Mana capsule must remain visibly full until a valid Shield charge or N-BI shot is successfully committed;
- the first capsule must not wrap to 0 at exactly 10 Mana;
- after a successful spend, the same capsule remains visible as empty and can be refilled;
- the drain animation follows successful persistence, not a failed/aborted action.

This addendum does not change XP progression, level calculations, resource economics, Shield cost, N-BI cost, save schema or the accepted bar geometry. See OWNER-QA-2026-12-11-RUNTIME-IDENTITY-MANA-MENU-AND-GAME-SCOPE.md for the source diagnosis and release status.
