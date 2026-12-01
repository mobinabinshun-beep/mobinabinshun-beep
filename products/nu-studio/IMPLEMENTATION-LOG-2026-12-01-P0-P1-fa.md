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


## یافتهٔ مهم reuse-first و مرزبندی 2D

- در default branch مخزن Product، ابزار browser-based Pixel Art Studio وجود دارد: `pixel-art-studio.html`، `nu-pixel-art-studio.js` و `nu-studio-pro-tools.js`.
- قابلیت‌های آن در سند `docs/creative-studio/NU-2D-STUDIO-TOOL-INVENTORY-AND-ICON-EXPORT-2026-11-16.md` ثبت شده و PRهای #163، #238، #239 و #241 در تاریخچهٔ آن دیده می‌شوند.
- سند `NU-2D-PRO-TOOLS-LOCK-2026-11-16.md` این ابزار مرورگری را در scope مشخص freeze کرده است؛ این شاخه هیچ فایل browser-based Studio را تغییر نداده و نباید بدون دستور صریح جداگانه آن freeze را باز کند.
- سند مادر P-N.U تصریح می‌کند ابزار browser-based را نباید با Pixel Workshop بومی یکی دانست یا وجود قابلیت‌های مرورگری را در بستهٔ مستقل ادعا کرد.
- تصمیم فنی ادامه: قابلیت‌های حرفه‌ای باید به‌صورت مرحله‌ای و native به WinForms Pixel Workshop منتقل شوند؛ نه اینکه مرورگر، CDN یا فایل HTML به وابستگی بستهٔ آفلاین تبدیل شود. پیش از هر مرحله، ADR کوچک، allowlist فایل، تست و مرزهای freeze لازم است.

## تکمیل بررسی بسته‌بندی

- بازبینی پس از ساختاردهی ZIP نشان داد لانچر هنوز `USER-GUIDE-fa.md` را از پوشهٔ نصب باز می‌کند؛ بنابراین `Setup.ps1` باید آن فایل و `product.json` را نیز از ریشهٔ بسته به مسیر نصب کپی کند.
- این دو فایل به allowlist نصب اضافه شدند؛ Uninstaller از قبل آن‌ها را در فهرست حذف امن شناخته بود.
- Setup.cmd در ریشه تنها ورودی CMD باقی مانده، اما خود فایل CMD هنوز آیکن embedded ندارد. ICO چنداندازه به shortcut و launcher می‌رسد؛ نمایش آیکن Setup در Explorer هنوز حل/آزموده نشده و P0 کامل نیست.

## وضعیت recovery و اجرای تست

- شاخهٔ پایهٔ بدون تغییر و نقطهٔ شروع کاندید: `feat/nu-studio-child-first-ux-v0.2` @ `65c2445455cdb90e58d65d8402e5015710107a17`.
- شاخهٔ کاری فعلی: `work/nu-studio-child-first-ux-p0-p1`; PR پیش‌نویس #270؛ base commit همچنان `65c2445455cdb90e58d65d8402e5015710107a17` و دست‌نخورده است؛ هنوز ادغام نشده است.
- شاخهٔ پایه دست‌نخورده و برای مقایسه/بازیابی موجود است. snapshot محتوایی در N.U-Game-Studio-Archive برای این تغییرات هنوز ساخته نشده؛ بنابراین هیچ وضعیت BACKUP-VERIFIED ادعا نمی‌شود.
- برای head اولیه وضعیت Actions خالی بود؛ پس از اصلاح، اجرای package workflow شمارهٔ 171 با موفقیت تمام شد. آخرین تغییر فهرست parser و QA plan پس از آن انجام شده و parser فایل NU-LanguageContext در اجرای جدید هنوز تأیید نشده است.
- هیچ PowerShell parser، ZIP build، Windows runtime، install/upgrade/uninstall، Windows 7 x86/x64، RTL visual یا human acceptance به‌عنوان PASS اعلام نمی‌شود.
- چون این کاندیدا هنوز draft و machine-unverified است، به demo/Live-Pack منتقل نمی‌شود و انتشار عمومی همچنان BLOCKED می‌ماند.


## افزوده‌های child-first و Tiny World بومی

