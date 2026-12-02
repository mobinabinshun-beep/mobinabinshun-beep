# دفتر شواهد آزمون — N.U Studio 0.2

**وضعیت فعلی:** Preview داخلی؛ ادغام توسعه مجاز پس از CI جدید، انتشار عمومی همچنان مسدود تا تست دستگاه و پذیرش انسانی.

## شواهد تاریخی

### Build اولیه 0.1
- Workflow run #61 در 2026-12-01 برای commit `c2288e8b71ac58e2a8522e9c1a93b6d1c44e8f96` موفق شد.
- این build prototype بود و تست انسانی کودک‌محور را رد کرد؛ برای نسخهٔ جاری artifact معتبر نیست.

### Candidate 0.2 — run #171
- Workflow run #171 روی commit `237e44aa52c8b7aacc178235069790d8bf4d1ef3` موفق شد.
- Artifact: `N.U-Studio-Standalone`, ID `15462722985`, حجم `269845 bytes`.
- SHA-256 ZIP: `5206cce3e61666a9d1a724c4fb8a25955ab95351b33ee13c1f55c24dfa00c549`.
- اجرای #171 قبل از اضافه‌شدن LanguageContext به parser allowlist بود؛ بنابراین parser همهٔ فایل‌های فعلی را ثابت نمی‌کند و این artifact برای توزیع نسخهٔ فعلی superseded است.
- Emergency preview envelope با manifest غیرcanonical، demoOnly و deploymentAllowed=false ساخته شد؛ این artifact Live-Pack عمومی نیست.

## وضعیت فعلی

| حوزه | وضعیت | معیار اثبات |
|---|---|---|
| PowerShell parser فعلی | PASS — run #240 | ۱۰ فایل runtime، شامل LanguageContext |
| LanguageContext persistence/fallback | PASS — run #229 | هر هشت زبان، کد نامعتبر، fallback فارسی و env فرزند |
| لانچر و تغییر زندهٔ زبان | PASS — run #229 | اجرای فرم و تغییر fa → en روی Windows runner |
| ICO و ZIP allowlist | PASS — run #229 | نشان N.U اختصاصی، ۷ اندازه و ۲۲ فایل مجاز |
| استخراج، نصب و shortcut/icon | PASS — run #229 | Extract، Setup، مقصد shortcut، وجود ICO و اجرای لانچر نصب‌شده |
| نصب فیزیکی روی رایانهٔ کاربر | NOT RUN | آزمون دستگاه واقعی همچنان لازم است |
| نصب واقعی Windows | NOT RUN | INS-01 تا INS-03 در گزارش دستگاه |
| Tiny World runtime و Save/Open | NOT RUN | WORLD-01 تا WORLD-10 |
| Pixel Workshop | NOT RUN | PIX-01 تا PIX-04 |
| هشت زبان و RTL | NOT RUN | LANG-01 تا LANG-06 |
| Hardware/Game read-only | NOT RUN | HW-01 و GAME-01 |
| آفلاین | NOT RUN | OFF-01 |
| Uninstall/data preservation | NOT RUN | UNI-01 و UNI-02 |
| Windows 7 x86/x64 | NOT RUN | دستگاه فیزیکی جداگانه |
| Human child-first acceptance | BLOCKED / PENDING | تستر بدون راهنمای شفاهی، گزارش مستقل |
| مجوز رسمی محصول | OPEN | تأیید مالک محصول |

## Gate تصمیم

- **ادغام به شاخهٔ توسعه:** آخرین CI مربوط به PR #270 باید سبز باشد و mergeability برقرار باشد. این کار برای بازکردن مسیر تیم است و release approval نیست.
- **انتشار عمومی:** همهٔ موارد بحرانی در QA-PLAN روی دستگاه واقعی PASS؛ RTL و تست انسانی قبول؛ مجوز و provenance artifact ثبت.
- **عدم دسترسی به دستگاه:** BLOCKED ثبت شود، نه PASS.
- **هر از دست‌رفتن داده یا تغییر ناخواستهٔ سیستم:** FAIL بحرانی؛ توزیع همان build متوقف شود.

## ثبت گزارش‌های جدید

