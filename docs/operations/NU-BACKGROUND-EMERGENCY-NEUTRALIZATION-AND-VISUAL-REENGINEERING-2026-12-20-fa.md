# N.U — Background Emergency Neutralization and Visual Re-engineering Handoff

- **Record ID:** NUGS-BACKGROUND-EMERGENCY-2026-12-20-001
- **Date:** 2026-12-20
- **Authority:** direct owner clarification in the project conversation
- **Status:** OWNER-DIRECTED / MACHINE-QA-PASS / PRE-RELEASE-BACKUP-VERIFIED / DEPLOYMENT-IN-PROGRESS / HUMAN-QA-PENDING
- **Canonical runtime:** `mobinabinshun-beep/Live-Pack@main`
- **Product deployment and governance:** `mobinabinshun-beep/mobinabinshun-beep`
- **Related record:** [Owner QA record, 2026-12-11](OWNER-QA-2026-12-11-RUNTIME-IDENTITY-MANA-MENU-AND-GAME-SCOPE.md)
- **Related deferred issue:** [Product Issue #237](https://github.com/mobinabinshun-beep/mobinabinshun-beep/issues/237)

## 1. Owner intent — confirmed direction

The owner clarified the intended emergency sequence:

1. The existing world background was reported as visually meaningless/unsatisfactory, heavy in operation and prone to display failures.
2. The world background should be made completely neutral/blank for the emergency review stage.
3. The separate gameplay showcase loop should run only temporarily as a visual reference, not as the final world background or a permanent game.
4. Human visual testing should then be used to move/re-engineer the layers, and to modify or remove layers where evidence supports it.
5. The final background should be meaningful, professional, responsive and reliably rendered.

This is an owner-reported symptom and an owner-approved direction for the emergency stage. It is not yet a measured root-cause analysis or an approved final art/layer specification.

## 2. Evidence reconciliation

### 2.1 Existing background and visual records

- The 2026-12-11 owner QA record already reserved full background/visual-effects surgery as a separate future workstream and prohibited rewriting the canonical artwork as part of unrelated corrections.
- The 2026-11-14 background inventory treats the current SVG as a candidate for visual review, not as a fully accepted final layer composition.
- The current `assets/nu-world-background.svg` source is 5,012 characters. That fact alone does not substantiate file-size as the cause of the owner's reported rendering failures.
- Before this change, `nu-background-engine.js` eagerly loaded the SVG. The pixel-world renderer was initialized enabled and then disabled by the graphics runtime; the new emergency mode now prevents it from starting at all. The dynamic-layer module was already stopped by the graphics runtime.
- The full cause of the reported display failures remains **UNKNOWN** until browser/device performance traces and visual reproduction are collected.

### 2.2 Gameplay loop

- `gameplay-loop.html` is a separate 30-second, seven-game, non-interactive canvas showcase.
- Source inspection found no local/session storage writes, network fetch, Wallet mutation or gameplay-state persistence in that page.
- It is not the canonical background artwork and it is not a playable game.
- The Home page linked to this file, but the public allowlist excluded it. The 2026-12-19 served baseline confirmed the route returned HTTP 404. This was a real Home-link/publication mismatch.
- The owner has now clarified that the loop is intended as a temporary QA visual reference. It is therefore an explicit temporary public QA file, not a wildcard or a permanent product page.

### 2.3 Runtime baseline limitations

The 2026-12-19 baseline record classifies all 13 baskets individually. It is **CAPTURED WITH GAPS**, not exact source/live parity:
- 67/68 source paths were served; `gameplay-loop.html` was the missing public path.
- Six served-file hashes differed from the then-pinned source.
- Zero unresolved local references and zero browser page errors were recorded.
- The exact served archive was fetched back and restore-diff verified.

Do not claim the old public demo matched the candidate. The archived served snapshot remains the rollback evidence for the actual pre-change public state.

### Newer 2026-12-20 pre-deployment capture

A newer capture, run `50579080669`, supersedes the older mismatch counts above for the actual pre-deployment public site:
- Source inventory: 68 paths; served public paths: 67/68.
- Missing public path: `gameplay-loop.html` (404).
- Hash mismatches: 10 — `build-info.json`, `exchange.html`, `index.html`, `nu-background-engine.js`, `nu-exchange.js`, `nu-games.js`, `nu-graphics-runtime.js`, `nu-pixel-world.js`, `nu-wallet.js`, `nu-world.css`.
- Unresolved local references: 0.
- Archive SHA-256: `8af08c3fd7576931431cb0274b52d7ea91ab8d9b235a8f0319560dd394d08f55`; Archive commit `228d048baa5b533225840a8f226932eb9251752e`.
- This confirms that the public site was still serving an older runtime and did not yet contain the emergency-blank candidate. It is the pre-deployment baseline, not a post-deployment result.


## 3. Decision for the emergency QA stage

### 3.1 Neutral world background

- Home world mode: `data-nu-background-mode="emergency-blank"`.
- Neutral background: flat `#071018`, with no radial/gradient artwork.
- Do not create/load `#nu-background-image` or fetch `assets/nu-world-background.svg` in this mode.
- Hide the ambient `.sky`, `#pixel-world`, `#world-canvas`, `.horizon` and dynamic-layer host.
- Prevent `NUPixelWorld` from starting and prevent later page-state synchronization from re-enabling it.
- Do not alter foreground UI, core game canvases/stages, HUD, Wallet, Gateway, input, scores, saves or game rules.
- Keep the canonical SVG and historical layer assets; this emergency mode is reversible and does not delete/rewrite the artwork.

### 3.2 Temporary loop QA preview

- Keep `gameplay-loop.html` as a separate, temporary, non-interactive visual QA route.
- Use the neutral flat backdrop on the loop page.
- Include the exact file in the public runtime allowlist while this QA phase is active.
- Keep the Publication Guard unchanged. No wildcard, broad directory copy, skipped validation or protected-path exception is allowed.
- Validate the complete source against the 68-entry runtime allowlist, then validate the staged public output against the separately pinned public allowlist.
- Mark the file `TEMPORARY_QA_ONLY`; remove it from the public allowlist after owner visual QA and the background re-engineering handoff. Do not silently leave it as a permanent product page.

## 4. Implementation boundaries

The candidate changes are restricted to:
- Home world mode marker and neutral background CSS.
- Background engine short-circuit for emergency blank mode.
- Graphics runtime protection against ambient renderer reactivation/fallback gradient.
- Pixel-world early disable and internal state readout for test assertions.
- Temporary loop page label and neutral backdrop.
- Focused foundation/browser tests and build metadata.
- Product allowlist, manifest, deployment workflow and publication-security contract required to expose the explicitly authorized temporary loop without weakening the guard.
- This owner clarification and the existing QA documentation index.

No canonical SVG artwork, HUD geometry, Gateway/controller behavior, Wallet/economy, save schema, game logic or independent SIM PIXEL implementation is in scope.

## 5. Machine acceptance criteria

1. Home world reports `emergency-blank` and background engine state `disabled`.
2. The background SVG is not requested; no background image node is mounted.
3. Ambient canvas/sky/horizon layers are hidden; the pixel-world renderer remains disabled and never starts.
4. Page mutations and Gateway/menu state synchronization do not re-enable ambient rendering.
5. Foreground UI, core game stages, Gateway and existing game/Studio flows remain functional.
6. `gameplay-loop.html` is served from the one canonical Live-Pack runtime and its canvas paints.
7. The loop remains non-interactive and performs no local/session storage, network or Wallet writes.
8. The source and public allowlists remain exact, unique and path-safe; the guard code and source-tool pin remain unchanged.
9. Product deployment verifies the exact candidate SHA and the served `build-info.json` identity before Human QA is requested.

## 6. Human visual QA handoff

Canonical demo: https://mobinabinshun-beep.github.io/mobinabinshun-beep/

Temporary loop: https://mobinabinshun-beep.github.io/mobinabinshun-beep/gameplay-loop.html

On the exact deployed build, the owner/tester should check:

- Home background is a uniform, visually empty dark surface; no gradient, horizon, image or ambient particles remain.
- The hero, library, menu, cards and foreground content remain legible and correctly layered.
- Core games still render their own game-stage canvases and remain playable; blanking the world must not blank gameplay.
- Gateway/menu/profile and Pixel Art Studio still behave as before.
- The temporary loop loads, displays its seven-game visual sequence and completes/repeats its 30-second cycle. It is clearly labelled as a temporary preview, not a playable game.
- Reduced-motion preference produces the page's intended static/non-animated fallback.
- Test desktop and mobile widths, portrait and landscape, scrolling and orientation changes.
- Record browser/version, device/OS, viewport, build SHA, screenshots/video, expected vs actual, PASS/FAIL and reproducible steps.
- Report any remaining visual artefacts, frame drops, layout overflow, blank game canvas or console/page errors. Do not infer a root cause from appearance alone.

## 7. Next phase — final background re-engineering

The emergency blank state is a safe neutral baseline, not the final background design. The next design/engineering pass should:

1. Recover and consolidate the original owner instructions and exact historical asset/layer mapping.
2. Inventory existing SVG/PNG/canvas/particle/smoke/vapor/notification assets and identify reusable sources before creating anything new.
3. Measure network transfer, asset decode, CPU/GPU frame time, dropped frames and memory on representative desktop/mobile and low-end profiles.
4. Define a semantic layer map and z-order before implementation; separate static environment art from interactive feedback and gameplay canvases.
5. Reintroduce one approved layer at a time, with reduced-motion and low-end behavior, and focused visual/performance regression checks.
6. Conduct human visual review after each meaningful layer group. Do not restore the old background wholesale or declare it accepted merely because the asset loads.
7. Remove the temporary gameplay-loop public route after the owner accepts the background redesign handoff.

## 8. Status vocabulary

- Owner intent: **CONFIRMED**.
- Reported heavy/failed rendering symptom: **OWNER-REPORTED**.
- Root cause of rendering failure: **UNKNOWN / NEEDS MEASUREMENT**.
- Emergency blank mode and temporary loop route: **CANDIDATE IMPLEMENTED**.
- Machine QA: **PASS** on exact candidate SHA `0c3c18519b8807db52e06fb0c22f7246742ed081` (Foundation tests + browser integration smoke run `50578649579`; push validation run `50578649656`).
- Deployment/live identity: **IN PROGRESS** in Product workflow run `50579080778`; no deployment claim until its live read-back completes.
- Human visual QA and owner acceptance: **PENDING** until the owner reports the exact build outcome.
- Final background redesign: **DEFERRED TO A SEPARATE VISUAL ENGINEERING PASS**.


## 9. Machine evidence and recovery checkpoint — 2026-12-20

- Exact candidate SHA: `0c3c18519b8807db52e06fb0c22f7246742ed081`.
- Foundation tests and browser integration smoke: [run 50578649579 — SUCCESS](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/50578649579).
- Push validation: [run 50578649656 — SUCCESS](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/50578649656).
- Pre-change exact file snapshot: Archive commit `7956d51da132f3550cd5aa8e7229c94763c04299`; source/archive comparisons passed for all 17 captured files.
- Post-machine-QA candidate backup: Archive commit `af660de9aaa98c400aade7d404b63f91df61a544`; exact content comparison passed for all nine changed runtime files.
- Product Publication Security Contract: [run 50579128234 — SUCCESS](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/50579128234).
- Product deployment: [run 50579080778](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/50579080778) — in progress at the time of this record update.
- Human visual QA: NOT STARTED; no owner acceptance is implied by machine tests.


## 10. اصلاحیهٔ مالک و ممیزی عملیاتی تکمیلی — 2026-12-20

این اصلاحیه بر برداشت قبلی دربارهٔ «کوچک بودن SVG» تقدم دارد. مسئلهٔ مالک **هزینهٔ رندر پس‌زمینه** است؛ نه رنگ، اعداد بازی، HUD یا زیبایی‌شناسی عناصر foreground. اندازهٔ 5,012 کاراکتری SVG فقط اندازهٔ متن است و هیچ نتیجه‌ای دربارهٔ هزینهٔ rasterization، blur، compositing یا frame-time نمی‌دهد.

### شواهد منبع که قبلاً به‌درستی وزن‌دهی نشده بودند
- assets/nu-world-background.svg: یک feGaussianBlur با stdDeviation=18 روی دو ellipse بزرگ، 12 gradient و یک pattern.
- nu-background-engine.js: بارگذاری تصویر با loading=eager و fetchPriority=high.
- nu-world.css: تصویر تمام‌صفحه با transform scale 1.035 و will-change، به‌علاوهٔ pseudo-element با دو gradient overlay.
- index.html: هنوز nu-pixel-world.js و nu-dynamic-layers.js را بارگذاری می‌کند. Blank mode اجرای آن‌ها را مهار می‌کند، اما دانلود/parse فایل‌ها باقی است. این با README آرشیو legacy که می‌گوید دیگر از index بارگذاری نمی‌شوند تناقض دارد.

این‌ها عوامل محتمل هزینه‌اند؛ تا trace واقعی قبل/بعد، هیچ عدد CPU/GPU یا علت قطعی ادعا نمی‌شود.

### Candidate inventory و همگرایی
- Live-Pack Main: 0c3c18519b8807db52e06fb0c22f7246742ed081.
- تمام 33 branch ref در Live-Pack اکنون روی همان SHA هستند؛ tip یکتا = 1.
- Emergency Main: 1d3c12b576efde0b4c719086a9a9e47d33e4a5cd و runtime-empty.
- تنها Emergency workbench: emergency/l2-candidate-2026-12-17 @ ca1d660f8e72aaa49d39a95c79b787b836624daa.
- Candidate Emergency از source قدیمی‌تر 777b71e0a50a18082e8c01ee84f61e1d01f08a14 تازه‌سازی شده است. اختلاف درخت: 24 فایل مشترک متفاوت، 20 فایل فقط در Emergency، 27 فایل فقط در Live-Pack. Merge کامل Snapshot ممنوع؛ ابتدا deltaها file-by-file بررسی و فقط تغییرهای مفید و هنوز لازم منتقل شوند.

### توقف انتشار
- run 50579080778 به timeout بیست‌دقیقه‌ای رسید.
- آخرین خروجی browser smoke: screenshot صفحهٔ Home دسکتاپ ثبت شد؛ سپس مرحلهٔ same-origin Gate Pack browser smoke متوقف ماند.
- predeploy evidence upload، Pages artifact upload و deploy اجرا نشدند. هیچ ادعای انتشار یا Human QA مجاز نیست.
- علت محتملِ توقف در تست فعلی، دست‌کاری class صفحهٔ Home درجا در حالی است که observerهای runtime به وضعیت صفحه متصل‌اند؛ تست اصلاح شده تا Home-only را با navigation واقعی بررسی کند و log مرحله‌ای بدهد. این فرض فقط پس از اجرای مجدد تأیید یا رد می‌شود.

### وضعیت کار
- همگرایی refها انجام شد.
- پروفایل واقعی پس‌زمینه، بهینه‌سازی SVG/CSS، تازه‌سازی کامل Emergency از Main فعلی، آرشیو کامل درخت Candidateها، انتشار read-back و Human QA هنوز باز هستند.
- رنگ، اعداد، HUD، Wallet و قواعد بازی خارج از دامنه و دست‌نخورده می‌مانند.


## 11. آرشیو کامل Candidateها و وضعیت انتشار — 2026-12-20

### Full-tree archive
- Archive commit: 2cce26efde39a6a4a0932148f556b11e5e222d0f.
- Archive tree: e105416db926bcaddaf1186f7de471ce9fcd2b10.
- Index: 03-PROJECT-ARCHIVES/NIROO-UNIVERSE/2026/NU-RUNTIME-CANDIDATE-CONSOLIDATION-2026-12-20/SNAPSHOT-INDEX.md.
- Six exact source trees archived: Live-Pack 418aa15 (93 files), 984fcd3 (94), 777b71e (95), 0c3c185 (96); Emergency ca1d660 (89), and runtime-empty Emergency main 1d3c12b (3).
- Read-back compared every archived path and blob SHA to each source tree: 470/470 matches; zero missing files and zero blob mismatches.
- The automated Archive workflow run 50586503716 failed before runner start (no steps/logs). The complete snapshot was instead constructed directly from Git objects and independently read-back verified; the archive success does not depend on that workflow.

### Runtime branch convergence
- Live-Pack: 33/33 branch refs now point to 0c3c185…; one unique tip. Historical 418 and 984 tips were ancestors of Main, so fast-forwarding preserved their history.
- Emergency: 11 refs now point to runtime-empty main 1d3c12…; one workbench candidate remains at ca1d660…; two intended tips total.
- Emergency candidate is not a newer superset: its refresh source is 777b71e… and its tree differs from current Live-Pack Main (24 shared files changed, 20 Emergency-only, 27 Live-only). Do not merge the whole snapshot.

### Maya training audit
- Canonical Brain report: https://github.com/mobinabinshun-beep/NU-Brain-Repository-NUGS/blob/main/docs/MAYA-NUGS-TRAINING-READINESS-AUDIT-2026-12-20-fa.md.
- Model profile is DESIGN_ONLY; no checkpoint/tokenizer; 25 curriculum domains all pending source/license review; 9 planned sources pending; 16 synthetic examples remain CANDIDATE.
- Factory and Brain foundations are present but do not constitute model training or a trained runtime. Training is blocked until provenance/license/privacy/quality review, ingestion, corpus/splits, tokenizer and benchmark are complete.

### Deployment attempts
- Run 50579080778: 20-minute timeout in same-origin Gate Pack browser smoke after desktop Home screenshot; no upload or deploy.
- Run 50586418956: unit test failed because test expected 83 Emergency files while actual manifest/tree count is 89; browser smoke did not execute; no upload or deploy.
- The test assertion is updated to 89; the Home-only check now uses real navigation rather than in-place class mutation. The next run must prove both changes before any deployment claim.
- Job timeout is 35 minutes; the predeploy and public browser smoke steps each have an 8-minute timeout. Guards and publication checks remain enabled.
