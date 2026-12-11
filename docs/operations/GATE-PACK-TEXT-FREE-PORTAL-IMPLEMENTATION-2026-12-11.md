# Gate Pack text-free portal — implementation record

- Record: NUGS-GATE-PACK-PORTAL-UI-20261211-01
- Authority: owner contract and direct clarification, 2026-12-11
- Status: PRE-IMPLEMENTATION / baseline evidence recorded
- Working line: repository default branch (no new branch created)
- Product source pre-change SHA: `77d62f004ef248b48b4dfa778a118170d610f617`
- Main Live-Pack SHA: `2a2ba0a907485fb79f473cf86a62edd47a9e664b`
- Emergency Live-Pack SHA: `b3fff4152d7de3f07c97060b7697ed41de35be82`

## Owner requirements

- Gate Pack appears only on Home, only when the exact active Emergency candidate is valid.
- Its visual control is a portal with no visible text, label, caption, or option list.
- Press-and-hold opens a neutralized, paused translucent notice with the correct English question and explicit confirm/decline actions.
- Gateway is a different control, never on Home, with exactly Profile → List/Menu → same-pack Home in applicable in-pack views.
- Pack switching, memory isolation, 24-hour Emergency inactivity expiry, and candidate retirement remain unchanged.

## Baseline and recovery evidence

- Served runtime baseline capture: [workflow run 48745031516](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/48745031516), SUCCESS.
- Baseline artifact: `served-runtime-baseline-3657904c75984abd0583b5eaad616de2058914ee`, artifact ID `16499863755`, 8,186,994 bytes.
- Baseline run captured the 65-file dual-pack public runtime, browser evidence and independent private Archive read-back.
- The latest dual-pack deployment before this change: [workflow run 48746743833](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/48746743833), SUCCESS. It used the exact same Main and Emergency pack SHAs recorded above, performed local Chromium dual-pack smoke, verified the served routes and identities, and created verified pre-deployment and post-deployment archives.
- Product source comparison from baseline source `3657904c75984abd0583b5eaad616de2058914ee` to deployed source `f077d22ed0115531f60d55930532fa9df9b77347` showed only a documentation change; no Product runtime file changed. The two subsequent default-branch commits also only updated documentation.
- PRE-CHANGE source recovery target is the immutable Product commit SHA above. No new branch was created. A dedicated new tag/ref could not be created with the available GitHub connection; do not claim a named PRE-CHANGE tag exists. The exact commit SHA and baseline/deployment artifacts are retained as recovery evidence.

## Intended implementation scope

- `pack-hub/pack-gate.js`: remove all visible portal words; retain screen-reader accessible name; keep hold gesture, candidate registry/passport verification, direction-specific notice, confirm/decline, Main memory and Emergency TTL/cleanup semantics.
- `pack-hub/pack-gate.css`: replace the text button styling with a distinct text-free portal visual; preserve translucent notice and neutralized backdrop.
- `tests/dual_pack_hub_browser_smoke.py`: assert portal has no visible text and remains accessible; exercise both transition directions, refresh persistence, 24-hour expiry, memory cleanup, Gateway order and Studio Gateway.
- Add focused contract assertions in the existing dual-pack builder tests as appropriate.

## Exclusions

No changes to Main or Emergency game runtime, Gateway pause/controller implementation, pack passports, registry semantics, candidate QA evidence, production approval, public release, protected HUD, credentials, permissions, workflow definitions, or branch protection.

## Required verification

1. Focused Python builder tests and syntax checks.
2. Dual-pack browser smoke on desktop and mobile, including both portal directions, no-active-candidate absence, neutralized notice, confirm/decline and memory behavior.
3. Build from exact Product/Main/Emergency SHAs and verify the generated registry/passports.
4. Verify exact deployed identities and served assets before handing the QA URL to testers.
5. Human QA remains pending until testers submit reports; machine PASS is not owner acceptance.

## Recovery

Restore the two scoped source files from Product commit `77d62f004ef248b48b4dfa778a118170d610f617` if a critical regression is proven. Preserve reports and the candidate's immutable evidence. Do not delete the candidate or roll back unrelated work.
