# خط عملیات مستقل اورژانسی N.U Studio

وضعیت: **ACTIVE OPERATING LANE DESIGN — مستقل از Main و non-canonical؛ Web Demo آنلاین هنوز پیاده‌سازی نشده است**

## هدف
این مسیر برای تداوم کار در شرایط اضطراری فعلی ساخته شده است: وقتی خط اصلی، دسترسی‌ها، زیرساخت یا چرخهٔ عادی انتشار دچار مانع است، تیم بتواند پرونده‌ها، تصمیم‌ها، بسته‌ها و گزارش‌های اضطراری را مستقل ثبت و پیگیری کند.

## مرز استقلال
- شناسه‌ها، پرونده‌ها، ledger، گزارش‌ها، تصمیم‌ها و سوابق این مسیر فقط در فضای `emergency/` نگهداری می‌شوند.
- پیشوند شناسه‌ها: `NU-EMG-`؛ شناسهٔ هر پرونده پس از تخصیص هرگز reuse نمی‌شود.
- هیچ فایل یا ledger این مسیر، دادهٔ Main را overwrite نمی‌کند.
- baseline کد می‌تواند از یک Product source SHA مشخص و مشترک آغاز شود؛ اما هر Emergency build باید manifest، run، artifact، hash، محدودیت‌ها و سوابق خودش را داشته باشد.
- خروجی Emergency، non-canonical و demo-only است؛ این مسیر مجوز تغییر Live-Pack canonical یا دور زدن Human QA/Owner Approval خط اصلی را ندارد.
- بازگشت از Emergency به Main فقط با change set، provenance، diff، machine revalidation و پذیرش gateهای Main ممکن است.

## گردش‌کار پرونده و شواهد
1. ثبت رخداد در `records/EMERGENCY-OPERATIONS-LEDGER.json` و تخصیص شناسهٔ یکتا.
2. ثبت وضعیت دسترسی/مانع، زمان UTC، مسئول، baseline source SHA و دامنهٔ اثر.
3. ثبت درخواست/تغییر به‌صورت پروندهٔ مستقل؛ فایل‌های ورودی و خروجی هر پرونده در همان پوشهٔ پرونده نگهداری شوند.
4. snapshot قبل از تغییر و manifest/hash برای هر بسته ثبت شود.
5. اجرای pipeline اورژانسی و اتصال run ID و artifact ID واقعی به همان پرونده.
6. اجرای رزمایش انسانی روی دستگاه واقعی و ثبت شواهد؛ بدون شواهد، وضعیت NOT RUN باقی می‌ماند.
7. درگاه نمایش Emergency فقط به صفحهٔ اختصاصی Emergency اشاره می‌کند؛ رفت‌وبرگشت به Main باید واضح باشد و هویت build در هر دو صفحه جدا بماند.
8. پس از رفع وضعیت اضطراری، تصمیم بازگشت/ادغام ثبت و پرونده بسته می‌شود؛ سوابق Emergency حذف یا به Main منتقل نمی‌شوند.

## وضعیت‌های مجاز پرونده
`OPEN → TRIAGED → BASELINED → IN_PROGRESS → PACKAGED → MACHINE_VERIFIED → HUMAN_DRILL_PENDING → HUMAN_DRILL_PASSED / HUMAN_DRILL_FAILED → OWNER_REVIEW → CLOSED`

هر گذار باید زمان، عامل، مدرک و توضیح داشته باشد. `MACHINE_VERIFIED` به معنی تست انسانی موفق نیست.

## پیوندهای عملیاتی
- Workflow بسته‌بندی Emergency: `.github/workflows/nu-studio-emergency-preview.yml`
- Manifest template: `products/nu-studio/EMERGENCY-PREVIEW-MANIFEST.template.json`
- رزمایش انسانی: `products/nu-studio/EMERGENCY-HUMAN-DRILL-fa.md`
- صفحهٔ نمایشی اختصاصی در PR #264: `demo-emergency.html`

## شروع این خط
این سند فقط قرارداد و فضای مستقل ثبت را ایجاد می‌کند. پروندهٔ واقعی فقط با رخداد/درخواست مشخص باز می‌شود؛ از ساخت دادهٔ ساختگی یا ادعای انجام رزمایش خودداری شود.


## اصلاحیهٔ مالک — تعریف خط دو به‌عنوان Emergency Online Demo

خط دو صرفاً pipeline ساخت ZIP نیست؛ هدف آن ارائهٔ نسخهٔ آنلاین، مرورگرمحور و قابل‌تعامل از خروجی خط یک است تا مالک بتواند قابلیت را بدون نصب بستهٔ ویندوز مشاهده و تجربه کند.

