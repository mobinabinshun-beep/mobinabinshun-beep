# چک‌لیست پذیرش ماشینی N.U Launcher

وضعیت اولیهٔ همهٔ موارد جدید: **NOT IMPLEMENTED / NOT VERIFIED** تا وقتی تست خودکار دارای log و نتیجهٔ قابل بازتولید اضافه شود.

| حوزه | تست ماشینی لازم | معیار PASS |
|---|---|---|
| پک اول | parse manifest | دقیقاً سه شناسهٔ ثابت و یکتا؛ default-enabled |
| حذف بازی | شبیه‌سازی uninstall/reinstall | payload حذف؛ save/profile باقی؛ نصب مجدد ممکن |
| مترجم | registry و انتخاب adapter | انتخاب بر اساس generation/game/API؛ رد adapter ناشناخته |
| IR | serialize/deserialize | خروجی deterministic و نسخه‌دار |
| میان‌بر | cache replay در برابر reference | خروجی یکسان؛ mismatch باعث invalidation و fallback |
| Pulse CPU | نبود/خطای probe | گزارش unsupported و سیاست محافظه‌کارانه |
| Pulse RAM | سقف process/job | accepted/effective جداگانه ثبت شود |
| Pulse GPU | نبود API کنترل | hard-cap=false؛ عدم گزارش موفقیت ساختگی |
| Quiesce | صف رویداد و timeout | no lost event، resume/abort امن |
| Budget | مصرف بالاتر از سقف | yield/stop؛ هیچ child budget سقف Core را افزایش ندهد |
| Package integrity | hash/signature | hash یا امضای نادرست رد شود |
| Path safety | مسیرهای traversal و symlink | نصب خارج از staging رد شود |
| Atomic install | قطع فرایند وسط نصب | بستهٔ نیمه‌نصب‌شده فعال نشود |
| Rollback | ارتقای خراب | نسخهٔ قبلی قابل بازیابی باشد |
| Regression | NUVM/1 فعلی | تست‌های قبلی همچنان PASS |

## قالب گزارش تست
- Commit و branch دقیق
- OS و معماری runner
- ابزار و نسخهٔ compiler
- نام تست، ورودی، خروجی و exit code
- log و artifact
- نتیجهٔ جداگانه برای hard cap و soft budget
- هیچ نتیجهٔ ماشینی جای تست انسانی روی XP SP3 و سخت‌افزار واقعی را نمی‌گیرد.

## دروازهٔ انسانی (تیم مالک)
- نصب/حذف/نصب مجدد هر بازی و حفظ save
- کنترل صحت ورودی/خروجی هر بازی
- روانی UI و واکنش‌پذیری زیر بار
- رفتار زمان کمبود RAM و GPU
- Resume پس از کالیبراسیون
- Windows XP SP3 واقعی/VM و سیستم‌های جدید
- گزارش موارد crash، افت فریم، خطای تصویر، از دست‌رفتن داده و مصرف منابع

## انتقال Save از نسخهٔ وب به Native

- export از localStorage کلید nu-world-save-v1 بدون تغییر دادهٔ مبدأ؛
- حفظ transaction IDs، reward IDs، settled Wave IDs و casino round IDs؛
- import در پروفایل خالی و رد replace ناخواستهٔ دادهٔ موجود؛
- تست duplicate import برای جلوگیری از دوباره‌اعمال شدن reward/wallet transaction؛
- رد schema ناشناخته، digest نادرست، مسیر ناامن و bundle ناقص؛
- تأیید انسانی مقدار XP/Mana/HP/Wallet قبل و بعد از انتقال.


## 2026-12-01 — Launcher identity and setup entrypoint checks

- [ ] Verify the embedded PE icon resource contains the canonical N.U icon and is visible in Explorer, taskbar and the launcher window on supported Windows versions.
- [ ] Verify Setup wizard and Add/Remove Programs display the same N.U icon and product identity.
- [ ] Install as a standard user without elevation; verify the Start Menu entry is created and launches the installed executable.
- [ ] Verify the desktop shortcut task is selected by default on first install and can be deselected; when created, verify its target, working directory and icon.
- [ ] Verify post-install launch starts the installed copy, not a build-tree path.
- [ ] Verify uninstall removes application files and shortcuts without deleting user Save/Wallet/Profile/User Assets/Settings or the separately downloaded installer archive.
- [ ] Verify repair/reinstall does not create duplicate shortcuts or remove unrelated add-ons.
- [ ] Run the same install/launch/uninstall sequence on a real Windows XP SP3 x86 machine or verified VM before claiming XP support; PE subsystem metadata is insufficient.

Current state: PR #269 remains Draft. Portable C90, Win32 x86 cross-build, Windows CMake/CTest (including Wallet-store and Generation 1 adapter tests) and Inno Setup CI have passed. Human install/launch/uninstall QA and real XP SP3 runtime testing remain pending. Human install/launch/uninstall QA and real XP SP3 runtime testing remain pending.


## Bubble Hunt native host prototype — machine/human checks

- [ ] Verify CTest includes `nu_bubble_hunt_tests` and `nu_bubble_wallet_tests`: source-aligned 10-target placement/spacing, horizontal drift/vertical bounce, 10-hit / +1 XP / conditional +1 HP, XP level threshold, duplicate-target rejection, NUWB/2 serialization, transaction ledger, 500 settled-wave idempotency and partial-wave settlement.
- [ ] Verify Win32 cross-build includes `nu_bubble_hunt.c`, `nu_bubble_wallet.c`, `nu_bubble_hunt_adapter.c`, `nu_gen1_registry.c`, `nu_bubble_gdi.c`, `nu_wallet_store_win32.c` and `nu_data_bundle.c` with the XP-era API target; this is build evidence only, not XP runtime certification.
- [ ] Run `nu_wallet_store_tests` on Windows: initial save/load, NUWB/1-to-NUWB/2 migration, persisted active-wave recovery, transaction-ledger reload, failed atomic replace preserving prior valid data, corruption rejection and repair.
- [ ] On a supported Windows test host, launch the installed candidate, choose **Play Bubble Hunt**, click all ten targets and verify wave completion and visible XP/level/HP balances.
- [ ] Verify a miss does not grant XP and a target cannot be collected twice.
- [ ] Restart the launcher and verify Wallet XP/level/HP and the last 24 aggregated transactions persist from `%APPDATA%\\N.U\\Save\\profile.nudb`.
- [ ] Simulate an interrupted partial wave and verify saved XP remains but no completion HP is awarded; simulate a persisted ten-hit wave and verify the HP completion reward is applied once.
- [ ] Confirm browser `nu-world-save-v1` has not been silently imported; migration remains a separate explicit user action.
- [ ] Confirm the existing Open module/Exit controls still work and the browser Gateway/controller contract is unchanged.
- [ ] Record display scaling, input behavior, timer behavior and any rendering defects; human QA remains required.

Current prototype state: host-linked and mouse-playable through a static `NU_G1GameAdapter` registry. The Wallet is stored in NUDb/1 with an inner NUWB/2 schema: 24 recent aggregated transactions, 500 settled-wave IDs, monotonic wave IDs, UTC timestamps and automatic NUWB/1 migration. Full Save/Profile/User Assets/Settings, transaction-history UI, browser migration, NUPK/1 dynamic loading, keyboard navigation, bob animation and human Windows QA remain pending. Manifest metadata matching is not signature verification; unsigned package activation remains blocked.
