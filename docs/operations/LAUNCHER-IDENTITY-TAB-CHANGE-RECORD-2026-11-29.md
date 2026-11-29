# Launcher identity tab and public UI decluttering — 2026-11-29

## Request
Remove persistent candidate/management banners from public-facing pages. Add a compact Launcher → Identities tab, styled like a wallet section, where users can copy exact build/module identity for their own reports.

## Scope
- Remove persistent candidate strip from `index.html`.
- Remove persistent candidate strip from `pixel-art-studio.html`.
- Add a lazy-loaded Identities tab to `launcher.html` with concise cards and copy action.
- Store build and candidate identity in `build-info.json`; public entries are shown only when `liveDeploymentVerified: true`.
- Keep candidate, machine QA, human QA and owner-approval status inside the tab, not as permanent page chrome.
- Preserve calibration behavior, game runtime, Wallet, protected HUD and Studio tools.

## Baseline and recovery
- Source repository: `mobinabinshun-beep/mobinabinshun-beep`.
- Pre-change source ref: `b4ab34d6801a970a50c1abded2c77f71987b9c9c`.
- Pre-change recovery ref: `backup/pre-launcher-identity-tab-2026-11-29`.
- Implementation branch: `feat/launcher-identity-wallet-tab-2026-11-29`.
- Source-only pre-change snapshot: [Archive snapshot](https://github.com/mobinabinshun-beep/N.U-Game-Studio-Archive/tree/main/03-PROJECT-ARCHIVES/LAUNCHER-IDENTITY-TAB-PRECHANGE-2026-11-29).
- Snapshot limitation: live deployment identity was not independently retrievable; snapshot is marked SOURCE-ONLY / PARTIAL RUNTIME BASELINE, not a complete live runtime capture.

## Identity semantics
- Public identity list is empty until exact live deployment and build identity are independently verified.
- Current package source identity and the Fading + Color-Mixing Brush candidate remain copyable under Current candidates.
- Brush candidate SHA: `2b80544b35e2be4145c6b696521859fcc46399d6`.
- Machine QA: PASS, 10/10 jobs, run [46232246972](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46232246972).
- Human QA: PENDING. Owner approval: PENDING. Live deployment: UNVERIFIED.
- Feature-introduction commit remains `UNKNOWN_NOT_INFERRED`; do not infer it from the build anchor.

## Implementation candidate
- Pull request: [#252](https://github.com/mobinabinshun-beep/mobinabinshun-beep/pull/252).
- Code candidate SHA: `bdb2d3d43f84614c13ae1dcbde3f19b1ba649dec`.
- Launcher manifest: `0.1.1-preview`.
- Launcher identity: `NU-LAUNCHER-IDENTITY-TAB-2026-11-29`.
- Machine validation: 10/10 workflows passed; pre-transfer gate and desktop/mobile identity browser smoke passed in run [46247995551](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46247995551).
- Human QA and owner approval remain pending. Public Live-Pack transfer/deployment remains unverified and was not performed.

## Verification
- Required: `node --check nu-launcher.js`.
- Required: `node --test tests/nu-launcher-identities.test.js tests/nu-studio-advanced-tools.test.js tests/nu-launcher-background.test.js`.
- Required: full `node --test tests/*.test.js` and browser smoke through the pre-transfer machine gate.
- Deployment is not claimed until the candidate is transferred to the canonical Live-Pack, the public URL/build identity is checked, and post-deploy smoke is recorded.

## Post-merge status
- Source PR [#252](https://github.com/mobinabinshun-beep/mobinabinshun-beep/pull/252) merged as `eadcb82ef0c414c5290389daf8e5e34b85a31ef1`.
- Pre-release candidate recovery ref: `backup/pre-release-launcher-identity-tab-2026-11-29` at the exact tested source candidate `df8cc03cd1e8a875aec18d9d8d7ea785965e6546`; read-back of `launcher.html` matches the candidate blob.
- Pre-change recovery ref remains `backup/pre-launcher-identity-tab-2026-11-29`; archived source snapshot file hashes were verified by read-back.
- The PR candidate's 10 workflow checks passed, including the pre-transfer Node regression suite and Chromium desktop/mobile Launcher identity browser smoke.
- The canonical `Live-Pack` was not modified or deployed. Its current `launcher.html`, `index.html` and Studio page still match the pre-change pack. The public live build could not be independently fetched, so a complete live-runtime baseline and live deployment verification remain unavailable.
- Result: source implementation merged; public deployment remains `UNVERIFIED / NOT DEPLOYED`. Do not represent the live website as updated until the canonical pack is transferred and the deployed build is verified.
