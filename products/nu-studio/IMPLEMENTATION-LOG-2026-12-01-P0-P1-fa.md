# گزارش اجرایی ادغام — N.U Studio 0.2

**مخزن:** mobinabinshun-beep/mobinabinshun-beep  
**PR واحد:** [#270](https://github.com/mobinabinshun-beep/mobinabinshun-beep/pull/270)  
**مقصد ادغام:** `feat/nu-studio-child-first-ux-v0.2`  
**شاخهٔ کاری موجود:** `work/nu-studio-child-first-ux-p0-p1`  
**سیاست:** شاخه یا PR جدید ساخته نمی‌شود؛ این PR مسیر واحد ادغام است.

## 1. خروجی‌های پیاده‌سازی‌شده

- لانچر کودک‌محور با سه کارت ساخت دنیا، بازی‌های من و بازی/یادگیری؛ ابزارهای بزرگ‌ترها در بخش جدا.
- Tiny World بومی با چهار preset، اشیای تصویری، drag، پاک‌کن، Undo، Play، حرکت صفحه‌کلید/دکمه‌ای و ذخیرهٔ پیش‌فرض.
- ذخیرهٔ پروژه در Documents/N.U Projects؛ schema 2 و واردکردن schema 1؛ backup با پسوند .bak.
- ماژول مشترک زبان با هشت کد، persistence، fallback به Windows UI culture و انتقال به ابزار فرزند.
- Pixel Workshop اولیه با بوم 16×16، شابلون‌ها، پنج نقش، فایل .nupixel و PNG.
- Hardware Inventory و Game Discovery با رفتار فقط‌خواندنی.
- بسته‌بندی per-user با Setup.cmd یگانه در ریشه و runtime زیر app/.
- راهنمای عملیاتی، راهنمای کاربر، manifest، برنامهٔ QA و workflow با تست خودکار زبان.

## 2. قرارداد نصب و داده

| داده | محل | رفتار حذف |
|---|---|---|
| برنامه | %LOCALAPPDATA%\Programs\NU-Studio | فایل‌های شناخته‌شده حذف می‌شوند |
| زبان | %LOCALAPPDATA%\N.U\language.txt | حفظ می‌شود |
| دنیاها | Documents\N.U Projects | حفظ می‌شوند |
| فایل ناشناخته | محل قرارگیری | حفظ می‌شود |

## 3. اجرای CI

Workflow: `.github/workflows/nu-studio-package.yml`

با هر PR مرتبط، parser ده اسکریپت runtime، تست هشت زبان و fallback، تولید ICO، ساخت ZIP allowlist، کنترل تنها Setup.cmd در ریشه و upload artifact اجرا می‌شود. در شاخهٔ مقصد نیز push مرتبط CI را فعال می‌کند. اجرای موفق قبلی #171 فقط نسخهٔ همان commit را ثابت می‌کند؛ برای کد فعلی باید اجرای جدید روی head فعلی بررسی شود.

## 4. Gateهای ادغام و انتشار

**ادغام توسعه:** پس از CI جدید سبز، بررسی اختلاف با base و نبود conflict، PR #270 در شاخهٔ مقصد ادغام شود. هدف، بازکردن مسیر کار تیم است؛ ادغام به معنی release نیست.

**انتشار عمومی:** تست واقعی نصب/اجرا/ذخیره/بازکردن/حذف، تست هشت زبان و RTL، تست آفلاین، آزمون انسانی کودک‌محور، تأیید مجوز و SHA آخرین artifact الزامی است.

## 5. کارهای باز به ترتیب اجرا

| اولویت | کار | خروجی قابل تحویل | مالک عملیاتی |
|---|---|---|---|
| P0 | CI جدید روی PR #270 | parser + language test + ZIP سبز | Maintainer |
| P0 | نصب/اجرای Windows 10/11 x64 | فرم تست با SHA و PASS/FAIL | Windows tester |
| P0 | Save/Open/backup/schema migration | فایل نمونه و نتیجهٔ round-trip | N.U Studio dev |
| P0 | Uninstall و حفظ پروژه/زبان | گزارش قبل/بعد مسیرهای داده | Windows tester |
| P1 | RTL فارسی/عربی و هشت زبان | ماتریس تصویری و گزارش زبان | Localization QA |
| P1 | آزمون کودک‌محور بدون راهنمای شفاهی | گزارش مشاهده و اصلاحات | Human tester |
| P1 | Windows 7 SP1 x86/x64 | نتایج دو دستگاه واقعی یا ثبت BLOCKED | Compatibility tester |
| P2 | توسعهٔ Pixel Workshop بومی | مرحلهٔ native بعدی با معیار پذیرش | Studio dev |
| P2 | قرارداد اتصال Driver به Base Platform/Launcher | ADR و API contract؛ بدون وابستگی زمانی | Platform + Driver |
| P3 | GTA Optimizer امن و برگشت‌پذیر | طراحی backup/restore و آزمون sandbox | آینده؛ خارج از این تحویل |

## 6. روش اجرای هر تست

1. آخرین artifact موفق `N.U-Studio-Standalone` را دریافت کنید.
2. SHA-256، commit، نسخهٔ Windows، معماری و PowerShell را ثبت کنید.
3. فقط در پوشهٔ تست و با دادهٔ آزمایشی اجرا کنید.
4. شناسهٔ QA را در TEST-REPORT-fa.md ثبت کنید.
5. برای FAIL، مراحل بازتولید و لاگ بدون دادهٔ شخصی را ضمیمه کنید.
6. برای عدم دسترسی به دستگاه یا قابلیت، BLOCKED/NOT RUN ثبت کنید؛ PASS حدس زده نشود.

## 7. مرزهای محصول و عدم توقف تیم

- Driver مسیر مستقل خود را دارد؛ این تحویل نه کد Driver را ادغام اجباری می‌کند و نه توسعهٔ آن را متوقف می‌کند.
- N.U Studio بدون انتظار برای Driver توسعه می‌یابد.
- اتصال آینده از طریق Base Platform contract طراحی می‌شود، نه وابستگی build/runtime در این نسخه.
- Game Discovery فقط‌خواندنی است؛ GTA Optimizer هنوز ساخته نشده.
- مرورگر Pixel Art Studio مرجع است؛ هیچ قابلیت browser-only به نسخهٔ native نسبت داده نمی‌شود.

## 8. بازگشت

اگر CI یا تست نشان داد تغییرات پرخطرند، همان PR را اصلاح کنید. پس از ادغام، برای بازگشت commit ادغام را revert کنید؛ force-push و بازنویسی تاریخچه ممنوع. داده‌های کاربر و پروژه‌ها را هنگام rollback پاک نکنید.

**آخرین وضعیت باید از خود PR و آخرین run خوانده شود؛ شمارهٔ run یا SHA قدیمی به‌عنوان وضعیت فعلی استفاده نشود.**
