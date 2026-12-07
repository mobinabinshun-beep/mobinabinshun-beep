# قرارداد میزبان Demo Hub برای دو محصول NUGS

- اصلاحیه: NUGS-3LINE-SEMANTICS-CORRECTION-2026-12-08-001
- وضعیت: DESIGN CONTRACT / RUNTIME IMPLEMENTATION NOT YET AUTHORIZED BY THIS FILE

## نقش میزبان
این مخزن میزبان آدرس، رابط نمایش و تحویل Demo Hub عمومی است؛ منبع حقیقت محتوای runtime محصولات نیست. منبع و provenance هر محصول باید به مخزن و artifact همان محصول متصل باشد.

## دو سوژهٔ تست
1. Main Live-Pack: خروجی خط سه، تنها Main canonical و تنها اسلات اصلی Live-Pack.
2. Emergency-Live-Pack: محصول قابل اجرا و تست خروجی خط دو، با مسیر/سوژهٔ مستقل و برچسب Emergency برای تسترها.

هر دو در همان Demo Hub عمومی و همان آدرس اصلی ارائه می‌شوند؛ Emergency Pages مستقل یا deployment دوم ایجاد نمی‌شود. نمایش Emergency به معنی merge، promotion یا پذیرش Main نیست.

## امنیت و تحویل
- Emergency artifact قبل از نمایش عمومی باید allowlist، sanitization، secret scan، privacy scan، manifest/provenance validation و تست‌های لازم را بگذراند.
- گزارش‌های خصوصی tester، save بازیکن، token، secret، دادهٔ مدیریتی و جزئیات حساس زیرساختی هرگز وارد artifact یا UI نمی‌شوند.
- Main و Emergency از نظر route، artifact SHA، manifest، storage namespace و وضعیت QA مخلوط نمی‌شوند.
- انتشار هر دو سوژه باید از workflow کنترل‌شدهٔ همین Demo Hub انجام شود؛ Emergency repository نباید Pages مستقل deploy کند.
- شکست هر gate باید deployment همان candidate را متوقف کند.

## قفل اجرا
این سند قرارداد هدف است و به‌تنهایی مجوز تغییر runtime، Pages settings، workflow permissions، secrets، deployment یا live demo نیست. پیش از هر runtime write باید snapshot/recovery point دقیق دموی فعلی طبق پروتکل مادر تهیه و verify شود. هر implementation باید در branch/PR جداگانه، با machine test و run evidence اثبات شود.

مرجع معماری: https://github.com/mobinabinshun-beep/Repository/blob/main/Operations/2026-12-08/NUGS-THREE-LINE-PRODUCTION-OWNER-CLARIFICATION-001-fa.md
