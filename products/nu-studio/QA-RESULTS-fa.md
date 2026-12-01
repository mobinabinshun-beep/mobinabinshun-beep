# نتایج آزمون — N.U Studio Standalone 0.1.0

**وضعیت:** CI بسته‌بندی موفق؛ تست انسانی و آزمون دستگاه هنوز در انتظار است.

## شواهد CI و بستهٔ فعلی
- Workflow: [N.U Studio standalone offline package — run #61](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46547556788)
- نتیجه: **SUCCESS**
- SHA دقیق build: `c2288e8b71ac58e2a8522e9c1a93b6d1c44e8f96`
- Artifact: `N.U-Studio-Standalone`
- Artifact ID: `15440255341`
- حجم: `28,684 bytes`
- SHA-256 فایل داخلی `N.U-Studio-Standalone.zip`: `dcc4f7db4b5a4a6e1f804a7601010033d244a53baf07f398f9d9be45f4d782de`
- تاریخ ایجاد: 2026-12-01
- انقضای artifact: 2026-12-31
- نتیجهٔ مراحل: parse هشت اسکریپت PowerShell، ساخت بسته از allowlist، کنترل ZIP و آپلود artifact همگی PASS.

## اصلاح‌های لازم برای رسیدن به CI PASS
1. خواندن صریح UTF-8 برای parse کردن متن‌های چندزبانه در Windows PowerShell.
2. اصلاح serialization خانه‌های grid در ذخیرهٔ پروژه با دسترسی صریح به آرایهٔ دوبعدی.
3. ساده‌سازی دو رشتهٔ UI چینی که parser ویندوزی رد می‌کرد.
4. نرمال‌سازی جداکنندهٔ مسیرهای داخل ZIP و اصلاح indentation مرحلهٔ اعتبارسنجی.

## وضعیت آزمون‌ها
| حوزه | وضعیت | توضیح |
|---|---|---|
| Parse اسکریپت‌ها | PASS | هشت فایل با UTF-8 صریح parse شدند |
| ساخت ZIP و allowlist | PASS | مرحلهٔ اعتبارسنجی محتویات ZIP موفق شد |
| آپلود artifact | PASS | artifact بالا ساخته و ثبت شد |
| نصب واقعی Windows | NOT RUN | نیازمند دستگاه واقعی |
| اجرای لانچر و Tiny World | NOT RUN | نیازمند دستگاه واقعی |
| Save/Open پروژه | NOT RUN | منطق parse شده؛ round-trip واقعی هنوز تست نشده |
| Read-only hardware/game discovery | NOT RUN | نیازمند دستگاه واقعی |
| Uninstall و حفظ داده | NOT RUN | نیازمند دستگاه واقعی |
| Windows 7 x86/x64 | NOT RUN | ادعای سازگاری ممنوع تا تست فیزیکی |

## قانون انتشار
CI PASS فقط سلامت parse و بسته‌بندی را برای SHA ثبت‌شده ثابت می‌کند؛ اجرای واقعی WinForms، نصب، ذخیره/بازگشایی، حذف امن و قبولی انسانی را ثابت نمی‌کند. محصول همچنان Preview است و نتیجهٔ تست اعضا باید با فرم `TEST-REPORT-fa.md` ثبت شود.


## افزودهٔ Emergency Live-Pack — run #61
- Workflow run: [#61](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46547556788) — SUCCESS
- Source SHA: `c2288e8b71ac58e2a8522e9c1a93b6d1c44e8f96`
- Emergency artifact: `N.U-Studio-Emergency-LivePack`
- Artifact ID: `15437679992`
- Size: `35,548 bytes`
- SHA-256 فایل ZIP مربوط به Emergency envelope (از log): `2f42e9c3edd90a94d2b6ab9cb172fcb0cf80801bd19a252929bdb83e5badc1e5`
- GitHub uploaded-artifact digest: `sha256:dcaab8d867f5b6c2bfdc0674ab47ebafae581570bc18d8712359d18b194f828c`
- Expiry: 2026-12-31
- Standalone artifact ID: `15440255341`; GitHub uploaded-artifact digest: `sha256:ff66b28f137452fa208ae5b08ed09e7c7fcb2a242ca9c4884cd910c93d7a662a`; inner ZIP SHA-256: `dcc4f7db4b5a4a6e1f804a7601010033d244a53baf07f398f9d9be45f4d782de`.
- Emergency envelope assembly and upload passed. Manifest labels the package as non-canonical/demo-only and prohibits deployment. Human drill remains PENDING; this run does not prove installation/runtime behavior or authorize merge/deploy.


## تست انسانی — 2026-12-01 — UX-FAIL
- گزارش: [HUMAN-TEST-REPORT-2026-12-01-fa.md](HUMAN-TEST-REPORT-2026-12-01-fa.md)
- بازطراحی لازم: [CHILD-FIRST-UX-REDESIGN-fa.md](CHILD-FIRST-UX-REDESIGN-fa.md)
- نتیجه: تستر نتوانست بدون تکیه بر توضیح بیرونی مسیر شروع، بازی‌ساز و بازی را بفهمد؛ رابط بصری برای کودک ناکافی و نمادگذاری حرفی grid نامفهوم بود.
- تصمیم: توقف انتشار عمومی؛ نسخهٔ 0.1 فقط prototype داخلی. این گزارش کیفی یک تستر است و ادعای پژوهش روان‌شناختی ندارد.
- هیچ معیار نصب/ذخیره/حذف یا سازگاری سیستم‌عامل با این تست UX تأیید نشده است.
