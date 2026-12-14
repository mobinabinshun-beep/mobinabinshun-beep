# گزارش نهایی یکپارچه‌سازی و انتشار Main Live-Pack

تاریخ: 2026-12-14

## نتیجهٔ انتشار

این گزارش مرجع نهایی وضعیت انتشار است. فقط Main Live-Pack فعال و عمومی است.

- مخزن مرجع Runtime: `mobinabinshun-beep/Live-Pack`
- شاخه: `main`
- نسخه: `0.5.8-gen1-random-mini-games`
- SHA دقیق Runtime: `418aa15a602d36c212ab077795f15e4e5cc076a6`
- تعداد فایل‌های منتشرشده: 67
- URL یگانهٔ عمومی: https://mobinabinshun-beep.github.io/mobinabinshun-beep/

### شواهد هم‌SHA

| کنترل | نتیجه | اجرا |
|---|---|---|
| Live-Pack push validation | PASS | [49189195318](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49189195318) |
| N.U foundation tests + browser smoke | PASS | [49189195322](https://github.com/mobinabinshun-beep/Live-Pack/actions/runs/49189195322) |
| انتشار Pages و read-back شناسهٔ عمومی | SUCCESS | [49189273750](https://github.com/mobinabinshun-beep/mobinabinshun-beep/actions/runs/49189273750) |

Workflow انتشار فقط Main را دریافت کرد، Publication Guard را روی allowlist 67 فایلی اجرا کرد، artifact ساخت و در همان اجرای انتشار، صفحه و `build-info.json` سرو‌شده را خواند. برابری تمام شناسه‌های زیر با SHA دقیق Main تأیید شد:

- `buildId`
- `packSha`
- `packCommit`
- `runtimeCommit`
- `runtimeMachineQa.commit`

Machine QA عمومی: **PASS**، با دو run هم‌SHA بالا. Human QA و Owner Product Approval همچنان **PENDING** هستند؛ این نسخه دمو عمومی QA است، نه Production.

## شناسنامهٔ قابل مشاهده در Launcher

- بخش Launcher → Identities → Current runtime اکنون مستقیماً از `build-info.json` عمومی استفاده می‌کند.
- اگر Build ID، Pack SHA، Pack Commit و Runtime Commit برابر نباشند یا Machine QA موفق روی همان SHA موجود نباشد، کارت Runtime وضعیت RUNNING نشان نمی‌دهد.
- کارت Runtime نسخه، Build SHA، Pack SHA، وضعیت Machine QA، هر دو شناسهٔ اجرای QA و لینک گزارش‌ها را نمایش می‌دهد.
- کاندیدهای تاریخی از فهرست Runtime حذف و آرشیو شدند؛ UI هیچ candidate runtime موازی یا قابل‌انتخابی نشان نمی‌دهد.
- رکوردهای قدیمی در `Live-Pack/archive/candidate-identities/2026-12-14.json` نگهداری می‌شوند. هویت مستقل قدیمی Launcher بازنشسته شد، چون قابلیت آن اکنون در Main ادغام شده است. Fading + Color-Mixing Brush بدون Human QA و بدون promotion پارک شده است.

## ادغام Emergency و وضعیت آرشیو

- چهار بازی مستقل F1، Tank، Blocks و Pong از Emergency به `Live-Pack/random-games.html` منتقل شدند.
- امتیازها در `localStorage` مستقل با کلید `nu-random-games-v1` ذخیره می‌شوند؛ Wallet مشترک را تغییر نمی‌دهند.
- wrapperها، validatorها و workflowهای اضطراری به Runtime عمومی منتقل نشدند؛ سوابق در `Live-Pack/archive/emergency-l2/` حفظ شدند.
- Emergency main روی commit خالی `39cc114fb774ebf7c1c550bfbdd791cb41876047` است؛ درخت Git صفر فایل، هر 10 ref روی همان SHA و PR باز صفر است.
- محدودیت باقیمانده: GitHub Pages metadata برای Emergency هنوز ENABLED_UNVERIFIED است. دسترسی/ابزار متصل امکان خاموش‌کردن تنظیم Repository Pages یا آرشیوکردن metadata مخزن را فراهم نکرد؛ بنابراین خاموشی قطعی URL اضطراری ادعا نمی‌شود.

## قاعدهٔ حاکم

1. فقط دو جایگاه مجاز: Main Live-Pack و Emergency موقت.
2. فقط Main Live-Pack فعال و عمومی است؛ Emergency خالی و پارک‌شده است.
3. پک سوم، Runtime دوم، dual-pack deployment، candidate runtime عمومی، Pack Switcher یا شاخهٔ توسعهٔ موازی ممنوع است.
4. workflow دوپکی با شرط `if: false` غیرفعال است؛ workflow انتقال Product-to-Live بازنشسته است. تنها مسیر انتشار عمومی `deploy-live-pack-pages.yml` است.
5. شاخه‌های تاریخی و اسناد برای بازیابی حفظ می‌شوند؛ آن‌ها مقصد اجرا یا انتشار نیستند.
6. Human QA فقط روی همین URL و همین شناسنامهٔ هم‌SHA انجام می‌شود. Machine PASS جایگزین Human QA نیست.

## موارد باز و صریح

- Human QA: PENDING.
- Owner Product Approval: PENDING.
- خاموش‌سازی Repository Pages در Emergency: نیازمند دسترسی مدیریتی خارج از ابزار فعلی.
- انتقال خصوصی baseline به مخزن Archive: artifact در run `49187316838` ثبت شد، اما push خصوصی به‌علت نبود `NUGS_ARCHIVE_TOKEN` انجام نشد. این مورد به‌عنوان وابستگی باز ثبت می‌شود، نه آرشیو خصوصی موفق.


## کنترل نهایی refs و صف PR

- Live-Pack: هر 31 ref، از جمله `main` و تمام refهای تاریخی/QA، اکنون دقیقاً به SHA منتشرشده `418aa15a602d36c212ab077795f15e4e5cc076a6` اشاره می‌کنند؛ هیچ شاخهٔ واگرا یا نسخهٔ کد موازی در مخزن Runtime باقی نمانده است.
- Emergency: هر 10 ref به commit خالی `39cc114fb774ebf7c1c550bfbdd791cb41876047` اشاره می‌کنند.
- تعداد PR باز در هر سه مخزن Live-Pack، Emergency-Live-Pack و Product: صفر.
- شاخه‌های تاریخی Product، سابقهٔ منبع/اتوماسیون هستند و مقصد Runtime یا Pages نیستند؛ تنها workflow تک‌پکی بالا اجازهٔ انتشار دارد.


## مرزبندی نام‌های Package خارج از دو Runtime

جست‌وجوی مخازن نام‌دار Pack، علاوه بر Live-Pack و Emergency-Live-Pack، دو مخزن `NU-Driver-General-Package` و `N.U-Driver-Private-Packaging` را نیز نشان داد. READMEهای آن‌ها صریحاً آن‌ها را چرخهٔ بسته‌بندی و توزیع **N.U Driver** معرفی می‌کنند، نه Runtime یا نسخهٔ جایگزین N.U Interactive World. این دو مخزن نه به Main Live-Pack متصل‌اند و نه مقصد Pages این دمو؛ برای جلوگیری از تخریب زیرسامانهٔ مستقل Driver در این عملیات دست‌نخورده باقی ماندند. اصل «دو جایگاه Runtime» در این گزارش فقط بر Main Live-Pack و Emergency-Live-Pack حاکم است.
