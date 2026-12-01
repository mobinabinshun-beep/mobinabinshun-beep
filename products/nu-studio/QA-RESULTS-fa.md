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
