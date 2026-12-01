# نتایج آزمون — N.U Studio Standalone 0.1.0

**وضعیت:** CI بسته‌بندی موفق؛ تست انسانی و آزمون دستگاه هنوز در انتظار است.

## شواهد CI و بستهٔ فعلی
- Workflow: [N.U Studio standalone offline package — run #60](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46547313314)
- نتیجه: **SUCCESS**
- SHA دقیق build: `45fefa63a45aeac34e86f389739d542ba54be794`
- Artifact: `N.U-Studio-Standalone`
- Artifact ID: `15440070184`
- حجم: `28,684 bytes`
- SHA-256: `652f9554624feaa07a392f823301759f04eef56c4c06ef433bf9afb0420d7330`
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


## افزودهٔ Emergency Live-Pack — run #60
- Workflow run: [#60](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46547313314) — SUCCESS
- Source SHA: `45fefa63a45aeac34e86f389739d542ba54be794`
- Emergency artifact: `N.U-Studio-Emergency-LivePack`
- Artifact ID: `15440045264`
- Size: `35,548 bytes`
- Artifact digest: `sha256:050108fc07fd9c8b0a505468e3b64908d12d52881bdf83c0dfc859299a412b8c`
- Expiry: 2026-12-31
- Standalone ZIP artifact ID: `15440070184`; digest: `sha256:530b32d6bd95922ef09a970c7d6714b4eee3a2d67df0683277c4a32cfb102b6b`.
- Emergency envelope assembly and upload passed. Manifest labels the package as non-canonical/demo-only and prohibits deployment. Human drill remains PENDING; this run does not prove installation/runtime behavior or authorize merge/deploy.
