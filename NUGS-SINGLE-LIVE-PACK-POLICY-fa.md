### ثبت تلاش هفتم انتشار و تشخیص ساختار Registry — 2026-12-19

- اجرای `50456900620` به Browser Smoke رسید؛ fetchهای Registry، Manifest، Passport و Build Info با HTTP 200 انجام شدند، اما Verify هنگام خواندن `packCommit` از pack object خطای TypeError داد.
- اصلاح تشخیصی در `dbeefed4ab85e077bd6bc95bac23d1c2fd617367`: قبل از dereference، وجود Main/Emergency pack و Passport کنترل می‌شود و در خطا کلیدهای object در پیام ثبت می‌شوند.
- این اجرا پیش از Upload متوقف شد؛ هیچ deployment عمومی انجام نشد.

### ثبت تلاش ششم انتشار و افزودن تشخیص خطای Verify — 2026-12-19

- اجرای `50456721834` در Browser Smoke، پس از بارگذاری موفق Main، Registry، Manifest، Passport و Build Info، هنوز Gate Pack را visible نکرد؛ پیش از Upload متوقف شد.
- مقایسهٔ Main به `registry.main.packCommit` اصلاح شده است؛ برای کشف شرط باقیمانده، commit `ab959148dd51677d85dfff74768fb8c7a807e9d3` خطای Verify را در Console و `data-error` کنترل ثبت می‌کند و Smoke آن را در صورت عدم نمایش چاپ می‌کند.
- هیچ artifact یا deployment عمومی از این اجرا منتشر نشد.

### ثبت تلاش پنجم انتشار و اصلاح هویت Main در Gate Pack — 2026-12-19

- اجرای `50456453294` از build و تولید artifact عبور کرد، اما Browser Smoke در Home نتوانست کنترل Gate Pack را ببیند؛ هیچ artifact آپلود و هیچ deployment عمومی انجام نشد.
- علت دقیق: کد Gate Pack، هویت Main را به `registry.packCommit` (فیلد وجودندارد) مقایسه می‌کرد، در حالی‌که هویت معتبر در `registry.main.packCommit` است.
- اصلاح: commit `0682e4267901373799f647e87f1dfcb156656a8b` و regression assertion متناظر. Smoke اکنون خطاهای Console/Page را نیز در log ثبت می‌کند.
- اجرای بعدی از ابتدا تمام گیت‌ها و تست مرورگر را تکرار می‌کند.

### ثبت تلاش چهارم انتشار و جداسازی صف Browser Smoke — 2026-12-19

- اجرای `50455771459` پس از عبور از pinها، شواهد و نصب Chromium در مرحلهٔ Build/Browser Smoke باقی ماند؛ به Upload یا Deploy نرسید.
- یک خطای هویت Main در مقایسهٔ registry اصلاح شد: Main باید با `registry.main.packCommit` مقایسه شود، نه ریشهٔ registry.
- برای تشخیص و جلوگیری از انتظار نامحدود، smoke اکنون timeoutهای محدود، log مرحله‌ای و screenshotهای viewport دارد؛ job نیز سقف 20 دقیقه دارد.
- صف Pages برای تلاش اصلاح‌شده از گروه قبلی جدا شد تا اجرای متوقف‌شده مانع retry نشود. اجرای قدیمی پیش از Upload باقی می‌ماند و هیچ artifact عمومی از آن منتشر نشده است.

### ثبت تلاش سوم انتشار و هم‌ترازسازی تست‌های قرارداد — 2026-12-19

- اجرای `50455646291` از pinها، Main، شواهد Emergency و نصب Chromium عبور کرد؛ در آزمون‌های قرارداد پیش از Build متوقف شد.
- علت: دو تست قدیمی هنوز سیاست قبلی «Gate Pack خاموش» را مطالبه می‌کردند.
- اصلاح: commit `d6d9db019946b0044a0bbc8e3659799b827cd267` تست‌ها را با سیاست جدید هم‌تراز کرد؛ هیچ artifact یا deployment عمومی انجام نشد.
- تلاش بعدی تمام تست‌های Python را دوباره اجرا می‌کند.

### ثبت تلاش دوم انتشار و تثبیت Runner — 2026-12-19

- اجرای `50455561934` پس از عبور از pin هویت Main، هر سه شواهد Emergency و بررسی شاخهٔ runtime-empty، در مرحلهٔ نصب مرورگر متوقف شد.
- علت: تصویر `ubuntu-latest` به Ubuntu 26.04 resolve شد و Playwright 1.56 نصب Chromium روی آن را پشتیبانی نمی‌کند.
- اصلاح: Runner انتشار به `ubuntu-24.04` پین می‌شود. هیچ artifact آپلود و هیچ deployment عمومی انجام نشد.
- تلاش بعدی پس از ثبت این اصلاح اجرا می‌شود.

### ثبت تلاش انتشار و اصلاح گردش‌کار — 2026-12-19

- اجرای `50455462840` پیش از ساخت artifact و پیش از Upload متوقف شد؛ هیچ تغییری در سایت عمومی ایجاد نکرد.
- علت: شناسه‌های QA در همان shell به فرایند Node مرحلهٔ ثبت هویت منتقل نشده بودند.
- اصلاح: commit `d000dfd4c9dbd1c14e297761078412626826afa5` شناسه‌ها را به فرایند stamp صادر می‌کند.
- تلاش بعدی با manifest/policy pin‌شده اجرا می‌شود؛ Gate Pack تا پایان همهٔ گیت‌ها و Browser Smoke در وضعیت انتشار‌نشده باقی می‌ماند.