هر تستر یک نسخه از `TEST-REPORT-fa.md` را برای دستگاه خود تکمیل کند. فایل گزارش خامی که اطلاعات شخصی دارد به مخزن commit نشود؛ نسخهٔ پالایش‌شده و بدون دادهٔ حساس ثبت شود.


## اجرای جاری PR #270 — run #201

- PR head: `1861bc5f6175d8d6f7a24e53b8179044ca73061b`
- Workflow run #201: [N.U Studio standalone offline package](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46601455242) — **SUCCESS**
- PowerShell 5.1 parser: **PASS** برای هر ۱۰ فایل runtime، شامل `NU-LanguageContext.ps1`.
- LanguageContext test: **PASS** برای ذخیره/بازیابی هر ۸ زبان، رد کد نامعتبر، fallback به culture فارسی Windows، و متغیر زبان فرزند.
- ICO: **PASS**؛ اندازه‌های 16/24/32/48/64/128/256 px تولید شد.
- ZIP allowlist: **PASS**؛ ۲۲ فایل مورد انتظار و تنها `Setup.cmd` در ریشه.
- Standalone artifact: ID `15464336143`, size `269198 bytes`, uploaded-artifact digest `sha256:a3048c74a643c5f61da849615bb6d6f9f9d2c7f05fb91bc68dad6da521d9fb52`.
- SHA-256 فایل داخلی `N.U-Studio-Standalone.zip`: `2681979cad7436c856d7e1f9e1212facf6719e5882f4acc1b8a9667642b642a2`.
- Emergency preview envelope: ID `15464560494`, size `279507 bytes`, uploaded-artifact digest `sha256:073dacff24705571f74a5a4513152b7d6a7508cb5bff39b7331dfe653a8982d9`; SHA-256 ZIP داخلی `E43B818FB6DB129A1BC90EF279851ECA74092B50B5E8021A5C838C177222FCD7`. Manifest همچنان `canonical=false`, `demoOnly=true`, `deploymentAllowed=false`.
- انقضای فعلی artifactها: 2026-12-31؛ تنظیم retention workflow برابر 30 روز است.
- Workflow مستقل Hardware Intelligence، run #109 / ID `46601455327`، هنگام ثبت هنوز queued است؛ نتیجهٔ PASS/FAIL اعلام نمی‌شود.
- هیچ نصب یا اجرای GUI روی Windows واقعی، تست RTL چشمی، Save/Open round-trip، Uninstall یا پذیرش انسانی از این run اثبات نمی‌شود.

**تصمیم:** بسته‌سازی و آزمون خودکار زبان برای PR فعلی PASS است؛ PR برای ادغام توسعه آماده می‌شود. انتشار عمومی همچنان تا تکمیل تست‌های دستگاه و انسانی ممنوع است.


## اجرای PR #270 پس از عملیاتی‌سازی مستندات — run #203

- Head: `e9b88b90800429d19985cf904ecf946c8acab684`
- Workflow run #203: [N.U Studio standalone offline package](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46601674269) — **SUCCESS**
- PowerShell 5.1 parser: 10/10 فایل runtime، شامل LanguageContext — PASS.
- LanguageContext: هر هشت زبان، رد کد نامعتبر، fallback به فرهنگ فارسی Windows و انتقال متغیر فرزند — PASS.
- تولید ICO هفت‌اندازه — PASS.
- ZIP allowlist و تنها Setup.cmd در ریشه — PASS.
- Artifact `N.U-Studio-Standalone`: ID `15463897365`، حجم `269197 bytes`، GitHub digest `sha256:8ba1dc8067cd35256878912e76cc2ad822430de3bd6d5d12d232a01f2a7f3a10`.
- SHA-256 ZIP داخلی: `1f9221bc03a432e225487b94fd6b24b447a5f9a99c924f94b639bb3a9442bc04`.
- Emergency preview: ID `15463518200`، GitHub digest `sha256:53c784dc5fee547854762ef7f0212e12125744f64b2bc3b7a2303e8790d53ba7`؛ SHA-256 envelope `BAF6BD7B912F1999AD6E375C6F880B2CACDCC810F2940B1D77DD5A9C43891ACC`. همچنان demo-only و غیرقابل deployment.
- Hardware Intelligence validation run #111 / ID `46601674375` هنگام ثبت هنوز queued بود.
- تست نصب و runtime، RTL چشمی، Save/Open روی Windows واقعی، Windows 7 و تست انسانی هنوز NOT RUN/BLOCKED هستند.


