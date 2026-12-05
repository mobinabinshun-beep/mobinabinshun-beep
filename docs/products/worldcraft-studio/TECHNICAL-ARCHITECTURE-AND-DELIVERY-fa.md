# N.U WorldCraft Studio — معماری فنی و تحویل

- شناسه: `NUGS-WCS-ARCH-001`
- نسخه: 0.1.0
- وضعیت: PROPOSED
- وابستگی: `NUGS-WCS-001`

## 1. اصل تصمیم معماری

پیش از ساخت هر ابزار جدید، ترتیب اجباری بررسی:
**Reuse → Extend → Refactor → Integrate → New**.

موجودی اولیه قابل مشاهده در مخزن محصول:
- `pixel-art-studio.html`
- `nu-pixel-art-studio.js`
- `nu-svg-vectorizer.js`
- `nu-graphics-analysis.js`
- `nu-raster-import.js`
- `nu-studio-layout.js`
- `launcher.html`
- `nu-engine.js`
- `NU-GENERATION-1-MANIFEST.json`

این موجودی فقط وجود فایل‌ها را اثبات می‌کند؛ کیفیت API، تست، reuse-safety و سازگاری کامل هنوز باید در مرحله فنی بررسی شود. کلاس‌ها و storage keyهای محصول فعلی نباید بدون قرارداد جدید بازنویسی شوند.

## 2. معماری لایه‌ای پیشنهادی

- **App Shell:** پنجره، منو، localization، workspace layout.
- **Project Service:** ایجاد/بازکردن/ذخیره/نسخه‌بندی پروژه.
- **Asset Registry:** شناسه و metadata دارایی‌ها.
- **Authoring Tools:** pixel/vector, character, rig, animation, audio, building, terrain.
- **World Model:** مختصات، chunk، tile, scene, layers.
- **Runtime:** input, camera, update loop, render, physics/collision.
- **Simulation:** NPC, AI, economy, combat, time.
- **Learning Director:** lesson graph و focus overlays.
- **Package/Mod Service:** manifest، validation، permissions و import/export.
- **Diagnostics/QA:** profiling، crash logs بدون داده حساس و test harness.

ماژول‌ها از قراردادهای نسخه‌دار استفاده می‌کنند. Editor و Runtime داده‌های مشترک را می‌خوانند؛ runtime نباید وابسته به UI ویرایشگر باشد.

## 3. داده و پروژه

پروژه یک بسته قابل انتقال با:
- project manifest
- schema version
- world data
- asset references/content
- character/rig/animation/audio
- NPC/AI/economy rules
- tutorial progress
- save slots/history
- mod dependency lockfile
خواهد بود.

مسیر ذخیره کاربر از محل نصب برنامه جداست. حذف برنامه نباید پروژه یا سیوها را حذف کند. Import ابتدا validate و سپس در محل انتخابی کاربر استخراج شود. Backup/restore باید hash و گزارش نتیجه داشته باشد.

## 4. World streaming و Loop

- مختصات منطقی مستقل از مختصات نمایش/دوربین.
- chunkهای پایدار و قابل serialize.
- فعال‌سازی شبیه‌سازی کامل در اطراف بازیکن.
- شبیه‌سازی سبک یا event-based برای نواحی دور.
- asset cache و render cache از world save جدا.
- unload فقط منابع موقت را آزاد کند؛ world state ابتدا persist شود.
- قواعد تبدیل جهت Loop با جدول تبدیل و property-based tests تعریف شود.

## 5. Performance profiles

هدف 1GB RAM / یک هسته CPU / گرافیک اقتصادی یک هدف تحقیق است، نه تضمین.
پروفایل‌ها:
- Legacy Safe: حداقل امکانات، 2D و نرخ فریم محدود.
- Low: atlas، sprite batching، کاهش افکت و شبیه‌سازی.
- Balanced.
- High/Advanced.

اندازه‌گیری باید شامل cold start، idle RAM، peak RAM، CPU main-thread، frame time، asset load و save time باشد. سخت‌افزار واقعی و سیستم‌عامل دقیق ثبت شود. Browser hints یا شمار هسته‌ها معیار قطعی توان دستگاه نیستند.

Windows 98 تا Windows 11 را نمی‌توان یک target واحد فرض کرد. نسخه‌های قدیمی ممکن است به API، compiler، runtime و درایور جداگانه نیاز داشته باشند. هر ادعای پشتیبانی فقط پس از build و test روی محیط مشخص مجاز است.

## 6. امنیت و مادسازی

- فرمت ماد declarative و نسخه‌دار.
- permission manifest برای فایل، شبکه و APIهای حساس.
- sandbox اجرای script.
- import با اعتبارسنجی مسیر و اندازه.
- رد archive path traversal و فایل اجرایی ناشناس.
- امضای بسته‌های رسمی در آینده؛ هش برای یکپارچگی، نه اثبات اعتماد.
- mod load order و dependency graph مشخص.
- امکان disable/uninstall ماد بدون حذف پروژه/سیو.

## 7. بسته‌بندی

تحویل هدف نهایی:
- نصب‌کننده و حذف‌کننده.
- حالت portable.
- مسیر داده کاربر جدا از مسیر نصب.
- offline-first.
- manifest و checksum.
- تشخیص نسخه سیستم و معماری.
- log نصب/حذف و rollback.
- حفظ پروژه و سیو در uninstall با انتخاب روشن کاربر.

در فاز فعلی، هیچ نصب‌کننده‌ای برای Windows 98 تا 11 ساخته یا تأیید نشده است.

## 8. مراحل تحویل

1. Documentation baseline و traceability.
2. Vertical Slice محلی با scene کوچک و سه نمای پایه.
3. Character + rig + idle/walk/jump.
4. house/terrain/object authoring.
5. save/load/export/import.
6. NPC/economy/combat.
7. mod/package pipeline.
8. OS/hardware matrix و installer.
9. machine QA، backup، demo candidate و human acceptance طبق پروتکل.

## 9. معیار تحویل هر تغییر

- شناسه Change/Feature.
- فایل‌های تغییرکرده و scope خارج از تغییر.
- baseline SHA و parent.
- تست‌های اجراشده و نتیجه واقعی.
- backup و read-back.
- build/deploy identity اگر runtime منتشر شود.
- گزارش human QA جداگانه.
- مستندات و manifest به‌روز.
