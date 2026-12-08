# NUGS Demo Hub — قرارداد دو مسیر محصول Main و Emergency

- شناسه: NUGS-DEMO-HUB-DUAL-PRODUCT-PATH-CONTRACT-001
- تاریخ: 2026-12-08
- وضعیت: Owner-directed design correction؛ implementation pending
- مخزن میزبان: mobinabinshun-beep/mobinabinshun-beep

## 1) نقش Demo Hub

Demo Hub مقصد عمومی یگانه و حامل URL، رابط و فضای نمایش است. منبع حقیقت محتوای محصول نیست:
- Main source: mobinabinshun-beep/Live-Pack
- Emergency source: mobinabinshun-beep/Emergency-Live-Pack

محتوای هر مسیر باید از مخزن محصول خودش با commit SHA و manifest دقیق خوانده شود. کپی‌کردن دستی بدون provenance یا یکی‌کردن دو محصول ممنوع است.

## 2) دو مسیر مستقل روی یک سایت

سایت عمومی واحد باید دو سوژه/مسیر جدا و برچسب‌خورده برای تسترها نمایش دهد:
1. Main Live-Pack — خروجی canonical خط سه
2. Emergency-Live-Pack — محصول مستقل خروجی خط دو

این دو مسیر از نظر product identity، build/SHA، داده، namespace، گزارش QA و وضعیت پذیرش مستقل‌اند. نمایش Emergency در Hub به معنی Main شدن، جایگزینی، merge یا promotion به Live-Pack نیست.

## 3) مرز سه خط تولید

- L1 نیاز، مشخصات، طرح و candidate پیش‌نیاز تولید می‌کند؛ خروجی L1 Live-Pack نهایی نیست.
- L2 از ورودی انسانی و/یا candidate L1 محصول قابل اجرا و آزمون Emergency-Live-Pack می‌سازد. خط دو حق write مستقیم به Live-Pack ندارد.
- L3 روی SHA دقیق gateهای سخت‌گیرانه، backup/restore، regression و rollback را اجرا می‌کند و تنها مسیر مجاز برای promotion به Live-Pack canonical است.

## 4) ممنوعیت deployment دوم

- هیچ GitHub Pages یا deployment مستقل برای Emergency ساخته یا فعال نشود.
- Main و Emergency فقط از همان Demo Hub و همان public site address نمایش داده شوند.
- workflowهای host و deployment در Demo Hub باقی می‌مانند؛ منطق اجرایی مشترک باید در N.U_G_S_Tools باشد.
- workflow Live-Pack در حال حاضر validation-only است؛ workflow Emergency نیز no-op safety guard است. هیچ‌یک مقصد انتشار مستقل نیستند.

## 5) وضعیت مشاهده‌شده در شاخهٔ پیش‌فرض

- Demo Hub root README قبلاً Emergency را temporary candidate و غیرقابل‌انتخاب از demo معرفی می‌کرد؛ این عبارت با اصلاحیهٔ مالک 2026-12-08 جایگزین شد.
- در commit بررسی‌شده، nu-launcher.js با blob SHA 21617ef2c2577d3a21aa7f3bdf9e46cedc743a8a هیچ reference به Emergency نداشت.
- در tree شاخهٔ پیش‌فرض Hub هیچ route یا asset با نام Emergency دیده نشد؛ تنها سند handoff شامل واژهٔ Emergency بود.
- بنابراین دو مسیر هنوز در HTML/JS/route/manifest Hub پیاده‌سازی نشده‌اند. این سند به‌تنهایی مسیر را deploy نمی‌کند.
- promotion workflow موجود، Main Live-Pack را با permissions بالاتر از read-only ارتقا می‌دهد؛ این PR هیچ‌یک از workflowها یا مجوزهای آن را تغییر نمی‌دهد.

## 6) گیت‌های لازم برای پیاده‌سازی

1. تعریف route identity برای هر دو محصول در Hub، بدون ساختن Pages دوم.
2. manifest و allow-list مستقل برای Emergency؛ هیچ reuse خودکار از Main allow-list بدون بازبینی.
3. exact commit SHA، provenance و content hash برای هر دو منبع.
4. CSP/origin، asset limits، product namespace و جلوگیری از cross-product data leakage.
5. backup pre/post، restore test و rollback برای تغییرات Hub.
6. regression و browser smoke test جداگانه برای Main و Emergency.
7. نشان‌دادن وضعیت Machine QA، Human QA و Owner Acceptance به‌صورت مستقل برای هر محصول.
8. مسیر Emergency نباید هیچ write به Live-Pack انجام دهد؛ هر promotion فقط از L3 gate.

## 7) پیش‌نیاز انسانی

metadata مخازن Live-Pack و Emergency-Live-Pack هر دو has_pages=true است. workflowهای فعلی deployment انجام نمی‌دهند، اما مالک/ادمین باید Settings → Pages هر دو مخزن را بررسی و در صورت فعال بودن خاموش کند. مقصد عمومی یگانه Demo Hub است. اتصال فعلی امکان تغییر Pages settings را ندارد.

## 8) وضعیت این PR

Documentation-only:
- README هویت Emergency را مطابق اصلاحیهٔ مالک به‌روزرسانی می‌کند.
- این قرارداد gap فعلی دو route را ثبت می‌کند.
- هیچ index.html، JS، CSS، workflow، permission، secret، Pages setting، Live-Pack یا Emergency-Live-Pack تغییر نکرده است.
