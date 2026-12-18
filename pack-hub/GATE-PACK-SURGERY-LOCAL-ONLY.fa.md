# کنسول جراحی محلی Emergency — بازنشسته و غیرفعال

- **Status:** RETIRED / INACTIVE / DO NOT USE
- **Date:** 2026-12-18
- **Scope:** فقط کنسول محلی جداسازی بصری لایه‌ها و راهنمای اجرای localhost
- **Archive:** `NUGS-EMERGENCY-WORKBENCH-RETIREMENT-2026-12-18`
- **Archive commit:** `c739291e8a969b6e1096187286b92ae711f0350e`
- **Archive path:** `03-PROJECT-ARCHIVES/NIROO-UNIVERSE/2026/NU-EMERGENCY-WORKBENCH-RETIREMENT-2026-12-18/`
- **Related Product PR:** #368 — closed unmerged; exact head `0fd12240a58ce50a6e4cacdc3c136b8abd839ad8`
- **Related Emergency PR:** #11 — closed unmerged; exact candidate `fafe94cd4d75322c5a0e0c58087209bd32cfdafc`
- **Emergency parked commit:** `507102602b06c161fe3b4946ab7051afb4ea7e77`

## تصمیم بازنشستگی

این ابزار فقط DOM لایه‌های یک Emergency runtime محلی را به‌صورت بصری ایزوله می‌کرد. این ابزار قرارداد Gate Pack برای تعویض پک نبود و نباید به‌عنوان مسیر ورود/خروج یا جابه‌جایی Main/Emergency معرفی می‌شد.

فایل اجرایی به یک صفحهٔ اطلاع‌رسانی ثابت و بدون JavaScript، iframe، کنترل تعاملی یا اتصال به Emergency تبدیل شده است. این راهنما نیز صرفاً سابقهٔ بازنشستگی است؛ دستورهای clone و localhost آن دیگر معتبر نیستند.

## مرزهای معماری که باید در سند مرجع جدید ثبت شوند

- Main مسیر نمایش ثابت پروژه است و URL آن تغییر نمی‌کند: https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html
- Emergency یک میزکار موقت QA/عملیات است، نه Runtime تولیدی کاربران و نه Runtime موازی دائمی.
- فقط در چرخهٔ فعال Emergency، دو پک موقت QA وجود دارند؛ Gate Pack روی Home سطح کنترل‌شدهٔ ورود، خروج و جابه‌جایی است. این وضعیت با سیاست تک‌پک Main در حالت عادی تناقض ندارد.
- Gate Pack با Hex Gateway یکی نیست. Gateway فقط ناوبری درون همان پک است.
- Gate Pack صحیح هنوز در این تغییر پیاده‌سازی نشده است. ابتدا باید قرارداد مالک، lifecycle، مسیرها، state/storage isolation، failure/rollback و تست‌ها در Repository مستند و سپس از روی کدهای تاریخی ممیزی شود.
- Emergency هرگز به‌عنوان Runtime تولیدی روی سیستم کاربران منتشر نمی‌شود.
- هیچ‌یک از این بندها مجوز deployment، merge یا promotion نیست.

## کدهای تاریخی حفظ‌شده

- `pack-hub/pack-gate.js` و `pack-hub/pack-gate.css` حذف یا تغییر نکرده‌اند؛ آن‌ها منبع تاریخی برای ممیزی و reuse هستند.
- Product PR #368 و فایل‌های دقیق head آن در Archive حفظ شده‌اند.
- Emergency main/candidate snapshot و QA evidence در همان Archive حفظ شده‌اند.

## مسیر ثابت نمایش

تنها لینک ثابت و مرجع نمایش اصلی:
https://mobinabinshun-beep.github.io/mobinabinshun-beep/index.html
