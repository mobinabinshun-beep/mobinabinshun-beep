# مرزبندی رسمی مخزن — N.U Game Studio

> **شناسهٔ دامنه:** NUGS-BOUNDARY-2026-11-29-001  
> **حوزه:** فقط N.U Game و Game Studio و وابستگی‌های مستقیم و مستند آن  
> **وضعیت:** ثبت مرزبندی عملیاتی؛ تغییر نقش فقط با دستور صریح مالک  
> **مخزن:** `mobinabinshun-beep`

## 1. این مخزن چه نقشی دارد؟

**مخزن اصلی محصول و مرجع کد (Product Source)**

بر اساس پروتکل مصوب `REL-SINGLEPACK-001`، این مخزن source of truth کد و دارایی‌های توسعهٔ بازی/ابزارهای مشمول، تست‌های منبع، build و workflowهای توسعه و انتقال است.

یادداشت تطبیق: توضیح metadata فعلی GitHub این مخزن را به‌صورت کلی «اطلاع‌رسانی و کشف N.U» توصیف می‌کند؛ این توصیف با نقش Product Source در پروتکل مصوب کاملاً هم‌راستا نیست. این مرزبندی نقش فنی را بر اساس پروتکل مصوب ثبت می‌کند و metadata، موضوعات (topics)، Pages یا محتوای عمومی مخزن را در این عملیات تغییر نمی‌دهد. تعارض توصیف باید جداگانه بررسی شود.

## 2. مرز ممنوعه

این مخزن جایگزین Live-Pack اجرایی، دفتر QA، آرشیو، مرجع پروتکل یا مخزن انتشار عمومی Driver نیست. نسخهٔ runtime موازی یا snapshot آرشیوی را به‌عنوان source ایجاد نکنید.

## 3. نقشهٔ مخازن هم‌حوزه

- [Product Source — همین مخزن](https://github.com/mobinabinshun-beep/mobinabinshun-beep)
- [Live-Pack](https://github.com/mobinabinshun-beep/Live-Pack)
- [Archive](https://github.com/mobinabinshun-beep/N.U-Game-Studio-Archive)
- [QA Ledger](https://github.com/mobinabinshun-beep/Manual-Testing-and-Reporting-Log)
- [Documentation](https://github.com/mobinabinshun-beep/Documentation)
- [Protocols](https://github.com/mobinabinshun-beep/Repository-of-protocols-principles-norms-manifestos-and-rules-for-the-Game-N.U-Studio-project.)
- [Private Driver Packaging](https://github.com/mobinabinshun-beep/N.U-Driver-Private-Packaging)
- [General Driver Package](https://github.com/mobinabinshun-beep/NU-Driver-General-Package)

## 4. قواعد جداسازی بین مخازن

1. کد و دارایی توسعه در اینجا مرجع‌اند؛ Live-Pack تنها پک اجرایی زنده است.
2. Archive فقط snapshot/backup مجاز و provenance را نگه می‌دارد.
3. QA Ledger شواهد Machine QA و Human QA را با اتصال به SHA/run/URL نگه می‌دارد.
4. Documentation تاریخچه و روایت توسعه را نگه می‌دارد؛ Protocols مرجع متن و وضعیت تصویب قواعد است.
5. چرخهٔ Driver خصوصی به عمومی یک‌طرفه و gate-based است: Private Packaging → General Package.
6. هیچ مخزن، branch، فایل یا نقش تخصصی صرفاً برای ساده‌سازی حذف، ادغام، بازنشسته یا بازتعریف نمی‌شود.
7. تغییر مسئولیت مخزن یا افزودن مخزن جدید به شبکه نیازمند دستور صریح مالک و شواهد وابستگی است.

## 5. خارج از محدوده

ادارهٔ کل سازمان N.U، تولید محتوای عمومی/رسانه‌ای، Creative-Studio و مخازن مستقل یا نامرتبط خارج از این دامنه‌اند. حضور یک مخزن در حساب GitHub یا اشارهٔ تاریخی به آن، به‌تنهایی وابستگی به Game Studio ایجاد نمی‌کند.

## 6. اصل ادامهٔ کار

پیش از هر تغییر فنی، نقش همین مخزن و اسناد اختصاصی آن خوانده شود. اگر نقش، مالکیت یا وابستگی روشن نیست، وضعیت UNKNOWN ثبت و تغییر متوقف شود. این فایل مکمل README و پروتکل‌های موجود است و آن‌ها را جایگزین یا بازنویسی نمی‌کند.

---
ثبت در عملیات `NUGS-BOUNDARY-2026-11-29-001`. این فایل صرفاً مرزبندی و مسیریابی را تثبیت می‌کند؛ به‌تنهایی مجوز تغییر کد، انتشار، حذف، ادغام یا تغییر تنظیمات نیست.
