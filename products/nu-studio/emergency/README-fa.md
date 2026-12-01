# خط عملیات مستقل اورژانسی N.U Studio

وضعیت: **PROPOSED / DRAFT — مستقل از Main، غیر canonical، بدون مجوز انتشار**

## هدف
این مسیر برای تداوم کار در شرایط اضطراری فعلی ساخته شده است: وقتی خط اصلی، دسترسی‌ها، زیرساخت یا چرخهٔ عادی انتشار دچار مانع است، تیم بتواند پرونده‌ها، تصمیم‌ها، بسته‌ها و گزارش‌های اضطراری را مستقل ثبت و پیگیری کند.

## مرز استقلال
- شناسه‌ها، پرونده‌ها، ledger، گزارش‌ها، تصمیم‌ها و سوابق این مسیر فقط در فضای `emergency/` نگهداری می‌شوند.
- پیشوند شناسه‌ها: `NU-EMG-`؛ شناسهٔ هر پرونده پس از تخصیص هرگز reuse نمی‌شود.
- هیچ فایل یا ledger این مسیر، دادهٔ Main را overwrite نمی‌کند.
- baseline کد می‌تواند از یک Product source SHA مشخص و مشترک آغاز شود؛ اما هر Emergency build باید manifest، run، artifact، hash، محدودیت‌ها و سوابق خودش را داشته باشد.
- خروجی Emergency، non-canonical و demo-only است؛ این مسیر مجوز تغییر Live-Pack canonical یا دور زدن Human QA/Owner Approval خط اصلی را ندارد.
- بازگشت از Emergency به Main فقط با change set، provenance، diff، machine revalidation و پذیرش gateهای Main ممکن است.

## گردش‌کار دستی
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
