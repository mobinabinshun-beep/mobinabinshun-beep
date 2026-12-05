# N.U WorldCraft Studio — دفتر تصمیم و نقشه راه

- شناسه: `NUGS-WCS-DECISIONS-001`
- نسخه: 0.1.0
- وضعیت: PROPOSED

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

## نقشه راه

### P0 — Foundation
- اسناد، مدل پروژه، شناسه‌های feature و schema.
- audit هدفمند Pixel Art Studio و Launcher.
- قرارداد داده پروژه و asset registry.
- UI shell سه‌سطحی و localization.
- تست عملکرد baseline.

### P1 — First playable vertical slice
- ایجاد پروژه محلی.
- انتخاب Side/Isometric/Top Down.
- شخصیت نمونه و ویرایش پیکسلی.
- rig دوبعدی ساده.
- Idle، IdleLong، Walk، Jump، Sleep.
- زمین کوچک، خانه نمونه و درخت.
- Play/Stop و تعامل.
- ذخیره و بازگشایی.

### P2 — Authoring expansion
- Creator timeline و state graph.
- اکشن‌های ترکیبی.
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

## وضعیت شواهد

- سند محصول ثبت شده: بله، روی شاخه feature.
- کد محصول WorldCraft پیاده‌سازی شده: خیر.
- ابزارهای موجود بررسی اولیه شده‌اند: بله، فقط README/AGENTS و فایل‌های مرتبط اولیه.
- تست build/runtime انجام شده: خیر.
- بسته نصبی تولید شده: خیر.
- Human QA: انجام نشده.
