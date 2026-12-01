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


## N.U Studio 0.2 child-first candidate — CI run #171

- Workflow run: [#171](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46598726944) — SUCCESS
- Source commit at the time of this run: `237e44aa52c8b7aacc178235069790d8bf4d1ef3`
- Standalone artifact: `N.U-Studio-Standalone`
- Artifact ID: `15462722985`
- Size: `269845 bytes`
- SHA-256 of the package ZIP: `5206cce3e61666a9d1a724c4fb8a25955ab95351b33ee13c1f55c24dfa00c549`
- GitHub uploaded-artifact ZIP digest: `87f398c4e8388d904ca378f57007cd9a567f731e17d16fa36646cc5a671003af`
- Emergency preview envelope: `N.U-Studio-Emergency-LivePack`, artifact ID `15462722984`, size `279634 bytes`
- Emergency envelope SHA-256: `574A4A0C4C744FBAA5B235D7AF18FD8D90EC87C6D9515A126316186FC68EC5E5`
- Emergency uploaded-artifact digest: `db6445f4c28e418410b9c1fcf5ec9d54b7cf91de51133f5a3802613bc87918a5`
- The emergency manifest explicitly marks the envelope `canonical=false`, `demoOnly=true`, `deploymentAllowed=false`; it is not a public release or canonical Live-Pack.

### Results for run #171

| حوزه | وضعیت | توضیح |
|---|---|---|
| PowerShell 5.1 parser | PASS WITH SCOPE LIMIT | 9 files in the then-current parser allowlist passed; shared NU-LanguageContext.ps1 was included in the ZIP but not yet in the parser list |
| ICO generation | PASS | seven icon sizes generated from official artwork |
| ZIP allowlist/content verification | PASS | exact expected package entries verified |
| Standalone ZIP build | PASS | artifact above created |
| Artifact upload | PASS | standalone and non-canonical preview envelope uploaded |
| Shared LanguageContext parser | PENDING | parser allowlist was updated after run #171; no subsequent run is available in this record |
| Hardware Intelligence validation workflow | QUEUED | run ID 46598726926; no result recorded |
| Static delimiter/quote scan | PASS | 10 changed PowerShell files had balanced delimiters and quotes; this is not a parser result |
| Windows install/runtime | NOT RUN | no physical Windows test |
| Windows 7 x86/x64 | NOT RUN | no compatibility claim |
| RTL visual and child usability | NOT RUN | new UI awaits human acceptance |
| Save/open round-trip and schema-1 migration | NOT RUN | code path exists; runtime data test remains open |
| Upgrade/uninstall/data preservation | NOT RUN | no physical test |

**Decision:** the 0.2 package is a CI-built preview candidate only. Do not merge, publish, or deploy it as a canonical Live-Pack until the pending parser scope, Windows runtime, data-safety and human acceptance gates pass.
