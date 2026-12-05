# N.U WorldCraft Studio — دفتر تصمیم و نقشه راه

- شناسه: `NUGS-WCS-DECISIONS-001`
- نسخه: 0.2.0
- وضعیت: PROPOSED
- آخرین ثبت: 2026-12-05

## تصمیم‌های ثبت‌شده

| ID | تصمیم/قاعده | وضعیت |
|---|---|---|
| WCS-D001 | سه سطح Beginner / Creator / Advanced | ثبت‌شده از درخواست مالک؛ نیازمند تأیید محصول |
| WCS-D002 | سه نمای Side / Isometric 45° / Top Down | ثبت‌شده |
| WCS-D003 | First Person دوربین مستقل از سه نمای پایه است | اصلاح مفهومی تأییدشده در گفتگو |
| WCS-D004 | انیمیشن‌ها محدود به preset نیستند؛ کلیپ طولانی، loop، IdleLong و Sleep مجازند | ثبت‌شده |
| WCS-D005 | اکشن‌های ترکیبی ورودی به sequence قابل ویرایش نگاشت شوند | ثبت‌شده |
| WCS-D006 | نمونه‌های آماده و Skip/Replay در تمام آموزش‌ها | ثبت‌شده |
| WCS-D007 | سه لایه پیش‌زمینه/میانه/پس‌زمینه | ثبت‌شده |
| WCS-D008 | رشد خودکار محله 5 دقیقه‌ای و توقف درخواست تأیید پس از 30 دقیقه | مقدار پیش‌فرض پیشنهادی |
| WCS-D009 | حمله دشمن با فاصله 10 دقیقه، گروه 3 دشمن و بازسازی 5 دقیقه‌ای | مقدار پیش‌فرض پیشنهادی |
| WCS-D010 | هدف سخت‌افزاری 1GB RAM، یک هسته CPU، گرافیک اقتصادی | هدف تحقیق، بدون تضمین |
| WCS-D011 | محصول local-first و قابل انتقال، با uninstall غیرمخرب برای پروژه/سیو | اصل طراحی |
| WCS-D012 | ابزار Pixel Art موجود باید reuse/extend شود، نه fork موازی | تصمیم معماری پیشنهادی |
| WCS-D013 | میزکار Beginner / Creator / Advanced یک محیط مشترک با progressive disclosure است؛ سطح‌ها قابلیت‌های پروژه را حذف نمی‌کنند | ثبت‌شده |
| WCS-D014 | First Person یک حالت دوربین چهارم و مستقل است؛ Side/Isometric/Top Down سه نمای پایه باقی می‌مانند | ثبت‌شده؛ پیش‌نمایش اولیه محدود است |
| WCS-D015 | چرخه‌های انیمیشن سفارشی با مدت و Loop Mode مستقل از presetها تعریف می‌شوند | ثبت‌شده؛ prototype اولیه |
| WCS-D016 | پنج الگوی اکشن نمونه فقط preset هستند؛ action sequence باید قابل توسعه و remap باشد | ثبت‌شده؛ prototype اولیه |

## نقشه راه

### P0 — Foundation
- اسناد، مدل پروژه، شناسه‌های feature و schema.
- audit هدفمند Pixel Art Studio و Launcher.
- قرارداد داده پروژه و asset registry.
- UI shell سه‌سطحی و localization.
- تست عملکرد baseline.

### P1 — First playable vertical slice
- ایجاد پروژه محلی.
- انتخاب Side/Isometric/Top Down و پیش‌نمایش مستقل First Person.
- شخصیت نمونه و ویرایش پیکسلی.
- rig دوبعدی ساده.
- Idle، IdleLong، Walk، Jump، Sleep.
- زمین کوچک، خانه نمونه و درخت.
- Play/Stop و تعامل.
- ذخیره و بازگشایی.

### P2 — Authoring expansion
- Creator timeline و state graph واقعی.
- ویرایشگر فریم و اسکلت.
- اکشن‌های ترکیبی و remapping.
- طراحی خانه مرحله‌ای و interior.
- audio toy.
- دارایی‌های تعاملی و لایه‌ها.

### P3 — Simulation
- NPC role/relationship.
- اقتصاد و تولید.
- شهر، مغازه، بیمارستان، کارخانه، معدن، مزرعه.
- دشمن، دفاع، نبرد، تخریب و بازسازی.

### P4 — World scale and delivery
- chunk streaming و Loop.
- ماد و permission model.
- portable package و installer/uninstaller.
- مهاجرت بین سیستم‌ها.
- ماتریس OS/hardware و تست واقعی.

## وضعیت شواهد — به‌روزرسانی 2026-12-05

- سند محصول ثبت شده: بله، روی شاخه `feature/worldcraft-studio-foundation`.
- نمونه قابل‌بازی: کد HTML در شاخه `feat/worldcraft-first-playable-20261205`.
- commit نمونه قابل‌بازی: `e7517917edc3e8ed900fd050eed461fe4aa4d8b5`.
- امکانات موجود در نمونه: میزکار سه‌سطحی، کنترل جزئیات، چهار انتخاب دوربین (Side/Isometric/Top Down/First Person preview)، انتخاب حالت‌های رفتاری، ساخت چرخه سفارشی با مدت/Loop، پنج preset اکشن و ذخیره/ورود/خروج JSON.
- First Person فعلی: پیش‌نمایش پرسپکتیو دوبعدی؛ **موتور سه‌بعدی واقعی یا دوربین اول‌شخص نهایی نیست**.
- انیمیشن فعلی: انتخاب حالت و پیش‌نمایش رفتاری؛ **ویرایشگر کامل فریم، rig/bone، timeline تعاملی و state graph هنوز پیاده‌سازی نشده‌اند**.
- اکشن فعلی: presetهای نمایشی؛ **سامانه combat/damage/grapple/weapon و اکشن‌گراف کامل نیست**.
- تست build/runtime در این اجرا: انجام نشده؛ فقط commit از GitHub تأیید شده است.
- بسته نصبی تولید شده: خیر.
- Windows 98–11 و هدف سخت‌افزاری 1GB: تأیید نشده؛ نیازمند build و آزمون واقعی.
- Human QA: در انتظار اجرای مالک/تستر روی دستگاه واقعی.

## مرز وضعیت‌ها

`DOCUMENTED`، `PROTOTYPED`، `MACHINE-TESTED`، `HUMAN-TESTED`، `ACCEPTED` و `RELEASED` وضعیت‌های جداگانه‌اند. وجود commit یا فایل، به‌تنهایی تست یا پذیرش محصول را ثابت نمی‌کند.