- خانهٔ لانچر به سه کارت تصویری بزرگ تبدیل شد: ساخت دنیای تازه، بازی‌های من، بازی و یادگیری. ابزارهای بزرگ‌ترها به پنل جداگانه و بسته منتقل شدند.
- آیکن کارت‌ها با GDI/System.Drawing رسم می‌شوند؛ برای این سه کارت به فونت emoji یا شبکه نیاز نیست.
- Tiny World اکنون چهار پیش‌نمایش Meadow/Island/Sky/Empty، اشیای تصویری درخت/ستاره/آب/خانه/پل/شخصیت، کلیک و drag، پاک‌کن، Undo، Play، کلیدهای جهت‌نما و دکمه‌های حرکتی روی صفحه دارد.
- ذخیرهٔ پیش‌فرض در Documents/N.U Projects بدون تایپ نام، ذخیرهٔ خودکار هنگام خروج، فایل پشتیبان .bak و بازکردن schema=1 با ذخیرهٔ جدید schema=2 اضافه شده‌اند.
- بارگذاری XML از resolver خارجی استفاده نمی‌کند، اندازهٔ فایل محدود است و مختصات/نوع شیء/سلول تکراری اعتبارسنجی می‌شوند.
- یک ماژول مشترک NU-LanguageContext.ps1 انتخاب زبان، تشخیص culture ویندوز، ذخیره در LocalAppData و انتقال زبان به ابزارهای فرزند را مدیریت می‌کند.
- راهنمای چندزبانه START-HERE.txt اکنون هم نصب و هم استفادهٔ اولیه از سه گزینهٔ اصلی را توضیح می‌دهد و از لانچر باز می‌شود.
- همهٔ موارد بالا فقط candidate implementation هستند؛ تست parser واقعی PowerShell، نصب، runtime، RTL، migration و پذیرش انسانی هنوز PASS نشده‌اند.


## شواهد CI و اصلاح خطای parser — 2026-12-01

- اجرای Windows package workflow شمارهٔ 169 در `NU-Tiny-World.ps1:192` خطای parser دربارهٔ عبارت آرایه‌ای در حلقهٔ XML پیدا کرد.
- حلقهٔ serialization به دسترسی صریح `GetValue(x,y)` و ساخت گام‌به‌گام عنصر XML تغییر کرد.
- اجرای بعدی شمارهٔ 171 موفق شد: PowerShell 5.1 parsing برای 9 فایل فهرست‌شده، تولید ICO هفت‌اندازه، ساخت ZIP، بررسی allowlist و upload artifact.
- Artifact `N.U-Studio-Standalone`: شناسهٔ 15462722985، اندازهٔ 269845 بایت، SHA-256 بسته برابر `5206cce3e61666a9d1a724c4fb8a25955ab95351b33ee13c1f55c24dfa00c549` و SHA-256 فایل artifact برابر `87f398c4e8388d904ca378f57007cd9a567f731e17d16fa36646cc5a671003af` (از گزارش همان اجرا).
- Artifact دوم `N.U-Studio-Emergency-LivePack` یک preview envelope است، نه Live-Pack عمومی؛ شناسهٔ آن 15462722984 و اندازه‌اش 279634 بایت است؛ SHA-256 بستهٔ داخلی `574A4A0C4C744FBAA5B235D7AF18FD8D90EC87C6D9515A126316186FC68EC5E5` و SHA-256 فایل artifact برابر `db6445f4c28e418410b9c1fcf5ec9d54b7cf91de51133f5a3802613bc87918a5` است. manifest آن `canonical=false`، `demoOnly=true` و `deploymentAllowed=false` ثبت کرده است.
- بررسی بعدی نشان داد فایل مشترک `NU-LanguageContext.ps1` در ZIP وجود داشت اما در فهرست parser اجرای 171 نبود؛ workflow اصلاح شد تا آن فایل را نیز parse کند. به‌علت نبود اجرای جدید قابل مشاهده پس از آخرین commit، parse این ماژول هنوز تأییدشده نیست.
- اجرای مستقل Hardware Intelligence با شناسهٔ 46598726926 در زمان ثبت این یادداشت هنوز `queued` بود؛ نتیجه‌ای برای آن ادعا نمی‌شود.
- پس از اجرای 171 فقط فهرست parser در workflow و مستندات QA تغییر کرده‌اند؛ کد runtime داخل artifact با کد runtime فعلی یکسان است. بااین‌حال artifact اجرای 171 را باید candidate دانست، نه release.
- اجرای نصب واقعی، upgrade، uninstall، Windows 7 x86/x64، visual RTL، و human acceptance همچنان باز است.
