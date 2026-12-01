# گزارش اجرای اصلاحات P0/P1 — N.U Studio 0.2

**تاریخ:** 2026-12-01  
**شاخهٔ پایه:** `feat/nu-studio-child-first-ux-v0.2`  
**شاخهٔ کاندیدا:** `work/nu-studio-child-first-ux-p0-p1`  
**Pull Request:** [#270 — P0/P1 child-first remediation candidate](https://github.com/mobinabinshun-beep/mobinabinshun-beep/pull/270)  
**وضعیت انتشار:** BLOCKED — این گزارش به معنی تأیید یا انتشار نیست.

## تغییرات پیاده‌سازی‌شده در شاخهٔ کاندیدا

### P0 — بسته‌بندی و کشف فایل نصب
- فایل‌های runtime در ساختار `app/` بسته‌بندی می‌شوند.
- در ریشهٔ ZIP فقط `Setup.cmd` به‌عنوان فایل CMD باقی می‌ماند؛ `NU-Studio.cmd` و `Uninstall.cmd` داخل `app/` هستند.
- `Setup.ps1` فایل‌های شناخته‌شده را از `app/` به مسیر نصب per-user کپی می‌کند و فایل‌های ناشناخته را حذف نمی‌کند.
- فایل `START-HERE.txt` راهنمای کوتاه نصب را به هشت زبان نمایش می‌دهد.
- workflow تولید ICO چنداندازهٔ 16، 24، 32، 48، 64، 128 و 256 پیکسل را از artwork رسمی N.U انجام می‌دهد.
- Setup، میانبر دسکتاپ و لانچر از همان فایل ICO استفاده می‌کنند؛ نمایش واقعی آیکن در Explorer و پنجرهٔ Setup هنوز باید روی Windows بررسی شود.

### P1 — زبان و نقش کاراکتر
- انتخاب زبان لانچر در `%LOCALAPPDATA%\N.U\language.txt` ذخیره و در اجرای بعدی بازیابی می‌شود.
- زبان انتخابی از طریق پارامتر به Pixel Workshop، Hardware Intelligence و Game Discovery منتقل می‌شود.
- Pixel Workshop، Game Discovery و گزارش Hardware Inventory برای هشت زبان متن‌های محلی‌سازی‌شده دارند.
- فارسی و عربی در Pixel Workshop و Hardware Intelligence حالت RTL می‌گیرند؛ آزمون چشمی و چیدمان واقعی هنوز لازم است.
- نقش‌های Player، NPC، Companion، Enemy و Neutral به‌صورت انتخابی اضافه شده‌اند و در metadata فایل `.nupixel` ذخیره می‌شوند.
- فایل‌های قدیمی `.nupixel` که metadata نقش ندارند، با نقش پیش‌فرض Player باز می‌شوند.

## فایل‌های اصلی تغییرکرده
- `products/nu-studio/NU-Studio.ps1`
- `products/nu-studio/NU-Pixel-Workshop.ps1`
- `products/nu-studio/Setup.ps1`
- `products/nu-studio/START-HERE.txt`
- `products/nu-studio/README.md`
- `products/nu-studio/QA-PLAN-fa.md`
- `products/nu-studio/CHANGELOG.md`
- `tools/nu-hardware-intelligence/NU-Hardware-Intelligence-GUI.ps1`
- `tools/nu-hardware-intelligence/NU-Hardware-Inventory.ps1`
- `tools/nu-hardware-intelligence/NU-Game-Discovery-GUI.ps1`
- `tools/nu-hardware-intelligence/NU-Game-Discovery.ps1`
- `.github/workflows/nu-studio-package.yml`

## مواردی که هنوز انجام نشده‌اند
- بازطراحی Native Tiny World از grid نمادهای متنی به اشیای تصویری قابل تشخیص.
- ساخت جریان سه‌مرحله‌ای خانهٔ کودک‌محور: ساخت بازی تازه، پروژه‌های من، بازی/یادگیری.
- هم‌راستاسازی کامل Pixel Workshop با میزکار حرفه‌ای 2D (لایه‌ها، selection، undo/redo، zoom، ابزارهای بیشتر و tooltipها).
- آزمون آیکن چنداندازه روی Windows Explorer، Setup، shortcut و پنجرهٔ لانچر.
- تست نصب، ارتقا، حذف، ذخیره/بازگشایی و اجرای آفلاین روی دستگاه‌های Windows.
- تست واقعی فارسی/عربی RTL و همهٔ هشت زبان در ابزارهای فرزند.
- ساخت GTA Optimizer؛ در این شاخه Game Discovery همچنان فقط‌خواندنی است و هیچ فایل GTA تغییر نمی‌کند.

## وضعیت آزمون و پذیرش

| دروازه | وضعیت |
|---|---|
| تغییرات سورس | IMPLEMENTED — candidate branch |
| بررسی استاتیک دستی قراردادها | PARTIAL |
| PowerShell parser در Windows CI | PENDING |
| ساخت ZIP و بررسی allowlist | PENDING |
| آزمون runtime در Windows | PENDING |
| آزمون Windows 7 x86/x64 | PENDING |
| آزمون انسانی چندکاربره | PENDING |
| تأیید مالک محصول | PENDING |
| انتشار عمومی | BLOCKED |

هیچ تست PowerShell، نصب واقعی، آزمون دستگاه، پذیرش انسانی یا انتشار موفق در این گزارش ادعا نشده است. در صورت شکست CI، ابتدا خطاها اصلاح می‌شوند و تا قبولی مجدد بسته توزیع نمی‌شود.
