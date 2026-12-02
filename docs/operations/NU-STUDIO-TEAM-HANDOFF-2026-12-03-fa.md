# تحویل عملیاتی تیم — N.U Studio 0.2 Preview

**آخرین بازبینی:** 2026-12-03  
**محصول:** N.U Studio Standalone 0.2.0-preview.2  
**مخزن:** `mobinabinshun-beep/mobinabinshun-beep`  
**شاخهٔ ادامهٔ کار:** `feat/nu-studio-child-first-ux-v0.2`  
**وضعیت:** ادامهٔ توسعه و QA مجاز؛ انتشار عمومی و استفادهٔ مستقل کودک هنوز تأیید نشده است.  
**مرجع رخداد:** [گزارش رخداد و hotfix راه‌اندازی](./NU-STUDIO-LAUNCH-INCIDENT-2026-12-01.md)  
**مرجع آزمون:** [دفتر شواهد QA](../../products/nu-studio/QA-RESULTS-fa.md)

---

## 1. خلاصهٔ وضعیت برای نفر بعدی

- خرابی گزارش‌شدهٔ «پنجرهٔ سیاه، خطای قرمز و بسته‌شدن فوری» در کد بازتولید شد.
- علت قطعی: برخورد نام متغیر کد زبان `$script:Lang` با نام کنترل ComboBox یعنی `$lang` در PowerShell؛ PowerShell به بزرگی/کوچکی حروف حساس نیست.
- اصلاح انجام شد: نام کنترل به `$languagePicker` تغییر یافت؛ کد زبان مستقل باقی ماند.
- خطاهای شروع برنامه اکنون در فایل پایدار ثبت می‌شوند؛ لازم نیست تستر از خطای سریع‌گذر اسکرین‌شات بگیرد.
- تصویر منظره دیگر به‌عنوان آیکن برنامه استفاده نمی‌شود؛ نشان اختصاصی N.U با زمینهٔ شفاف و هفت اندازه ساخته می‌شود.
- آخرین run بررسی‌شده پیش از این سند: [run #240](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46672936608)، موفق روی commit `4f938c4e0ef1648c3ec74cc9fe4ae5783ae12cf7`.
- نتیجهٔ CI فقط آزمون Windows Server 2022 runner است؛ تست GUI روی دستگاه مالک و پذیرش انسانی هنوز انجام نشده‌اند.
- `release_allowed=false` را تغییر ندهید مگر همهٔ gateهای QA، مجوز و پذیرش طبق تصمیم مالک تکمیل شده باشند.

## 2. ترتیب مطالعهٔ اجباری و کوتاه

هر مشارکت‌کننده قبل از تغییر کد این ترتیب را دنبال کند؛ مطالعهٔ کل مخزن برای هر تغییر کوچک لازم نیست:

1. `AGENTS.md` — اختیارها، مسیر سریع، حفاظت از داده و ممنوعیت rollback خودسرانه.
2. `CHANGE-AND-DEMO-PROTOCOL.md` — توالی تغییر، آزمون، checkpoint، گزارش و QA انسانی.
3. `docs/operations/LOCKED-AREAS.md` — نواحی قفل‌شده؛ این محصول نباید به HUD کلاسیک LV/XP/Mana یا قرارداد Gateway/controller دست بزند.
4. همین سند — handoff و ترتیب ادامهٔ کار.
5. `products/nu-studio/IMPLEMENTATION-LOG-2026-12-01-P0-P1-fa.md` — معماری تحویل، محدوده و کارهای باز.
6. `products/nu-studio/CHILD-FIRST-UX-REDESIGN-fa.md` — هدف تجربهٔ کودک‌محور.
7. `products/nu-studio/QA-PLAN-fa.md` و `products/nu-studio/QA-RESULTS-fa.md` — شناسه‌های آزمون و شواهد واقعی.
8. `products/nu-studio/HUMAN-TEST-REPORT-2026-12-01-02-fa.md` — شکست‌های build قبلی و معیارهای پذیرش؛ این گزارش را پاک یا به PASS تبدیل نکنید.
9. `docs/operations/NU-STUDIO-LAUNCH-INCIDENT-2026-12-01.md` — علت crash، اصلاح، محدودیت‌ها و recovery.

**یادداشت دسترسی:** پروتکل CHANGE به یک owner directive تاریخی در مسیر `Operations/2026-11-16/...` ارجاع می‌دهد که در ریشه/مسیرهای بررسی‌شدهٔ این شاخه موجود نبود. آن سند را در صورت نیاز از منبع اصلی مخزن/آرشیو تیم بازیابی و به فهرست اسناد لینک کنید؛ محتوای آن را حدس نزنید.

## 3. قرارداد فنی و مسیرهای مهم

| موضوع | مسیر/قرارداد |
|---|---|
| لانچر | `products/nu-studio/NU-Studio.ps1` |
| فایل اجرای لانچر | `products/nu-studio/NU-Studio.cmd` |
| نصب | `products/nu-studio/Setup.cmd` → `Setup.ps1` |
| حذف | `Uninstall.cmd` → `Uninstall.ps1` |
| ابزار Tiny World | `NU-Tiny-World.ps1` |
| ابزار Pixel Workshop | `NU-Pixel-Workshop.ps1` |
| زبان مشترک | `products/nu-studio/modules/NU-LanguageContext.ps1` |
| بسته‌بندی/CI | `.github/workflows/nu-studio-package.yml` |
| manifest | `products/nu-studio/product.json` |
| پروژه‌های کاربر | `Documents\N.U Projects` |
| ترجیح زبان | `%LOCALAPPDATA%\N.U\language.txt` |
| محل نصب per-user | `%LOCALAPPDATA%\Programs\NU-Studio` |
| لاگ نصب | `%LOCALAPPDATA%\N.U\Logs\setup.log` |
| لاگ شروع لانچر | `%LOCALAPPDATA%\N.U\Logs\launcher-startup.log` |

### قواعد داده و ایمنی

- نصب per-user است؛ برای اجرای عادی نباید نیاز به Administrator باشد.
- پروژه‌ها و فایل‌های `.bak` کاربر را در نصب مجدد، حذف یا rollback پاک نکنید.
- uninstall باید فایل‌های برنامه و میانبر شناخته‌شده را حذف کند و پروژه‌ها، ترجیح زبان و فایل‌های ناشناخته را نگه دارد؛ این رفتار هنوز روی دستگاه واقعی تأیید نشده است.
- Hardware Inventory و Game Discovery فقط‌خواندنی‌اند؛ هیچ Driver، Registry، تنظیم Windows یا فایل بازی را تغییر ندهید.
- هیچ credential، token، مسیر خصوصی، نام کاربری یا دادهٔ پروژهٔ واقعی را در گزارش commit نکنید.
- قبل از هر تست Save/Open از دادهٔ ساختگی در پوشهٔ آزمایشی استفاده کنید.

## 4. شواهد ماشینی ثبت‌شده

آخرین run کامل که هنگام تدوین این handoff بررسی شد:

- Workflow: [run #240](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/46672936608) — SUCCESS.
- Commit آزموده‌شده: `4f938c4e0ef1648c3ec74cc9fe4ae5783ae12cf7`.
- PASS: PowerShell parser روی ۱۰ فایل runtime.
- PASS: smoke ساخت فرم و کنترل‌ها از نسخهٔ BOM-encoded، تغییر زندهٔ زبان fa → en.
- PASS: LanguageContext برای هشت زبان، اعتبارسنجی کد و fallback.
- PASS: نشان N.U در هفت اندازه، ZIP allowlist با ۲۲ فایل.
- PASS: استخراج ZIP، اجرای Setup، بررسی مسیر فایل‌ها، میانبر دسکتاپ، مسیر آیکن و smoke لانچر نصب‌شده.
- Artifact: `N.U-Studio-Standalone`، ID `15502440418`.
- digest آرشیو بیرونی GitHub: `sha256:d1816c0387662ddb73445b5a53de490e1d339a9e6de8364ee553a0139812e7df`.
- آرشیو بیرونی فقط `N.U-Studio-Standalone.zip` را دارد؛ SHA-256 ZIP داخلی: `33b0925dedffa58e1effbe0234069da94f04df5fc79535685cbbecaa6a712e74`.
- تعداد فایل ZIP داخلی: ۲۲؛ ورودی نصب `Setup.cmd`.
- انقضای artifact در GitHub: 2026-12-31.
- Emergency LivePack ID `15503005053` است و فقط envelope نمایشی demo-only است؛ آن را به‌جای standalone installer نصب نکنید.

**هشدار provenance:** هر commit جدید ممکن است workflow تازه‌ای بسازد. پیش از دانلود یا توزیع داخلی، Actions را باز کنید و آخرین run موفق روی HEAD فعلی را پیدا کنید. run قدیمی‌تر را به‌عنوان build جدید معرفی نکنید. اگر artifact منقضی شد، از آخرین workflow موفق دوباره بسازید؛ ZIP را دستی از source تغییر‌یافته جایگزین نکنید.

## 5. روش درست دریافت و نصب بسته

GitHub artifact دو لایه ZIP دارد:

1. در Actions، آخرین run موفق روی HEAD فعلی را باز کنید.
2. فقط artifact با نام `N.U-Studio-Standalone` را دانلود کنید؛ `N.U-Studio-Emergency-LivePack` برای نصب نیست.
3. ZIP بیرونی GitHub را یک بار Extract کنید.
4. داخل آن `N.U-Studio-Standalone.zip` را پیدا کنید و در پوشه‌ای تازه Extract کنید.
5. در پوشهٔ دوم، `Setup.cmd` را اجرا کنید.
6. پس از نصب، میانبر N.U Studio را از Desktop اجرا کنید.
7. SHA-256 ZIP داخلی، commit و Actions run را در فرم دستگاه ثبت کنید.

اگر لانچر شکست خورد، اسکرین‌شات الزامی نیست؛ فایل `launcher-startup.log` را کپی کنید، اطلاعات خصوصی را بپوشانید و فقط متن پالایش‌شده را به تیم بدهید.

## 6. صف کار تیمی — از بالا به پایین

| اولویت | کار بعدی | نقش پیشنهادی | معیار خروج |
|---|---|---|---|
| P0 | نصب clean و upgrade روی Windows 10/11 x64 واقعی | Windows QA | INS-01 تا INS-03 با SHA و لاگ |
| P0 | Save/Open، .bak و schema 1 → 2 | N.U Studio developer + QA | WORLD-07 تا WORLD-10؛ round-trip و فایل نمونه |
| P0 | Uninstall و حفظ پروژه/زبان/فایل ناشناخته | Windows QA | UNI-01 و UNI-02؛ مقایسهٔ قبل/بعد |
| P0 | خطاهای startup در دستگاه واقعی و پایداری لانچر | Runtime developer | اجرای shortcut و CMD؛ هیچ crash بی‌لاگ |
| P1 | فارسی/عربی RTL و تمام هشت زبان در ابزارهای فرزند | Localization QA | LANG-01 تا LANG-06 با تصویر و گزارش پالایش‌شده |
| P1 | آزمون مستقل کودک‌محور بدون راهنمای شفاهی | Human tester | گزارش تازه؛ ثبت گیرکردن، زمان یافتن مسیر و فهم آیکن‌ها |
| P1 | آفلاین کامل | QA | OFF-01 پس از قطع اینترنت |
| P1 | Windows 7 SP1 x86 و x64 | Compatibility tester | دو گزارش مستقل؛ در نبود دستگاه BLOCKED |
| P1 | مجوز assetها و dependencyها | Release/License reviewer | تأیید مستند و قابل ردیابی |
| P2 | توسعهٔ Pixel Workshop مطابق موجودی ابزار حرفه‌ای | Studio developer + UX | PIX-01 تا PIX-04 و معیارهای سند طراحی |
| P2 | GTA Optimizer | خارج از این تحویل | فقط پروژهٔ مستقل با backup/restore و مجوز؛ Game Discovery را optimizer معرفی نکنید |

### نحوهٔ ثبت تست

- هر دستگاه یک کپی از `products/nu-studio/TEST-REPORT-fa.md` دارد.
- هر ردیف فقط PASS / FAIL / BLOCKED / NOT RUN؛ PASS فقط پس از اجرای واقعی.
- در FAIL: شناسهٔ تست، مراحل بازتولید، expected/actual، نسخهٔ Windows، معماری، PowerShell، commit، SHA و لاگ پالایش‌شده ثبت شود.
- گزارش خام حاوی اطلاعات شخصی یا پروژهٔ خصوصی وارد Git نشود.
- نتیجهٔ یک دستگاه را به کل ماتریس Windows تعمیم ندهید.

## 7. نقش‌ها و شیوهٔ ادامه

- **Maintainer:** آخرین HEAD و CI را بررسی کند، تغییرات را محدود نگه دارد، provenance و checkpoint را ثبت کند.
- **Runtime developer:** خطاهای PowerShell/WinForms و startup را با log پایدار رفع کند؛ برای هر bug آزمون بازتولیدپذیر اضافه کند.
- **Windows QA:** فقط روی دستگاه/VM مجاز و با دادهٔ آزمایشی نصب، upgrade، uninstall و offline را اجرا کند.
- **Studio developer:** Tiny World و Pixel Workshop را مطابق contract و بدون تغییر محدودهٔ نامرتبط توسعه دهد.
- **Localization QA:** ترجمهٔ کنترل‌ها، پیام‌ها، گزارش‌ها، RTL/LTR و انتقال زبان به process فرزند را بسنجد.
- **Human tester:** مسیر کودک‌محور را بدون توضیح شفاهی طی کند؛ نتیجهٔ منفی را بدون بازنویسی یا کم‌اهمیت‌سازی ثبت کند.
- **Owner:** تصمیم نهایی تجربه، پذیرش انسانی، مجوز و release را می‌دهد.

یک نفر می‌تواند چند نقش داشته باشد؛ نقش‌ها به معنی ادعای وجود عضو مشخص یا تعهد زمانی نیستند. نام افراد و تعداد اعضای فعال را بدون شواهد مشارکت ثبت نکنید.

## 8. Branch، checkpoint، backup و rollback

- مسیر ادامه همان شاخهٔ موجود `feat/nu-studio-child-first-ux-v0.2` است؛ PR یا شاخهٔ موازی نسازید مگر مالک صریحاً دستور دهد.
- نقطهٔ ادغام پایهٔ PR #270: `c983b24261c0308c9ca8264432b07ac28bbee1cc`.
- نقطهٔ پیش از hotfix لانچر: `240cc87c6ba948b4f919b176d8b6df2d308e0648`.
- commitهای hotfix و مستندات در تاریخچهٔ Git باقی‌اند؛ از revert عادی و محدود استفاده کنید، نه reset مخرب یا force-push.
- **Backup مستقل فایل/دستگاه در این تحویل انجام یا restore-verify نشده است.** Git commit نقطهٔ بازیابی کد است، نه backup از پروژه‌های کاربر یا وضعیت رایانه. پیش از آزمون مخرب/upgrade، checkpoint مستقل و قابل بازیابی بسازید و restore آن را واقعاً بررسی کنید.
- هیچ rollback خودسرانه، downgrade، حذف داده، تغییر رجیستری، driver یا فایل بازی انجام ندهید.

## 9. Release gate و ممنوعیت‌های صریح

- وضعیت محصول: internal preview.
- `release_allowed=false`؛ آن را برای سبزشدن CI تغییر ندهید.
- آزمون خودکار موفق جایگزین GUI واقعی، RTL چشمی یا پذیرش انسانی نیست.
- گزارش انسانی قبلی [HUMAN-TEST-REPORT-2026-12-01-02-fa.md](../../products/nu-studio/HUMAN-TEST-REPORT-2026-12-01-02-fa.md) برای build قبلی FAIL است؛ این سابقه باید حفظ شود و روی build اصلاح‌شده آزمون انسانی تازه انجام شود.
- انتشار عمومی فقط پس از بسته‌شدن gateهای بحرانی QA، تست دستگاه، تست کودک‌محور، مجوز و provenance artifact و تصمیم صریح مالک.
- public demo برای این بستهٔ native/offline به‌طور خودکار مناسب نیست؛ چیزی را در demo عمومی deploy نکنید مگر دامنه و مقصد صریحاً مجاز شده باشد.

## 10. تعریف تحویل کامل برای شیفت بعدی

شیفت بعدی باید بتواند بدون اتکا به مکالمهٔ قبلی:
1. از همین سند و QA-PLAN بفهمد چه چیزی ساخته شده و چه چیزی نشده است.
2. آخرین commit و run را از GitHub دوباره verify کند.
3. بستهٔ درست را از artifact standalone تشخیص دهد.
4. نصب را بدون اسکرین‌شات و با log پایدار عیب‌یابی کند.
5. هر تست را با شناسه و نتیجهٔ واقعی ثبت کند.
6. داده‌های کاربر و نواحی قفل‌شده را دست‌نخورده نگه دارد.
7. قبل از release، تصمیم مالک و gateهای انسانی را مطالبه کند.

**قاعدهٔ نهایی:** وضعیت نامعلوم را BLOCKED/NOT RUN بنویسید، نه PASS؛ هر تغییر مهم باید به این handoff، QA results و changelog/implementation log لینک شود.
