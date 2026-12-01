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
| PowerShell parser فعلی | PENDING latest run | CI-01 سبز روی head فعلی و شامل LanguageContext |
| LanguageContext persistence/fallback | PENDING latest run | CI-02 سبز برای هر هشت زبان |
| ICO و ZIP allowlist | PASS تاریخی؛ PENDING latest run | CI-03 تا CI-05 روی head فعلی |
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
