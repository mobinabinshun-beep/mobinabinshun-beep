# سیاست واحد پک و دمو عمومی N.U

**تصمیم مالک محصول — 2026-12-14**

- تنها Runtime فعال و تنها مرجع کد: `mobinabinshun-beep/Live-Pack@main`.
- تنها URL دمو عمومی: `https://mobinabinshun-beep.github.io/mobinabinshun-beep/`.
- تنها جایگاه دوم مجاز: Emergency موقت و غیرفعال؛ تا آماده‌شدن مسیر واقعی Human QA هیچ توسعه، Pages، لینک عمومی، iframe یا Pack Switcher برای آن مجاز نیست.
- هیچ dual-pack deployment یا نمایش دو نسخه در Home مجاز نیست.
- قابلیت‌های موازی فقط پس از audit و تست مقصد، انتخابی به Main منتقل می‌شوند. snapshotهای قدیمی، namespaceهای اضطراری و کدهای متعارض نباید کورکورانه روی Main نوشته شوند.
- شاخه‌ها و PRهای موازی باید با ثبت commit، تفاوت‌ها، شواهد QA و تصمیم پارک/آرشیو شوند؛ شاخهٔ توسعهٔ جدید نسازید.
- انتشار عمومی باید با workflow تک‌پکی `deploy-live-pack-pages.yml` و pin کردن SHA دقیق Live-Pack انجام شود.
- Machine QA، Human QA و Owner Product Approval مستقل‌اند. Human QA فقط وقتی درخواست می‌شود که شناسهٔ Runtime عمومی دقیقاً با artifact Main منتشرشده هم‌تراز باشد.
- Build ID و Pack SHA فقط از artifact واقعی ساخته‌شده/منتشرشده استخراج می‌شوند؛ مقدار آن‌ها دستی و نمایشی تغییر نمی‌کند.

## وضعیت جاری — 2026-12-14

- تنها Runtime اجرایی: `mobinabinshun-beep/Live-Pack@main` با commit دقیق `02916de4e45f9b43cf1d16e65073888ba2e4ff59`.
- نسخهٔ پک: `0.5.8-gen1-random-mini-games`؛ تعداد فایل‌های runtime مجاز برای انتشار: 67.
- Machine QA همان commit: PASS در run `49186206422`؛ push validation نیز PASS در run `49186206416`.
- Human QA و Owner Product Approval همچنان PENDING هستند؛ این انتشار فقط QA demo است، نه Production.
- Runtime عمومیِ قبلی هنوز روی commit `4d1b7efa987039129e1361893f1618b605af7a36` ثبت شده بود؛ انتشار دقیق commit جدید باید با همین تغییر سند انجام شود و سپس `build-info.json` سرو‌شده دوباره خوانده شود.
- Emergency main اکنون commit آرشیوی `9e42ba8c946a632c91dfcb73968348b73d8cc9bb` است: فقط `.nojekyll` در working tree، ده ref همگی روی یک SHA، صفر PR باز. تنظیم Pages هنوز `ENABLED_UNVERIFIED` است؛ ابزار فعلی امکان خاموش‌کردن تنظیم Repository/Pages را نداد، پس حذف قطعی URL قدیمی ادعا نمی‌شود.
- از تجربه‌های منحصربه‌فرد Emergency، چهار mini-game مستقل (F1، Tank، Blocks، Pong) به Live-Pack منتقل شدند؛ امتیازها فقط در localStorage با کلید مستقل ذخیره می‌شوند و به Wallet مشترک دست نمی‌زنند. سایر فایل‌های Emergency که صرفاً wrapper/QA/اسکریپت اضطراری بودند به آرشیو سپرده شدند و به Runtime اضافه نشدند.

## اجرای انتشار تک‌پکی

- workflow انتشار دوپکی بازنشسته و بدون مجوز Pages است.
- workflow `.github/workflows/deploy-live-pack-pages.yml` تنها مسیر انتشار عمومی است.
- به‌روزرسانی این سند، اجرای یک‌بارهٔ workflow تک‌پکی را فعال می‌کند تا Main فعلی به ریشهٔ URL عمومی منتقل شود.
- workflow ابتدا SHA دقیق `Live-Pack@main` را pin می‌کند، Publication Guard و dependency checks را اجرا می‌کند، سپس در artifact عمومی `buildId`، `packSha` و `packCommit` را از همان SHA واقعی تولید می‌کند.
- مسیر عمومی فقط فایل‌های مجاز Live-Pack را در ریشه منتشر می‌کند؛ هیچ `/main/`، `/emergency/`، Gate یا Pack Switcher ساخته نمی‌شود.
- پس از deploy، workflow خود صفحه و `build-info.json` سرو‌شده را می‌خواند و برابری Build ID و Pack SHA را با commit واقعی بررسی می‌کند.

- 2026-12-14 follow-up: single-pack workflow contract tests were migrated away from the retired dual-pack builder; the old dual browser gate is disabled. The public deployment will run again after this policy update and must report the exact Main SHA in its published identity.