### جریان قطعی
- خط یک: Development / ChatGPT Engineering؛ تبدیل گزارش و خواسته به کد، مستندات و قابلیت.
- خط دو: Emergency Online Demo؛ اجرای نسخهٔ وب در محیط مستقل و non-canonical، همراه با شناسهٔ build و source SHA.
- خط سه: Main؛ دریافت نسخهٔ منتخب و ادامه تا Live-Pack canonical.

مسیر پیش‌فرض خط یک به خط دو است. پس از تجربهٔ نسخهٔ آنلاین، مالک/نمایندهٔ مجاز می‌تواند خروجی را در Emergency نگه دارد یا همان SHA را به Main تحویل دهد.

### ممیزی‌ها
ممیزی‌ها و کنترل‌ها در خطوط یک و دو به‌صورت خودکار و موازی اجرا و ثبت می‌شوند؛ وضعیت ممیزی و یافته‌های غیرحیاتی نباید جلوی توسعه یا انتشار candidate در Emergency Demo را بگیرند. نقص واقعی فقط همان قابلیت را محدود می‌کند و کارهای مستقل ادامه می‌یابند. عدم اجرای ممیزی PASS نیست.

### وضعیت فعلی implementation
Workflow فعلی nu-studio-emergency-preview.yml فقط بستهٔ ZIP و Emergency envelope را تولید و upload می‌کند. صفحهٔ demo-emergency.html نیز فقط ZIP را ارائه می‌دهد و برنامهٔ Windows را در مرورگر اجرا نمی‌کند. بنابراین Emergency Online Demo هنوز پیاده‌سازی/تأیید نشده است؛ بستهٔ قبلی فقط Emergency package قابل‌دریافت است و نباید به‌عنوان تجربهٔ آنلاین معرفی شود.

### معیار تکمیل خط دو
- یک URL آنلاین مستقل برای Emergency Demo؛
- اجرای قابلیت اصلی در مرورگر و امکان تعامل واقعی؛
- دادهٔ آزمایشی مستقل و non-canonical؛
- نمایش Emergency label، source SHA و build identity؛
- smoke test ماشینی مرورگر و ثبت شواهد؛
- ادامهٔ خودکار کار و ممیزی‌های موازی بدون انتظار برای audit review.


## اصلاح نهایی مالک — Emergency به‌عنوان خط عملیاتی دستی کامل (2026-12-01)

Emergency فقط ZIP pipeline یا Web Demo نیست. این خط همان چرخهٔ مهندسی Main را به‌صورت دستی و مستقل اجرا می‌کند:
1. intake و ثبت پرونده/شناسه؛
2. خواندن baseline، فایل‌ها، کدها و مستندات مرتبط؛
3. تبدیل گزارش انسانی به نیازمندی/عملیات/کد؛
4. جابه‌جایی و اعمال دستی تغییرات در workspace/branch اضطراری؛
5. اجرای بررسی و تست‌های در دسترس، ثبت محدودیت‌ها و شواهد؛
6. ساخت نسخهٔ Emergency Live، manifest، backup و امکان restore؛
7. دریافت گزارش تسترها روی همان نسخه و اعمال اصلاحات روی همان نسخه یا successor؛
8. نگهداری history و ساخت change-set قابل‌مقایسه برای تحویل آینده به Main.

**استقلال:** خط دو برای این چرخه به GitHub Actions، CI، workflow، token، GitHub App یا API automation وابسته نیست. کمبود credential خط Main نباید عملیات دستی Emergency را متوقف کند.

**مرز:** Emergency نسخهٔ عملیاتی موقت و non-canonical است؛ حق overwrite کردن Main/Live-Pack اصلی را ندارد. انتقال به Main با provenance، diff، reports، tests و backup reference انجام می‌شود و گیت‌های سخت Main در خط سه اعمال می‌شوند. Web Demo/صفحهٔ ZIP صرفاً ابزار ارائه‌اند و تعریف خط دو نیست.

## ابزارهای اجرایی خط دو
- [راهنمای عملیات دستی کامل Emergency](./MANUAL-OPERATIONS-RUNBOOK-fa.md)
- [قالب پروندهٔ عملیات](./records/EMERGENCY-CASE.template.md)
- [قالب گزارش تستر انسانی](./records/HUMAN-REPORT.template.md)
- [Ledger پرونده‌ها](./records/EMERGENCY-OPERATIONS-LEDGER.json)