## اصلاحیهٔ مالک — فعال‌سازی Gate Pack و چرخهٔ موقت Emergency (2026-12-19)

نکتهٔ بسته‌بندی: allowlist عمومی 67 فایل، دقیقاً با SHA پین‌شدهٔ Main عمومی هم‌تراز است؛ allowlist جداگانهٔ 68 فایل برای شاخهٔ جاری Live-Pack/main و بررسی منبع توسعه باقی می‌ماند. فایل gameplay-loop.html که در شاخهٔ جاری وجود دارد ولی در Main عمومی پین‌شده نیست، به‌صورت ناخواسته وارد بستهٔ عمومی نمی‌شود.

این تصمیم، محدودیت‌های 2026-12-14 دربارهٔ «Emergency کاملاً پارک و Gate Pack خاموش» را فقط در محدودهٔ تست موقت جایگزین می‌کند؛ سایر مرزهای انتشار و مالکیت پابرجا هستند.

- یک **Product GitHub Pages deployment** و یک URL ثابت باقی می‌ماند: https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html
- Main پیش‌فرض است و روی SHA دقیق `f5b263011075160d8cea87978641d31a83971ff2` باقی می‌ماند.
- Emergency Candidate موقت QA است: `NUGS-EMERGENCY-L2-20261219-777B71E0`، SHA `ca1d660f8e72aaa49d39a95c79b787b836624daa`، شاخهٔ `emergency/l2-candidate-2026-12-17`.
- Gate Pack فقط در Home نمایش داده می‌شود. تعویض فقط با نگه‌داشتن کنترل و تأیید صریح انجام می‌شود. در هر لحظه فقط یک Runtime فعال است؛ iframe و Runtime موازی ممنوع‌اند.
- ورود مستقیم به مسیر Emergency بدون نشست معتبر Gate Pack مسدود است. Emergency Pages مستقل، deployment دوم و URL مستقل Emergency مجاز نیستند.
- داده‌ها، localStorage، CacheStorage و Service Workerهای Emergency از Main جدا هستند. خروج تأییدشده فقط state اضطراری را پاک می‌کند و دادهٔ Main را حفظ می‌کند. نشست Emergency پس از 24 ساعت بی‌فعالیتی منقضی می‌شود.
- Machine QA، Static Integrity و No-Deploy برای SHA دقیق Candidate همگی PASS هستند؛ Human QA و Owner Product Approval همچنان PENDING هستند.
- تستر فقط از URL canonical وارد می‌شود. گزارش انسانی: [NUGS Emergency L2 Human QA](https://github.com/mobinabinshun-beep/Manual-Testing-and-Reporting-Log/blob/main/reports/human/NUGS-EMERGENCY-L2-20261219-777B71E0-HUMAN-QA-fa.md).
- پس از تست، هیچ Merge، Promotion، پاک‌سازی Candidate، خالی‌کردن مخزن یا خاموش‌کردن Gate Pack خودکار انجام نمی‌شود؛ هر مرحله فقط با دستور بعدی مالک اجرا می‌شود.
- Emergency repository Pages setting هنوز `ENABLED_UNVERIFIED` است و عمداً برای انتشار استفاده نمی‌شود؛ workflow انتشار فقط در Product repository و روی همان canonical Pages deployment اجرا می‌شود.


# سیاست واحد پک و دمو عمومی N.U

**تصمیم مالک محصول — 2026-12-14**

- تنها Runtime فعال و تنها مرجع کد: `mobinabinshun-beep/Live-Pack@main`.
- تنها URL دمو عمومی: `https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html`.
- تنها جایگاه دوم مجاز: Emergency موقت و غیرفعال؛ تا آماده‌شدن مسیر واقعی Human QA هیچ توسعه، Pages، لینک عمومی، iframe یا Pack Switcher برای آن مجاز نیست.
- هیچ dual-pack deployment یا نمایش دو نسخه در Home مجاز نیست.
- قابلیت‌های موازی فقط پس از audit و تست مقصد، انتخابی به Main منتقل می‌شوند. snapshotهای قدیمی، namespaceهای اضطراری و کدهای متعارض نباید کورکورانه روی Main نوشته شوند.
- شاخه‌ها و PRهای موازی باید با ثبت commit، تفاوت‌ها، شواهد QA و تصمیم پارک/آرشیو شوند؛ شاخهٔ توسعهٔ جدید نسازید.
- انتشار عمومی باید با workflow تک‌پکی `deploy-live-pack-pages.yml` و pin کردن SHA دقیق Live-Pack انجام شود.
- Machine QA، Human QA و Owner Product Approval مستقل‌اند. Human QA فقط وقتی درخواست می‌شود که شناسهٔ Runtime عمومی دقیقاً با artifact Main منتشرشده هم‌تراز باشد.
- Build ID و Pack SHA فقط از artifact واقعی ساخته‌شده/منتشرشده استخراج می‌شوند؛ مقدار آن‌ها دستی و نمایشی تغییر نمی‌کند.

## وضعیت جاری — 2026-12-14

- تنها Runtime اجرایی: `mobinabinshun-beep/Live-Pack@main` با commit دقیق `02916de4e45f9b43cf1d16e65073888ba2e4ff59`.
- نسخهٔ پک: `0.5.8-gen1-random-mini-games`؛ تعداد فایل‌های runtime مجاز برای انتشار: 67.
- Machine QA همان commit: PASS در run `49186206422`؛ push validation نیز PASS در run `49186206416`.
- Human QA و Owner Product Approval همچنان PENDING هستند؛ این انتشار فقط QA demo است، نه Production.
- Runtime عمومیِ قبلی هنوز روی commit `4d1b7efa987039129e1361893f1618b605af7a36` ثبت شده بود؛ انتشار دقیق commit جدید باید با همین تغییر سند انجام شود و سپس `build-info.json` سرو‌شده دوباره خوانده شود.
- Emergency main اکنون commit آرشیوی `9e42ba8c946a632c91dfcb73968348b73d8cc9bb` است: درخت Git کاملاً خالی (صفر فایل)، ده ref همگی روی یک SHA، صفر PR باز. تنظیم Pages هنوز `ENABLED_UNVERIFIED` است؛ ابزار فعلی امکان خاموش‌کردن تنظیم Repository/Pages را نداد، پس حذف قطعی URL قدیمی ادعا نمی‌شود.
- از تجربه‌های منحصربه‌فرد Emergency، چهار mini-game مستقل (F1، Tank، Blocks، Pong) به Live-Pack منتقل شدند؛ امتیازها فقط در localStorage با کلید مستقل ذخیره می‌شوند و به Wallet مشترک دست نمی‌زنند. سایر فایل‌های Emergency که صرفاً wrapper/QA/اسکریپت اضطراری بودند به آرشیو سپرده شدند و به Runtime اضافه نشدند.

## اجرای انتشار تک‌پکی

- workflow انتشار دوپکی بازنشسته و بدون مجوز Pages است.
- workflow `.github/workflows/deploy-live-pack-pages.yml` تنها مسیر انتشار عمومی است.
- به‌روزرسانی این سند، اجرای یک‌بارهٔ workflow تک‌پکی را فعال می‌کند تا Main فعلی به ریشهٔ URL عمومی منتقل شود.
- workflow ابتدا SHA دقیق `Live-Pack@main` را pin می‌کند، Publication Guard و dependency checks را اجرا می‌کند، سپس در artifact عمومی `buildId`، `packSha` و `packCommit` را از همان SHA واقعی تولید می‌کند.
- مسیر عمومی فقط فایل‌های مجاز Live-Pack را در ریشه منتشر می‌کند؛ هیچ `/main/`، `/emergency/`، Gate یا Pack Switcher ساخته نمی‌شود.
- پس از deploy، workflow خود صفحه و `build-info.json` سرو‌شده را می‌خواند و برابری Build ID و Pack SHA را با commit واقعی بررسی می‌کند.

- 2026-12-14 follow-up: single-pack workflow contract tests were migrated away from the retired dual-pack builder; the old dual browser gate is disabled. The public deployment will run again after this policy update and must report the exact Main SHA in its published identity.

## Release candidate to publish — 2026-12-14

- Canonical Live-Pack Main: `9ae24819a0b7352f38c0527bf17eee272039adf0`.
- Runtime version: `0.5.8-gen1-random-mini-games`; runtime allowlist: 67 files.
- Machine QA on the exact Main tree: PASS, run `49186613061`; push validation: PASS, run `49186613025`.
- Selectively migrated from Emergency: `random-games.html` with four independent mini-games (F1, Tank, Blocks, Pong), local-only scores and no shared Wallet writes. Home links to it; the inline game script is covered by the foundation/browser tests.
- All 31 Live-Pack branch refs now point to the same Main SHA; no divergent branch tree remains. Open PR count is zero.
- Emergency repository working tree is empty at `39cc114fb774ebf7c1c550bfbdd791cb41876047`; all 10 refs point to that same empty-tree commit; open PR count is zero. Its GitHub Pages setting remains ENABLED_UNVERIFIED because the available GitHub operations cannot disable repository Pages settings.
- This policy update triggers the single canonical Pages deployment. The published artifact must stamp `buildId`, `packSha` and `packCommit` from the exact Live-Pack Main SHA and verify them from the served `build-info.json`.

- Identity presentation refinement: the deploy workflow now queries the Live-Pack Actions API for successful `Live-Pack push validation` and `N.U foundation tests` runs whose `head_sha` exactly equals the deployed Main commit. It stamps those run IDs and `runtimeMachineQa.status=PASS` into the public `build-info.json`, then verifies the same commit and run IDs from the served artifact.

- The same-commit QA selector uses the current workflow title prefix `Live-Pack push validation` plus exact `head_sha`; it also requires `N.U foundation tests` success for that same SHA. This correction is included in the next canonical deployment.


- 2026-12-14 follow-up: Emergency-origin mini-games are now part of Main Live-Pack (`random-games.html`), with local-only score storage and no shared Wallet writes. The public allowlist and manifest contain 67 files. Exact deployment is being re-run against Main commit `9ae24819a0b7352f38c0527bf17eee272039adf0`; Human QA remains PENDING.

- QA selector predicate correction: the workflow-title prefix check is grouped before filtering the same-commit SHA and successful conclusion. The next deploy run is the final identity-stamping attempt.

- The identity stamper now exports the two selected same-commit QA run IDs into its Node process before writing the public artifact. The next deploy run verifies these IDs in the served build-info.

- 2026-12-14 release hardening: deployment QA evidence is now read from the exact Live-Pack workflow run lists (push validation and foundation tests separately), filtered by the pinned Main SHA; it does not depend on a truncated global Actions run list.


- انتشار تک‌پکی در run `49187703202` با نتیجهٔ SUCCESS انجام شد؛ همان workflow، URL عمومی و `build-info.json` سرو‌شده را خواند و Build ID/Pack SHA را با commit دقیق Main برابر تأیید کرد. Human QA و Owner Product Approval همچنان PENDING هستند.

- 2026-12-14 final cleanup: Emergency main is now an empty Git tree at `39cc114fb774ebf7c1c550bfbdd791cb41876047`; all 10 refs share that SHA. Live-Pack has 31 refs, all on its single Main SHA, and zero open PRs.

- Baseline snapshot was captured as a GitHub Actions artifact in run `49187316838` (67 source paths, 0 missing paths); the private Archive push could not complete because `NUGS_ARCHIVE_TOKEN` is not configured. This is recorded as a remaining archive credential dependency, not as a successful private-archive write.


## آخرین کاندید انتشار تک‌پکی — 2026-12-14

این بخش وضعیت‌های قبلی این سند را برای انتشار جاری جایگزین می‌کند:

- مرجع یگانهٔ Runtime: `mobinabinshun-beep/Live-Pack@main`.
- SHA دقیق Main پس از نهایی‌سازی کد، شناسنامه و مستندات: `418aa15a602d36c212ab077795f15e4e5cc076a6`.
- نسخهٔ Runtime: `0.5.8-gen1-random-mini-games`؛ allowlist عمومی: 67 فایل.
- Machine QA روی همین SHA: PASS، run `49189195322`.
- Live-Pack push validation روی همین SHA: PASS، run `49189195318`.
- Launcher اکنون Current runtime را از `build-info.json` سرو‌شده می‌خواند و فقط در صورت برابری دقیق Build ID، Pack SHA، Pack Commit و Runtime Commit و وجود Machine QA موفق روی همان SHA، وضعیت RUNNING را نشان می‌دهد.
- هر دو شناسه و پیوند اجرای Machine QA در کارت Runtime نمایش داده می‌شوند. Human QA و Owner Product Approval همچنان PENDING هستند.
- هویت‌های کاندید موازی از فهرست جاری خارج و در `Live-Pack/archive/candidate-identities/2026-12-14.json` آرشیو شده‌اند. هیچ candidate runtime در Launcher قابل‌انتخاب نیست.
- چهار mini-game منتقل‌شده از Emergency در Main باقی می‌مانند؛ امتیازها local-only هستند و Wallet مشترک را تغییر نمی‌دهند.
- Emergency در commit خالی `39cc114fb774ebf7c1c550bfbdd791cb41876047` پارک است؛ هر 10 ref روی همان SHA و PR باز صفر است. Pages metadata آن هنوز ENABLED_UNVERIFIED است و خاموشی قطعی ادعا نمی‌شود.
- dual-pack deployment و Product-to-Live promotion workflow بازنشسته‌اند؛ تنها workflow مجاز انتشار عمومی `.github/workflows/deploy-live-pack-pages.yml` است.
- تغییر این سند انتشار واحد را فعال می‌کند. workflow باید SHA دقیق بالا را pin کند، فقط Main را منتشر کند و همان Build ID، Pack SHA، Machine QA PASS و run IDs را از `build-info.json` عمومی read-back و تأیید کند. نتیجهٔ نهایی انتشار در گزارش عملیات جداگانه ثبت می‌شود.


## اصلاح مسیر عمومی برای تسترها — 2026-12-14

- مسیر یگانه‌ای که باید به تمام تیم و تسترها داده شود: https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html
- آدرس دارای پسوند `/main/` مسیر انتشار نیست و نباید به‌عنوان URL تستر استفاده شود.
- برای جلوگیری از گیر افتادن کاربران روی صفحهٔ خطا، `Live-Pack/404.html` مسیر قدیمی `/mobinabinshun-beep/main/` را به ریشهٔ رسمی Pages هدایت می‌کند؛ سایر مسیرهای نامعتبر نیز پیوند مستقیم و مطلق به همان ریشه دارند.
- اصلاح 404 در Live-Pack commit `4095908b708bdf7b65be6f28cb5f7d0646858d71` ثبت شد.
- Machine QA / foundation tests همان commit: PASS، run `49191913251`.
- Live-Pack push validation همان commit: PASS، run `49191913183`.
- صفحهٔ اصلی Product repository نقش درگاه انتشار را دارد؛ سورس Runtime همچنان فقط `Live-Pack@main` است. هیچ شاخه یا مخزن Runtime موازی ساخته نشده است.
- این به‌روزرسانی سند، انتشار واحد را فعال می‌کند. پس از اتمام، شناسهٔ Build و Pack SHA باید از `build-info.json` عمومی با SHA دقیق commit فوق read-back و تطبیق داده شوند. Human QA و Owner Approval همچنان مستقل و PENDING می‌مانند.

## اصلاح 404 و اعلان مرگ — انتقال به دمو عمومی واحد — 2026-12-14

- Live-Pack Main commit: `a6f73ca91270a9624cda9d62593bdce71c543a7b`.
- تغییرات: صفحهٔ 404 با نمایشگر قرمز هولوگرافیک و ECG؛ اعلان مرگ مشترک هنگام صفرشدن HP در بازی Chaos؛ توقف رندر پس‌زمینه؛ دکمهٔ HOME برای بارگذاری مجدد و کالیبراسیون.
- Live-Pack push validation همان SHA: PASS، run `49194933877`.
- N.U foundation tests همان SHA: PASS، run `49194933886`.
- تنها مقصد انتشار: ریشهٔ Pages `https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html`. آدرس دارای `/main/` همچنان URL تست نیست؛ صفحهٔ 404 باید همان محتوای اعلان سیستمیک و راه بازگشت به HOME را نشان دهد.
- هیچ runtime، شاخه یا لینک تست موازی ایجاد نشده است. منبع انتشار فقط `Live-Pack@main` است.
- انتشار رسمی در run [49195055597](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49195055597) با نتیجهٔ SUCCESS انجام شد. Workflow همان URL ریشه، artifact عمومی و build-info سرو‌شده را read-back کرد و برابری Build ID، Pack SHA، Pack Commit و Runtime Commit با `a6f73ca91270a9624cda9d62593bdce71c543a7b` را تأیید کرد؛ Machine QA همان SHA در runهای [49194933877](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49194933877) و [49194933886](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49194933886) موفق بود. Human QA و Owner Approval همچنان PENDING هستند.

- Deployment verification hardening: workflow now additionally requests the legacy `/main/` route and requires HTTP 404 plus the exact SYSTEM EXCEPTION · 404 / Oh, dying / You died. HP: 0 content, so the former tester link cannot silently display a stale joke page.


## تثبیت قرارداد خروجی یگانه برای تیم، اتوماسیون و Maya — 2026-12-14

این بخش الحاقیهٔ الزام‌آور عملیاتی است و وضعیت‌های تاریخی بالا را بازنویسی نمی‌کند.

### مقصد غیرقابل‌ابهام
- **تنها خروجی قابل اجرا، نمایش و تست: `mobinabinshun-beep/Live-Pack@main`.**
- **تنها URL کاربر/تستر: `https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html`.**
- Product repository فقط مرکز اسناد، manifest، حاکمیت و workflow انتشار است؛ هرگز runtime دوم یا مقصد خروجی مستقل نیست.
- Emergency فقط slot اضطراری موقت، parked و خالی است؛ نه نسخهٔ اصلی، نه محیط پیش‌فرض، نه مقصد خروجی اتوماسیون/Maya و نه لینک تست عادی.
- هیچ branch، PR، artifact، Pages site، preview، iframe، downloadable pack یا demo URL موازی به‌عنوان خروجی محصول ساخته یا معرفی نشود. شاخه‌های تاریخی صرفاً pointer/archive هستند و مجوز اجرا یا انتشار نیستند.

### قرارداد اجباری تمام عامل‌ها و اتوماسیون‌ها
1. هر تغییر مجاز پس از بررسی scope، provenance و تست‌ها باید به‌صورت commit روی همان `Live-Pack@main` اعمال شود؛ شاخهٔ runtime موازی نسازید.
2. خروجی Maya، agentها، اسکریپت‌ها، botها و scheduled automation فقط می‌توانند patch/commit پیشنهادی برای همان Main تولید کنند؛ هیچ خروجی‌ای را در مخزن/لینک دیگری به‌عنوان نسخهٔ قابل تجربه منتشر نکنند.
3. هیچ خروجی‌ای تا زمانی که روی Main ادغام و همان SHA در Machine QA موفق نشده، «اعمال‌شده»، «زنده» یا «قابل تست» اعلام نشود.
4. انتشار عمومی فقط از workflow یگانهٔ `.github/workflows/deploy-live-pack-pages.yml` در Product governance repo، با pin کردن SHA دقیق Live-Pack Main انجام شود.
5. workflow باید SHA دقیق Main را بخواند، allowlist و dependency closure را بررسی کند، JS syntax و لینک فایل‌ها را آزمایش کند، شواهد push validation و foundation tests همان SHA را مطالبه کند، فقط همان Runtime را روی URL canonical منتشر کند و build-info عمومی را read-back کند.
6. build identity باید در `build-info.json` عمومی، شامل `buildId`, `packSha`, `packCommit`, `runtimeCommit`, `runtimeRepository`, `runtimeRef` و شناسهٔ QA runهای همان SHA باشد. هر mismatch باید deployment را fail کند.
7. Machine QA، Human QA و Owner Approval مستقل‌اند. Machine PASS به معنی Human PASS یا Production approval نیست.
8. گزارش‌ها باید دقیقاً commit، run، URL، فایل‌های تغییرکرده، موارد ادغام‌شده، موارد رد/پارک‌شده و موارد باقی‌مانده را ثبت کنند. «مطابق همهٔ سوابق» تا زمان audit موردبه‌مورد ادعا نشود.
9. برای هر تغییر feature، قبل/بعد، source ref، مقصد Main، تست مرتبط و public build identity در QA Ledger ثبت شود. تغییرات ناسازگار یا نامطمئن بدون overwrite کورکورانه پارک شوند.

### وضعیت مرجع در زمان تثبیت
- Live-Pack Main: `a6f73ca91270a9624cda9d62593bdce71c543a7b`.
- Machine QA همان SHA: push validation run `49194933877` و foundation tests run `49194933886` — PASS.
- انتشار عمومی: run `49195276103` — SUCCESS؛ مقصد همان URL canonical.
- Emergency: درخت کاری خالی، commit `39cc114fb774ebf7c1c550bfbdd791cb41876047`؛ Pages setting همچنان `ENABLED_UNVERIFIED` است و خاموشی تنظیمات مدیریتی ادعا نمی‌شود.
- Human QA و Owner Product Approval: PENDING.

### محدودیت مهم تطبیق محتوا
موفقیت deployment فقط ثابت می‌کند همان commit از Live-Pack منتشر شده است؛ ثابت نمی‌کند تمام درخواست‌ها و همهٔ گزارش‌های تاریخی به‌طور کامل پیاده‌سازی شده‌اند. برخی فایل‌های کد در Product hub با Live-Pack Main متفاوت‌اند و Product hub منبع runtime نیست. هر feature باید با requirement و evidence خودش audit و در صورت تأیید به Main منتقل شود. هیچ فایل متفاوتی را بدون بررسی diff، تست و provenance جایگزین نکنید.


## اصلاح نهایی URL عمومی تست و Canonical — 2026-12-14

**تنها نشانی مجاز برای معرفی، لینک‌دادن، مستندات، تست انسانی، گزارش‌ها، خروجی Maya و Automation:**

`https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html`

- فقط همین URL دقیق را در READMEها، گزارش‌ها، manifestها، issueها، پیام‌های تیم، رابط سایت و خروجی‌های عامل‌ها منتشر کنید.
- نشانی ریشه با اسلش پایانی (`.../mobinabinshun-beep/`) نشانی canonical تستر نیست و نباید به‌عنوان لینک عمومی معرفی شود.
- هر URL دارای query tracking، از جمله `?utm_source=chatgpt.com`، لینک رسمی N.U نیست و نباید در اسناد یا رابط کاربری درج شود.
- در `index.html`، مقدار `rel=canonical` و `og:url` باید دقیقاً به URL بالا اشاره کنند.
- `sitemap.xml` فقط URL بالا را فهرست می‌کند.
- `build-info.json` باید `canonicalUrl` و `testerUrl` را برابر همین URL و `urlPolicy` را برابر `EXACT_INDEX_HTML_ONLY_NO_TRACKING_QUERY` ثبت کند.
- workflow انتشار باید این سه مقدار و identity عمومی را قبل از انتشار و در read-back پس از انتشار بررسی کند؛ هر اختلاف باید باعث fail شدن انتشار شود.
- URL پایه‌ای که GitHub Pages در خروجی داخلی deployment برمی‌گرداند صرفاً جزئیات فنی hosting است؛ آن را به کاربران یا تسترها ندهید.
- هیچ URL دیگری به‌عنوان مقصد تست یا نسخهٔ جایگزین ایجاد نشود.


### کنترل انتشار URL در CI
از commit مربوط به این اصلاح، workflow رسمی علاوه بر مقدار `canonicalUrl` و `testerUrl` در `build-info.json`، مقدار `rel=canonical`، `og:url`، ورودی یگانهٔ `sitemap.xml` و نبود `utm_source=` در صفحهٔ اصلی منتشرشده را کنترل می‌کند. mismatch باعث توقف انتشار می‌شود.


### هویت آخرین انتشار با URL دقیق
- تنها URL تستر: `https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html`.
- Live-Pack Main: `13bf4b0f28d64233423fea53303611ce196e2fb2`.
- Machine QA همان SHA: push validation `49212031123` و foundation tests `49212031443` — PASS.
- Pages deployment و read-back: `49212071332` — SUCCESS؛ مقدارهای canonicalUrl و testerUrl دقیقاً برابر URL بالا هستند.
- مسیر پایهٔ Pages فقط مقصد فنی host است؛ لینک عمومی، canonical، OG و sitemap نیست.


### آخرین read-back نهایی URL
انتشار با کنترل‌های جدید workflow در [run 49212286669](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49212286669) موفق شد. CI مقدار canonical، og:url، sitemap، build-info و نبود `utm_source=` را در خروجی عمومی بررسی کرد. Main SHA همان `13bf4b0f28d64233423fea53303611ce196e2fb2` و QA همان SHA شامل runهای `49212031123` و `49212031443` است.


## تثبیت انحصاری مسیر اجرا و توقف مسیرهای موازی — 2026-12-14

### وضعیت قطعی
- فقط `mobinabinshun-beep/Live-Pack@main` مرجع Runtime است.
- فقط `https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html` لینک عمومی/تستر است.
- فقط workflow `.github/workflows/deploy-live-pack-pages.yml` در مخزن Product مجاز به انتشار Pages است.
- workflow مخزن Live-Pack با نام `Live-Pack push validation` فقط تست و اعتبارسنجی انجام می‌دهد و حق انتشار Pages ندارد.
- workflow دوپکی `deploy-dual-live-pack-pages.yml` بازنشسته و job آن با شرط غیرقابل‌اجرا مسدود است.
- workflow ارتقای کاندید `promote-live-pack-candidate.yml` بازنشسته است و نباید هیچ snapshot یا runtime جایگزین بسازد.
- هیچ مسیر `/main/`، `/emergency/`، Pack Switcher، iframe یا لینک عمومی جایگزین مجاز نیست.
- شاخه‌های تاریخی/backup صرفاً سوابق پارک‌شده‌اند؛ منبع انتشار یا کاندید فعال محسوب نمی‌شوند. حذف کورکورانهٔ سوابق ممنوع است.
- Emergency در حالت پارک‌شده و غیرفعال باقی می‌ماند؛ تنظیم Pages آن هنوز از طریق دسترسی فعلی قابل تأیید/خاموش‌سازی نبوده و نباید ادعای خاموشی تنظیمات مخزن شود.

### کنترل‌های CI
- اعتبارسنجی Live-Pack اکنون Canonical و Open Graph دقیق `index.html`، Sitemap تک‌ورودی و نبود `utm_source=` را بررسی می‌کند.
- مقدار `build-info.json.promotion.deploymentTarget` نیز به URL دقیق `index.html` تثبیت شده است.
- تغییرات Live-Pack پس از Machine QA همان SHA و سپس انتشار تک‌پکی Product اعمال می‌شوند؛ هیچ شاخهٔ موازی برای توسعهٔ قابلیت‌ها ایجاد نشود.
- تست‌های CI و QA باقی می‌مانند؛ آن‌ها مسیر انتشار یا نسخهٔ Runtime جداگانه نیستند.

### ایدهٔ آینده — فقط مستند، غیرفعال و بدون اجرا
- امکان ثبت دامنهٔ کوتاه و خوانای اختصاصی N.U (برای نمونه دامنه‌ای با شناسهٔ N.U) بررسی شود؛ انتخاب/خرید دامنه، DNS، redirect یا تغییر لینک فعلی تا تصمیم و تأیید مالک انجام نمی‌شود.
- طراحی آیکن/نشان N.U برای favicon، آیکن صفحهٔ اصلی موبایل و نمایش بهتر در مرورگرها و موتورهای جست‌وجو بررسی شود. این مورد فعلاً صرفاً پیشنهاد طراحی است؛ فایل یا قابلیت جدیدی به Runtime اضافه نشده است.
- هر دامنهٔ کوتاه آینده فقط باید با redirect دائمی به همین URL canonical ختم شود؛ تا زمان تأیید رسمی، URL فعلی تغییرناپذیر و تنها مقصد تست است.


### Machine QA جدید روی Main و درخواست انتشار canonical
Live-Pack Main SHA جاری `4a35259ac536d2b2646dde4365da4ef1e65e8429`، push validation موفق `49216947218` و foundation tests موفق `49216947258` دارد. این به‌روزرسانی سیاست، انتشار تک‌پکی را دوباره فعال می‌کند تا همین SHA به تنها URL رسمی منتقل و read-back شود.


## اصل لازم‌الاجرای مسیر واحد و تست انسانی روی لینک — 2026-12-14

این الحاقیه از این لحظه بر همهٔ رویه‌های قبلیِ متعارض اولویت دارد:

1. **ایجاد کلون/فورک/مخزن جایگزین یا شاخهٔ موازی برای توسعه یا انتشار ممنوع است.** ادامهٔ کار فقط روی `Live-Pack@main` و مسیر رسمی موجود انجام می‌شود. هیچ runtime یا URL عمومی دوم ساخته نمی‌شود.
2. Checkout موقت و read-only که فقط داخل GitHub Actions رسمی برای ساخت/اعتبارسنجی لازم است، مخزن توسعه یا runtime موازی محسوب نمی‌شود و نباید به‌صورت پایدار نگهداری شود.
3. **تست انسانی فقط روی build دقیقِ منتشرشده و قابل تعامل در URL canonical انجام می‌شود.** تست محلی، CI سبز، اسکرین‌شات یا PR جای تست روی لینک را نمی‌گیرد.
4. هر درخواست تست انسانی باید به URL دقیق، Pack SHA/Build ID سرو‌شده و commit دقیق Live-Pack متصل باشد. تا پیش از موفقیت انتشار و read-back هویت، وضعیت «منتظر لینک قابل تجربه» است.
5. Human QA و Owner Product Approval مستقل می‌مانند. انتشار این نسخه صرفاً QA preview است و به معنی production approval نیست.
6. هیچ شاخهٔ تازه‌ای ساخته نشود. شاخه‌ها و PRهای تاریخیِ موجود فقط پس از ثبت شواهد و حفظ قابلیت بازیابی پارک/بسته می‌شوند؛ حذف یا بازنویسی کورکورانه ممنوع است.

### نامزد فعلی برای QA روی لینک

- Live-Pack Main SHA: `984fcd3180c4b6d0f0b9ace0d757dd5030d89a9a`.
- Version: `0.5.9-gen1-owner-experience-qa`.
- Same-SHA push validation: PASS — run [49371149307](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49371149307).
- Same-SHA foundation tests + Playwright browser smoke: PASS — run [49371149233](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49371149233).
- Exact delta archived and read-back verified 8/8 in `N.U-Game-Studio-Archive`.
- Human QA: PENDING — canonical URL now serves this exact Pack SHA and is interactable; human testing has not yet been performed.
- Owner Product Approval: PENDING.
- The following push is intended to trigger only the existing single-pack QA deployment workflow; it does not authorize production release.

**تنها لینک تستر:** https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html


- 2026-12-14 deployment retry note: same-commit Live-Pack Actions evidence lookup now sends an authenticated GitHub API request with the workflow's read-only Actions permission; the exact candidate SHA and QA run IDs remain unchanged. The single canonical Pages workflow is retriggered by this policy update. Human QA remains PENDING until public read-back verifies the exact Pack SHA.


- 2026-12-14 publication confirmation: the single canonical Pages deployment completed successfully in [run 49371829625](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49371829625). The exact public URL is https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html. Served Build ID, Pack SHA and Runtime Commit were read back and matched `984fcd3180c4b6d0f0b9ace0d757dd5030d89a9a`; same-SHA Machine QA runs were `49371149307` and `49371149233`. The link is now ready for Human QA; Human QA and Owner Product Approval remain PENDING.


## انتشار نامزد Chaos ده‌تعامل — 2026-12-14

این الحاقیه فقط workflow رسمی انتشار تک‌پکی را برای Main فعلی فعال می‌کند؛ runtime یا URL دوم ایجاد نمی‌شود.

- Canonical source: `mobinabinshun-beep/Live-Pack@main`.
- Exact candidate SHA: `f5b263011075160d8cea87978641d31a83971ff2`.
- Same-SHA foundation tests + Playwright browser smoke: [49384599187](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49384599187) — PASS؛ سناریوی مرورگر ۱۰ شلیک موفق Chaos را با ۹ کپسول و یک پلهٔ ارتقای توپ اجرا می‌کند.
- Same-SHA pack validation: [49384599305](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49384599305) — PASS.
- Pre-change recovery ref موجود و بدون تغییر: `backup/pre-owner-work-2026-12-14-ff70c546` → `984fcd3180c4b6d0f0b9ace0d757dd5030d89a9a`.
- Runtime changes are on the existing `main` only. No clone, fork, parallel repository or new branch was created.
- این به‌روزرسانی policy، deploy رسمی را روی URL canonical موجود trigger می‌کند. پس از پایان workflow باید Build ID، Pack SHA، Runtime Commit و URL سرو‌شده read-back شوند.
- Human QA: PENDING تا read-back عمومی SHA دقیق. CI PASS به‌تنهایی تست انسانی یا Owner Product Approval نیست.
- Shield Level 2 purchase price remains unresolved in the reviewed canonical records; this deploy does not invent or expose a purchase price for that tier.

**تنها URL تستر پس از تأیید انتشار:** https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html


### تأیید انتشار و read-back عمومی — 2026-12-14

- Deployment workflow: [49384891146](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49384891146) — SUCCESS؛ مرحلهٔ Verify public canonical demo نیز SUCCESS.
- Canonical URL: https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html
- Build ID / Pack SHA / Runtime Commit سرو‌شده: `f5b263011075160d8cea87978641d31a83971ff2`.
- Same-SHA foundation + Playwright smoke: [49384599187](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49384599187) — PASS.
- Same-SHA exact-pack validation: [49384599305](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49384599305) — PASS.
- Published artifact: `16804903326`; SHA-256 `4033e8c30ad7aef852ddabd2f0c21dd1780a39138f91252d11672803983e3819`.
- Public build is now HUMAN-QA-READY. Human QA itself remains PENDING; Owner Product Approval remains PENDING.
- Human test must record the exact URL above, Pack SHA above, device/OS/browser, viewport, input method, expected/actual and PASS/FAIL/BLOCKED. No other URL or branch is a test target.


## الحاقیهٔ وضعیت عملیاتی Emergency — 2026-12-16

این الحاقیه وضعیت فعلی را نسبت به snapshotهای تاریخی بالا ثبت می‌کند؛ تنها Runtime عمومی همچنان Live-Pack@main است.

- به دستور مستقیم مالک، میزکار خط دو از snapshot آرشیوی بازیابی شده و در Emergency-Live-Pack@main روی commit `701bfbcdd3079e2b0912000d0e0c038e7655f406` قرار دارد.
- این 83 فایل فقط میزکار موقت candidate برای ممیزی و Machine QA هستند؛ **Emergency Runtime عمومی، Pages مقصد انتشار یا مسیر قابل انتخاب کاربران نیست**.
- Machine QA روی exact SHA موفق: run `49675163595`; Candidate Integrity موفق: run `49675163823`; no-deploy guard موفق: run `49675163626`.
- Human tester فقط Finding/Report ثبت می‌کند؛ Human Acceptance در Emergency انجام نمی‌شود.
- Emergency deployment همچنان DISABLED است؛ Gate Pack عمومی و مسیر Emergency در navigation خاموش باقی می‌مانند تا سازگارسازی و تطبیق با معماری تک‌Runtime به‌صورت QA-only تمام شود.
- GitHub repository metadata هنوز Pages را enabled/unverified نشان می‌دهد؛ تا تأیید تنظیمات مدیریتی، هیچ deployment از Emergency مجاز نیست و خاموش‌بودن Pages ادعا نمی‌شود.
- 9 شاخهٔ تاریخی روی commit خالی قبلی پارک‌اند و فقط main روی snapshot فعال است؛ 10 ref، دو tip یکتا و صفر PR باز.
- پس از رفع موانع خط سه و تکمیل handoffهای Automation/Maya، میزکار تخلیه و به حالت Park بازمی‌گردد؛ manifest، provenance، test report و artifactها حفظ می‌شوند.

مرجع اجرایی مالک: https://github.com/mobinabinshun-beep/Repository/issues/106
