# Gate Pack text-free portal — implementation record

- Record: NUGS-GATE-PACK-PORTAL-UI-20261211-01
- Authority: owner contract and direct clarification, 2026-12-11
- Status: PRE-IMPLEMENTATION / baseline evidence recorded
- Working line: repository default branch (no new branch created)
- Product source pre-change SHA immediately before the first runtime-file write: `097d4553e6af8061da73c586f1f39ab20a9f608f` (this includes the preceding DOC-ONLY change record; `77d62f004ef248b48b4dfa778a118170d610f617` is the pre-record documentation baseline)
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


## Implementation commits and verification state

- `pack-hub/pack-gate.js`: `3138da4c6a123983af020b45aa97eb5735b8098c` — removed visible portal words; the existing screen-reader label remains.
- `pack-hub/pack-gate.css`: `c6fd0f167f7a988c59616e921e34f96d622579e0` — replaced the labelled rectangular control with a visually distinct portal/ring control.
- `tests/dual_pack_hub_browser_smoke.py`: `11f57ac0adac8440e92885ec258785537510946f` — asserts zero visible portal text and an accessible name in both Main and Emergency.
- Product current head at this record update: `11f57ac0adac8440e92885ec258785537510946f`.
- Exact-head push workflows: baseline capture run `48758807426`, pre-transfer machine gate `48758807494`, Arcane Shield/Mana `48758807354`, graphics `48758807393`, Studio export `48758807483`, publication security `48758807401`, Issue Mentor tests `48758807330`.
- Initial completed checks: Arcane Shield/Mana PASS; graphics PASS; Studio export PASS; publication security PASS; Issue Mentor tests PASS. Baseline capture and pre-transfer gate were still running at the time of this update.
- The manual dual-pack Pages deployment workflow is not dispatched by the available GitHub connection. Do not claim that the modified portal is live until a successful exact-SHA dual-pack deployment and served-browser verification are recorded.


## QA deployment and served verification

- Product Source: `8b06fd39d289e84950b29b8ff47caf0f4749135f`
- Main Live-Pack: `2a2ba0a907485fb79f473cf86a62edd47a9e664b`
- Emergency Live-Pack: `b3fff4152d7de3f07c97060b7697ed41de35be82`
- [Dual-pack deployment run 48759226254](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/48759226254): SUCCESS.
- The exact-SHA build and dual-pack staging checks passed.
- Real-browser Chromium smoke passed for text-free Main and Emergency portal controls, accessible names, both transition directions, Emergency refresh persistence, 24-hour inactivity expiry, Emergency cleanup on confirmed exit, Main-memory preservation, three Gateway destinations in order, same-pack Studio Gateway, and absence of Gate Pack outside Home.
- Pre-deployment archives and post-deployment archive/read-back passed.
- Public served hub, Main and Emergency routes and pack identities were verified against the exact SHAs above.
- QA URL: https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html
- Human QA remains PENDING; owner product approval remains PENDING. This deployment is a QA tester candidate, not production release.


## Final portal geometry correction and latest live QA deployment

- CSS geometry correction: `pack-hub/pack-gate.css` commit `d74f209a8aea2955e07f0b45cdf47efe82b44fd2` anchors the portal rings to the actual portal control.
- Final Product Source SHA: `d74f209a8aea2955e07f0b45cdf47efe82b44fd2`.
- Main Live-Pack SHA: `2a2ba0a907485fb79f473cf86a62edd47a9e664b`.
- Emergency Live-Pack SHA: `b3fff4152d7de3f07c97060b7697ed41de35be82`.
- [Final dual-pack QA deployment run 48760618404](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/48760618404): SUCCESS.
- Exact local Chromium dual-pack smoke, pre-deployment archive/read-back, public served-route and identity verification, and post-deployment archive/read-back: PASS.
- Browser evidence artifact: `nugs-dual-pack-browser-smoke` (artifact ID `16510671649`).
- The deployment includes the final text-free portal CSS. Human QA remains PENDING; owner product approval remains PENDING.
