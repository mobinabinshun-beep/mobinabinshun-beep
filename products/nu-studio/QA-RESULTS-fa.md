# نتایج آزمون — N.U Studio Standalone 0.1.0

**وضعیت:** CI بسته‌بندی موفق؛ تست انسانی و آزمون دستگاه هنوز در انتظار است.

## شواهد CI و بسته
- Workflow: [N.U Studio standalone offline package — run #48](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46539917065)
- نتیجه: **SUCCESS**
- SHA دقیق build: `84b07412f0f3558c4a5537a4e690467cb03f931e`
- Artifact: `N.U-Studio-Standalone`
- Artifact ID: `15436860068`
- حجم: `27,215 bytes`
- SHA-256: `c508a3c71aee6e7d55bd3252a7f13d909543131f918af641dac9cc005b54f37e`
- تاریخ ایجاد: 2026-11-30
- انقضای artifact: 2026-12-30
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