## ادغام توسعه و build شاخهٔ مقصد — 2026-12-01

- PR #270 با موفقیت به `feat/nu-studio-child-first-ux-v0.2` ادغام شد.
- Merge commit: `c983b24261c0308c9ca8264432b07ac28bbee1cc`.
- Workflow پس از ادغام: [run #206](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46601995678) — **SUCCESS** روی merge commit.
- تمام ۱۰ فایل PowerShell parse شدند؛ تست هشت زبان و fallback موفق؛ تولید ICO، ZIP allowlist و upload موفق.
- Standalone artifact ID `15463877234`, size `269197 bytes`, uploaded-artifact digest `sha256:318ea44b668f2760e53a7d5c8fc60568dc5374d5249df3ed8080c3e616423a09`.
- SHA-256 فایل ZIP داخلی: `3db9f4adc8e90131acc3399cae95f3a52f27787dba4203089e77a7f4e0bb08c2`.
- Emergency preview artifact ID `15463957109`, uploaded digest `sha256:d05acab8c86be2c575f59b3ba0f04a5cb3f54943c0435370cfc74cc7e3c1e3ce`, envelope SHA-256 `7DA4569DA8BEFAF38ECE0820F1424FBBB4BF44E82A0E16986094205F3F68A75B`. Manifest هنوز demo-only/noncanonical و deployment ممنوع است.
- Hardware Intelligence validation run #113 / ID `46601995679` در زمان ثبت هنوز queued بود؛ نتیجه‌ای ادعا نمی‌شود.
- ادغام و CI هیچ‌کدام تست نصب/GUI واقعی، RTL چشمی، Save/Open روی Windows، Windows 7 یا پذیرش انسانی را انجام نداده‌اند.


## رخداد راه‌اندازی و hotfix — 2026-12-01

- گزارش انسانی: [گزارش دوم آزمون انسانی](HUMAN-TEST-REPORT-2026-12-01-02-fa.md) — FAIL برای build قبلی؛ توزیع آن متوقف ماند.
- علت قطعی crash در شروع با آزمون Windows runner بازتولید شد: متغیر کد زبان `$script:Lang` با متغیر کنترل ComboBox به نام `$lang` برخورد داشت. PowerShell نسبت به بزرگی/کوچکی حروف حساس نیست؛ کنترل ComboBox مقدار کد زبان را overwrite می‌کرد و lookup جدول ترجمه با مقدار نامعتبر به خطای `Cannot index into a null array` می‌رسید.
- اصلاح: نام کنترل به `$languagePicker` تغییر کرد؛ قرارداد کد زبان `$script:Lang` مستقل ماند.
- آزمون smoke روی Windows Server 2022 runner اکنون فرم و کنترل‌ها را initialize می‌کند و تغییر زندهٔ زبان فارسی و بازگشت به انگلیسی را اجرا می‌کند — PASS.
- CMDهای Setup و Launcher اکنون stdout/stderr را در `%LOCALAPPDATA%\N.U\Logs\setup.log` و `launcher-startup.log` ثبت می‌کنند؛ خطای startup در برنامه نیز log و پیام قابل مشاهده دارد.
- تولید آیکن از crop تصویر منظره به نشان اختصاصی N.U روی زمینهٔ شفاف تغییر کرد؛ ورودی‌های 16/24/32/48/64/128/256 px تولید شدند.
- باگ دوم در تولید ICO نیز رفع شد: cast مستقیم `x/8` در PowerShell گرد می‌کرد و برای ستون‌های انتهایی از محدودهٔ ماسک خارج می‌شد؛ index اکنون با Floor محاسبه می‌شود.
- Workflow run #229: [Windows package + extracted install smoke](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46672147497) — SUCCESS روی commit `625029a3f87d9ef47c94d05f0fbcf99804617655`.
- Artifact: `N.U-Studio-Standalone`, ID `15500902938`, size `105636 bytes`, uploaded-artifact digest `sha256:c42620e9db3b0643486e5c277406c34915bdf9b37c06083ec74036f1fd750b98`.
- SHA-256 فایل نصب داخلی `N.U-Studio-Standalone.zip`: `b70cf66f6a1a3b0ed33ba187ec52f6604375bcd480e621231f707ab9c9ebbf4e`.
- تست استخراج ZIP، اجرای Setup، ساخت shortcut، وجود مسیر آیکن و smoke اجرای نسخهٔ نصب‌شده در Windows runner — PASS.
- هنوز اثبات نشده: تعامل GUI واقعی با کاربر، Tiny World Save/Open و migration، backup/restore پروژه، RTL چشمی، uninstall/data preservation، Windows 7 x86/x64 و پذیرش کودک‌محور.
- `release_allowed` همچنان `false` است؛ وضعیت Preview داخلی حفظ می‌شود. هیچ انتشار عمومی یا ادعای پذیرش انسانی انجام نشده است.

جزئیات incident، اصلاح‌ها و rollback reference در [گزارش رخداد راه‌اندازی N.U Studio](../../docs/operations/NU-STUDIO-LAUNCH-INCIDENT-2026-12-01.md) ثبت شده است.


## آخرین build اصلاح‌شده پس از تکمیل مستندات — run #234

- Workflow: [run #234 — N.U Studio standalone offline package](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46672516685) — **SUCCESS**.
- Commit آزموده‌شده: `0251a79d0244ac60304c5ac03fe0b617c5e32b5b`.
- Parser ده فایل runtime — PASS.
- Smoke لانچر BOM-encoded، ساخت فرم/کنترل‌ها و تغییر زندهٔ زبان fa → en — PASS.
- LanguageContext برای هر هشت زبان، fallback و انتقال env فرزند — PASS.
- تولید نشان N.U در هفت اندازه، ZIP allowlist با ۲۲ فایل — PASS.
- Extract بسته، اجرای Setup، بررسی shortcut و مسیر آیکن، smoke لانچر نصب‌شده — PASS.
- Artifact: `N.U-Studio-Standalone`, ID `15501362990`, size `105924 bytes`, GitHub digest `sha256:4d1c3c348f0d816322ccf7f26637e9d611304fcf85a3d310b5490fa3a9e4f75f`.
- SHA-256 فایل داخلی `N.U-Studio-Standalone.zip`: `abdbec757fc639c50b6ef07d99de1199e238fd3ef3fd27d56628ab70643fe5e7`؛ ۲۲ فایل.
- Manifest همچنان `release_allowed=false`.
- run #234 فقط Windows Server 2022 runner را ثابت می‌کند؛ آزمون روی رایانهٔ صاحب محصول، تعامل GUI واقعی، Save/Open، RTL چشمی، uninstall/data preservation، Windows 7 و پذیرش انسانی هنوز انجام نشده‌اند.

**تصمیم:** بستهٔ اصلاح‌شده برای یک آزمون محدود روی دستگاه واقعی آماده است، اما برای انتشار عمومی یا استفادهٔ مستقل کودک تأیید نشده است.


## آخرین build با manifest به‌روزشده — run #237

- Workflow run #237: [N.U Studio standalone offline package](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46672733325) — **SUCCESS**.
- Commit: `71d0fc23d01e6d89109cde86d37d5be81008ff65`.
- Parser، LanguageContext هشت‌زبانه، smoke راه‌اندازی فرم و تغییر زندهٔ زبان، ICO هفت‌اندازه، ZIP allowlist، استخراج، Setup، shortcut/icon و smoke لانچر نصب‌شده — همگی PASS.
- Artifact: `N.U-Studio-Standalone`, ID `15501546412`, size `105865 bytes`, uploaded-artifact digest `sha256:c807bfeee25a50f5463e5316139de19d2d67c8d33e8e6e0c4c81904d203a038f`.
- SHA-256 فایل داخلی `N.U-Studio-Standalone.zip`: `ef710753bf94344f5e4f3091ed8140b3d1d67abfce99fb2a4e0a4da2ca32a051`؛ ۲۲ فایل؛ تنها Setup.cmd در ریشه.
- این build همچنان Preview داخلی است؛ هیچ تست GUI واقعی روی رایانهٔ مالک، Save/Open، RTL چشمی، uninstall/data preservation، Windows 7 یا پذیرش انسانی انجام نشده است.


## آخرین build مرجع برای ادامهٔ تیم — run #240

- وضعیت: **SUCCESS**؛ آخرین run بررسی‌شده روی commit `4f938c4e0ef1648c3ec74cc9fe4ae5783ae12cf7`.
- [مشاهدهٔ GitHub Actions run #240](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46672936608).
- تمام مراحل job بسته‌بندی موفق: parser ۱۰ فایل runtime؛ smoke لانچر BOM و تغییر زبان fa → en؛ LanguageContext هشت‌زبانه؛ تولید ICO؛ ZIP allowlist؛ استخراج و نصب؛ بررسی shortcut/icon؛ smoke لانچر نصب‌شده.
- Artifact: `N.U-Studio-Standalone`، ID `15502440418`، حجم `105865 bytes`، digest آرشیو بیرونی GitHub: `sha256:d1816c0387662ddb73445b5a53de490e1d339a9e6de8364ee553a0139812e7df`.
- ZIP بیرونی فقط یک عضو دارد: `N.U-Studio-Standalone.zip`. SHA-256 فایل ZIP داخلی: `33b0925dedffa58e1effbe0234069da94f04df5fc79535685cbbecaa6a712e74`؛ ۲۲ فایل؛ ورودی نصب `Setup.cmd`.
- Artifact تا 2026-12-31 در GitHub Actions نگه‌داری می‌شود.
- Emergency LivePack ID `15503005053` و digest `sha256:d80c65c3e0337e4c016b7f78bccb167dfb6494dedebc85139910023f377f0903` است؛ این بسته demo-only است و برای نصب standalone استفاده نشود.
- شواهد فوق فقط Windows Server 2022 runner را پوشش می‌دهد؛ نصب روی رایانهٔ کاربر، Save/Open واقعی، RTL چشمی، uninstall/data preservation، Windows 7 و پذیرش انسانی هنوز اثبات نشده‌اند.
- تصمیم: `release_allowed=false`؛ Preview داخلی؛ انتشار عمومی و ادعای پذیرش انسانی ممنوع تا gateهای باز بسته شوند.


## آخرین build برای تحویل تیم — run #248

- [GitHub Actions run #248](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46973679336) — **SUCCESS** روی commit `4bef8bd6851e612f6f27116c34b0dfc71d317beb`.
- مراحل کامل job PASS: parser ده فایل runtime؛ smoke لانچر BOM و تغییر fa → en؛ LanguageContext هشت‌زبانه؛ تولید ICO؛ ZIP allowlist؛ Extract و Setup؛ بررسی shortcut/icon؛ smoke لانچر نصب‌شده.
- Artifact standalone: ID `15655521999`، حجم `106629 bytes`، GitHub outer digest `sha256:0ac83d769a477aa25173fa23e90242da07318256ebdc8a39fa13b112c7ff8212`.
- ZIP بیرونی فقط یک عضو دارد: `N.U-Studio-Standalone.zip`. SHA-256 ZIP داخلی: `a556ef926dbc190314bebb8c67bd193d5e5cb03ebd8d98428f4e39b5c59390bc`؛ ۲۲ فایل؛ تنها CMD ریشه `Setup.cmd`.
- Artifact تا 2027-01-01 نگه‌داری می‌شود.
- Emergency LivePack ID `15656740991` است؛ صرفاً demo-only و برای نصب standalone نیست.
- نتیجه فقط Windows Server 2022 runner را پوشش می‌دهد. نصب روی رایانهٔ واقعی، Save/Open، RTL چشمی، uninstall/data preservation، Windows 7 و پذیرش انسانی هنوز PENDING/BLOCKED هستند.
- `release_allowed=false` و internal-preview حفظ می‌شود.


## آخرین build ثبت‌شده برای handoff — run #251

- [GitHub Actions run #251](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46973925347) — **SUCCESS** روی commit `7c997e8173be607aa96e073a546f81c241d3133d`.
- همهٔ مراحل job PASS: parser ۱۰ فایل؛ launcher smoke و fa → en؛ LanguageContext هشت‌زبانه؛ ICO؛ allowlist؛ extract/setup؛ shortcut/icon؛ installed-launcher smoke.
- Standalone artifact ID `15655247352`، حجم `106841 bytes`، outer digest `sha256:e93b2f0b8cee68ccb1afbf8e6c6ee4189343325cea5f3096e61087e991569df7`.
- ZIP بیرونی فقط `N.U-Studio-Standalone.zip` را دارد؛ SHA-256 ZIP داخلی `fae4ac1d953f383df8f9ee966680926e4a00d33c6c9ffbfe4ea5f4fd0178900f`، تعداد ۲۲ فایل، تنها CMD ریشه `Setup.cmd`.
- Artifact تا 2027-01-01 نگه‌داری می‌شود.
- Emergency LivePack ID `15655986811`، demo-only؛ برای نصب standalone استفاده نشود.
- CI روی Windows Server 2022 runner است و تست GUI واقعی/Save-Open/RTL انسانی/Windows 7 را اثبات نمی‌کند.
- `release_allowed=false`؛ internal preview.


## آخرین HEAD تأییدشده برای تحویل — run #254

- [GitHub Actions run #254](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46974166632) — **SUCCESS** روی commit `506b93015a286dc1db45225cdf930c9028fdf325`.
- همهٔ مراحل job PASS: parser ۱۰ فایل runtime؛ smoke فرم و تغییر زندهٔ زبان fa → en؛ LanguageContext هشت‌زبانه؛ ICO هفت‌اندازه؛ ZIP allowlist؛ استخراج/Setup؛ shortcut/icon؛ smoke لانچر نصب‌شده.
- Artifact standalone ID `15658010316`، حجم `106841 bytes`، digest آرشیو بیرونی `sha256:713c7fcca1d1f96275e43e6eeedb928f34bde0199dcc2a3898d2600e6a2b031e`.
- SHA-256 ZIP داخلی `f2ec9ca4732101cf4d16b252dd52de9848ef52159258cad90eb3a5df464f4f7a`؛ ۲۲ فایل؛ تنها CMD ریشه `Setup.cmd`.
- Emergency LivePack ID `15657316293`؛ demo-only، برای نصب standalone نیست.
- Artifact تا 2027-01-01 نگه‌داری می‌شود. نتیجه فقط Windows Server 2022 runner را پوشش می‌دهد.
- دستگاه واقعی، Save/Open، RTL چشمی، uninstall/data preservation، Windows 7 و پذیرش انسانی هنوز PENDING/BLOCKED هستند؛ `release_allowed=false`.


## آخرین build برای handoff تیم — run #258

- [GitHub Actions run #258](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46974482582) — **SUCCESS** روی commit `a33ec58b5d360b6def3e804264fb6226ef9f17f9`.
- parser ۱۰ فایل، smoke فرم و تغییر fa → en، LanguageContext هشت‌زبانه، ICO هفت‌اندازه، ZIP allowlist، Extract/Setup، shortcut/icon و smoke لانچر نصب‌شده — همه PASS.
- Artifact standalone ID `15656411880`، حجم `106833 bytes`، outer digest `sha256:db11dd6686352c470ce58a09a84e0b9dc75153b02b5f0f1f54cb37cecbfe8adc`.
- SHA-256 ZIP داخلی `373f9e343a5a1f1b28da15b5d59e6d69890ce5cc70b3555cfa57c8bceb171b6d`؛ ۲۲ فایل؛ تنها CMD ریشه `Setup.cmd`.
- Emergency LivePack ID `15656386775`، فقط demo-only؛ برای نصب standalone نیست.
- Artifact تا 2027-01-01 نگه‌داری می‌شود. فقط Windows Server 2022 runner آزموده شده است.
- نصب واقعی، Save/Open، RTL چشمی، uninstall/data preservation، Windows 7 و پذیرش انسانی هنوز PENDING/BLOCKED هستند؛ `release_allowed=false`.
