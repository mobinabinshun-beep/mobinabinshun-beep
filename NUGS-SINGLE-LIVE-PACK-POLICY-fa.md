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

## وضعیت در زمان ثبت
Live-Pack main = `4de7f2147d39d3eb273fa84c319baf1e6bb56d6c`.
Runtime identity گزارش‌شده از سوی مالک = `5f735f1cc65be4a6eb11d0a3be54b6d586f7f3b5`؛ عدم تطابق باید با build واقعی و انتشار تک‌پکی رفع شود.
Emergency main = `13d7e2fff4f72b3796c97733a92ba1659d4101f1`؛ 83 فایل، 10 branch refs، چهار PR باز؛ Human QA و Owner approval هر دو PENDING.

## اجرای انتشار تک‌پکی

- workflow انتشار دوپکی بازنشسته و بدون مجوز Pages است.
- workflow `.github/workflows/deploy-live-pack-pages.yml` تنها مسیر انتشار عمومی است.
- به‌روزرسانی این سند، اجرای یک‌بارهٔ workflow تک‌پکی را فعال می‌کند تا Main فعلی به ریشهٔ URL عمومی منتقل شود.
- workflow ابتدا SHA دقیق `Live-Pack@main` را pin می‌کند، Publication Guard و dependency checks را اجرا می‌کند، سپس در artifact عمومی `buildId`، `packSha` و `packCommit` را از همان SHA واقعی تولید می‌کند.
- مسیر عمومی فقط فایل‌های مجاز Live-Pack را در ریشه منتشر می‌کند؛ هیچ `/main/`، `/emergency/`، Gate یا Pack Switcher ساخته نمی‌شود.
- پس از deploy، workflow خود صفحه و `build-info.json` سرو‌شده را می‌خواند و برابری Build ID و Pack SHA را با commit واقعی بررسی می‌کند.

- 2026-12-14 follow-up: single-pack workflow contract tests were migrated away from the retired dual-pack builder; the old dual browser gate is disabled. The public deployment will run again after this policy update and must report the exact Main SHA in its published identity.
