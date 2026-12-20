# چک‌لیست بازیابی عملیاتی و یکپارچه‌سازی Runtime — 2026-12-20

**وضعیت:** همگرایی شاخه‌ها و آرشیو کامل Candidateها انجام شده؛ اصلاح واقعی بار رندر پس‌زمینه و انتشار هنوز باز است.

## 1. دستور مالک که مبنای اجراست

- مشکل اصلی: **بار رندر و هزینهٔ اجرای پس‌زمینه**؛ نه رنگ‌آمیزی، اعداد داخل بازی، HUD یا ظاهر اعداد.
- رنگ‌ها، اعداد، LV/XP/Mana، Wallet، قوانین بازی و HUD خارج از این دامنه‌اند و نباید برای حل مشکل پس‌زمینه دست‌کاری شوند.
- Emergency میزکار موقت برای مشاهدهٔ هر تغییر بصری، جابه‌جایی/حذف/بازمهندسی لایه‌ها و تست مرحله‌به‌مرحله است.
- Live-Pack تنها Runtime عمومی و مرجع کد است. فقط نتیجهٔ بصری تأییدشدهٔ Emergency باید به Live-Pack منتقل شود.
- حلقهٔ ۳۰ ثانیه‌ای فقط ابزار موقت نمایش است، نه قابلیت دائمی محصول.
- هیچ Runtime سوم، clone موازی، branch فعال با درخت مستقل یا Pages مستقل مجاز نیست.

## 2. کارهایی که انجام شد

- [x] خواندن دستورهای Contributor، قفل‌های HUD/Gateway، قرارداد تک‌پک و اسناد Background/QA مرتبط.
- [x] ثبت و read-back نسخهٔ قبل از تغییر و baseline عمومی؛ baseline عمومی نشان داد 67 از 68 مسیر موجود بوده و 10 hash mismatch داشته است.
- [x] Machine QA روی Live-Pack SHA 0c3c18519b8807db52e06fb0c22f7246742ed081: Foundation/browser smoke و Push Validation هر دو PASS.
- [x] Publication Security Contract روی Product: run 50579128234 PASS.
- [x] همگرایی شاخه‌های Live-Pack: هر 33 ref اکنون دقیقاً روی SHA 0c3c18519b8807db52e06fb0c22f7246742ed081 است؛ یک tip یکتا. همهٔ حرکت‌ها fast-forward و در امتداد ancestry موجود بودند.
- [x] همگرایی شاخه‌های Emergency: 11 ref روی Main خالی/ایمن 1d3c12b576efde0b4c719086a9a9e47d33e4a5cd قرار گرفتند؛ فقط شاخهٔ میزکار emergency/l2-candidate-2026-12-17 روی Candidate ca1d660f8e72aaa49d39a95c79b787b836624daa باقی ماند.
- [x] Main در Emergency همچنان فاقد Runtime است؛ تنها یک Candidate کاری باقی مانده است.
- [x] مسیر تست مرورگر Gate Pack اصلاح شد تا Home-only بودن را با ناوبری واقعی بسنجد، نه دست‌کاری class صفحه درجا؛ برای تشخیص توقف، log مرحله‌ای اضافه شد.

## 3. کارهای عقب‌افتاده یا هنوز انجام‌نشده — چک‌لیست الزام‌آور

### P0 — پس‌زمینه و هزینهٔ رندر

- [ ] اجرای پروفایل واقعی قبل/بعد در Chromium روی Desktop و Mobile: image decode، paint/composite، frame time، long task، CPU/GPU در حد ابزار موجود، حافظهٔ canvas و تعداد RAF فعال.
- [ ] ثبت baseline خام برای SVG فعلی و لایه‌های فعال؛ «فایل 5KB است» معیار رد سنگینی رندر نیست.
- [ ] حذف/جایگزینی فیلترهای blur پرهزینه در SVG با روش کم‌هزینه‌تر، پس از مقایسهٔ بصری.
- [ ] بررسی transform، will-change، pseudo-element gradients و overlayهای تمام‌صفحه در nu-world.css.
- [ ] بررسی و حذف بارگذاری غیرضروری rendererهای قدیمی از صفحهٔ Home؛ کد legacy در حال حاضر هنوز از HTML بارگذاری می‌شود، حتی اگر در حالت emergency-blank اجرا نشود.
- [ ] ساخت یک پروفایل سبک‌وزن با بودجهٔ مشخص: زمان بارگذاری، frame budget، تعداد لایه‌ها و حد مجاز canvas/RAF.
- [ ] بازمهندسی لایه‌ها در Emergency به‌صورت تک‌مرحله‌ای؛ هر لایه باید دلیل، z-order، هزینه و نتیجهٔ بصری مشخص داشته باشد.
- [ ] تأیید بصری انسانی هر مرحله پیش از انتقال آن به Live-Pack.

### P0 — تحلیل Candidateها و آرشیو

- [x] شناسایی Main جاری و Candidate کاری Emergency.
- [x] اثبات اینکه branch tipهای قدیمی Live-Pack، ancestorهای Main هستند و Runtime مستقل جدیدی محسوب نمی‌شوند؛ همهٔ refs همگرا شدند.
- [x] پارک refهای تاریخی Emergency روی Main خالی؛ فقط یک workbench Candidate باقی ماند.
- [ ] بازبینی file-by-file تمام 24 فایل مشترکِ متفاوت بین Main و Candidate Emergency.
- [ ] تفکیک تغییرات مفید Candidate از تغییرات صرفاً namespace، metadata و snapshot قدیمی.
- [ ] تازه‌سازی میزکار Emergency از Main جاری، با حفظ namespaceهای اضطراری و بدون کپی کورکورانهٔ کل Snapshot قدیمی.
- [x] ساخت snapshot کامل و قابل‌بازیابی از تمام tipهای متمایز در آرشیو خصوصی؛ Archive commit: 2cce26efde39a6a4a0932148f556b11e5e222d0f.
- [x] ثبت manifest شامل SHA، tree SHA، فهرست مسیرها، blob SHA، اندازه و provenance در SNAPSHOT-INDEX.md؛ read-back هر 470 فایل: 0 missing و 0 blob mismatch.
- [x] پس از read-back آرشیو، فقط دو slot منطقی نگه داشته شد: Main Live-Pack و Emergency workbench؛ refs تاریخی به Main همگرا شدند.

### P0 — انتشار و تست

- [x] اجرای تست‌های دقیق Main و Publication Guard.
- [ ] رفع توقف تست مرورگر Gate Pack و اجرای مجدد workflow انتشار.
- [ ] read-back از URL عمومی: build-info.json، SHA دقیق، Home، و مسیر gameplay-loop.html.
- [ ] تا پیش از read-back موفق، از مالک درخواست Human QA نشود.
- [ ] پس از انتشار دقیق، تست انسانی Desktop/Mobile و چرخهٔ کامل ۳۰ ثانیه‌ای ثبت شود.
- [ ] پس از پایان مرحلهٔ پس‌زمینه و تأیید مالک، مسیر موقت gameplay-loop و Gate Pack از انتشار عمومی حذف شود.

### P1 — Maya و ابزارهای تیم

- [x] یافتن مخازن canonical Maya و خواندن اسناد Brain/Tools/Core/Motor؛ گزارش کامل: https://github.com/mobinabinshun-beep/NU-Brain-Repository-NUGS/blob/main/docs/MAYA-NUGS-TRAINING-READINESS-AUDIT-2026-12-20-fa.md
- [x] ثبت وضعیت واقعی زیرساخت، قابلیت‌های اجراشده، قابلیت‌های ناقص، تست‌ها و وابستگی‌ها در گزارش MAYA.NUGS.
- [ ] تکمیل آموزش Maya فقط بر اساس اسناد و APIهای واقعی؛ بدون ساخت موازی یا سؤال تکراری از مالک.
- [ ] اتصال Maya به چرخهٔ Emergency → مشاهده → اصلاح → تست → ثبت شواهد → انتقال کنترل‌شده به Live-Pack، پس از اثبات ایمنی.

## 4. ممیزی واقعی Runtimeها

### Live-Pack
- مرجع: Live-Pack@main، SHA 0c3c18519b8807db52e06fb0c22f7246742ed081.
- 33 branch ref؛ اکنون 1 tip یکتا. تمام refها روی همان SHA قرار دارند.
- Foundation/browser smoke و push validation روی همان SHA PASS.
- این نسخه کامل‌ترین پایهٔ جاری است و جایگزین Snapshotهای قدیمی Live-Pack محسوب می‌شود.

### Emergency workbench
- Candidate: Emergency-Live-Pack@emergency/l2-candidate-2026-12-17، SHA ca1d660f8e72aaa49d39a95c79b787b836624daa.
- source refresh آن از Live-Pack SHA 777b71e0a50a18082e8c01ee84f61e1d01f08a14 است؛ نه از Main فعلی 0c3c185.
- Machine QA/Integrity/No-Deploy برای SHA خودش PASS ثبت شده، اما این به معنی تازگی، Human QA یا مجوز Promotion نیست.
- مقایسهٔ درخت: Live-Pack دارای 96 فایل tracked و Emergency دارای 89 فایل است؛ 24 فایل مشترک متفاوت، 20 فایل Emergency-only و 27 فایل Live-only. بنابراین Candidate Emergency نباید یک‌جا روی Main merge یا به‌عنوان نسخهٔ کامل‌تر جایگزین شود.
- Emergency-only storage namespaceها باید حفظ شوند؛ Exchange syntax patch قدیمی باید با Main فعلی دوباره مقایسه شود، چون Main بعد از source refresh آن Candidate تغییر کرده است.
- Emergency-Live-Pack@main در SHA 1d3c12… باقی می‌ماند و tree آن فقط workflowهای ایمنی دارد؛ Candidate فقط در یک شاخهٔ میزکار نگهداری می‌شود.

## 5. شاهد فنی دربارهٔ هزینهٔ پس‌زمینه

- SVG فعلی assets/nu-world-background.svg فقط 5,012 کاراکتر است؛ این عدد صرفاً اندازهٔ متن است و هزینهٔ rasterization را اندازه نمی‌گیرد.
- همان SVG یک feGaussianBlur با stdDeviation=18 دارد که روی دو ellipse بزرگ اعمال می‌شود؛ همچنین 12 gradient و یک pattern دارد.
- nu-background-engine.js تصویر را با loading="eager" و fetchPriority="high" بارگذاری می‌کند.
- CSS تصویر را با scale(1.035)، will-change: transform و یک pseudo-element دارای دو gradient تمام‌صفحه compositing می‌کند.
- index.html هنوز nu-pixel-world.js و nu-dynamic-layers.js را بارگذاری می‌کند. در emergency-blank اجرای rendererها متوقف است، اما خود فایل‌ها همچنان دانلود/parse می‌شوند. README آرشیو legacy ادعا می‌کند این دو فایل دیگر از index بارگذاری نمی‌شوند؛ این ادعا با HTML جاری منطبق نیست و باید اصلاح شود.
- این شواهد، مسیرهای محتمل هزینهٔ rendering را مشخص می‌کنند؛ تا اجرای trace قبل/بعد، مقدار دقیق CPU/GPU یا علت قطعی گزارش نشده است.

## 6. دامنهٔ ممنوع برای این کار

در این عملیات هیچ تغییری به رنگ‌آمیزی، اعداد داخل بازی، HUD کلاسیک LV/XP/Mana، Wallet، save، قواعد بازی، Gateway یا رفتار بازی مجاز نیست مگر دستور صریح جداگانهٔ مالک. تست رنگ/عدد یا بازطراحی HUD، جایگزین حل بار رندر پس‌زمینه نیست.

## 7. علت عقب‌افتادگی و قاعدهٔ جلوگیری از تکرار

عقب‌افتادگی ناشی از کمبود مجوز نبود. ترتیب اجرا اشتباه بود: تمرکز روی neutralize کردن پس‌زمینه، Machine QA، allowlist و تلاش انتشار، جایگزین ممیزی کامل Candidateها، پروفایل واقعی پس‌زمینه و یکپارچه‌سازی شاخه‌ها شد. همچنین اندازهٔ کوچک متن SVG به‌اشتباه بیش از حد وزن گرفت و از هزینهٔ فیلترهای SVG/CSS تفکیک نشد.

از این پس برای هر درخواست عملیاتی:
1. ابتدا اسناد مالک، قراردادها، قفل‌ها و گزارش آخرین اجرا خوانده شوند.
2. دستور مالک به acceptance criteria قابل‌سنجش تبدیل شود.
3. Main/Emergency و تمام tipهای یکتا inventory شوند؛ ancestry و tree diff قبل از هر merge بررسی شود.
4. پیش از هر write، baseline و recovery snapshot کامل گرفته شود.
5. هر Candidate با exact SHA، tree، فایل‌ها و تست‌ها ثبت شود.
6. کار مستقل (profile، archive، docs، test repair) موازی پیش برود؛ سؤال فقط وقتی مجاز است که یک unknown واقعاً جلوی اقدام امن را بگیرد.
7. Machine QA، Human QA و Owner Approval جدا بمانند.
8. هیچ کار را «تمام‌شده» اعلام نکن تا artifact، URL، SHA، شواهد و checklist همان مرحله read-back شده باشند.


## 8. نتیجهٔ آرشیو کامل Runtimeها و وضعیت Maya — 2026-12-20

### آرشیو کامل Runtimeها
- Archive commit: 2cce26efde39a6a4a0932148f556b11e5e222d0f
- Archive tree: e105416db926bcaddaf1186f7de471ce9fcd2b10
- Snapshot index: 03-PROJECT-ARCHIVES/NIROO-UNIVERSE/2026/NU-RUNTIME-CANDIDATE-CONSOLIDATION-2026-12-20/SNAPSHOT-INDEX.md
- شش snapshot کامل با 470 فایل منبع آرشیو شد: Live-Pack 418/984/777/0c و Emergency ca1d/1d3.
- read-back دقیق مسیر و blob SHA: 470/470 match؛ هیچ فایل مفقود یا blob mismatch وجود ندارد.
- workflow اتوماتیک آرشیو run 50586503716 قبل از شروع runner شکست خورد؛ آرشیو نهایی از Git objectها به‌صورت مستقیم ساخته و read-back شد. وضعیت آرشیو به workflow شکست‌خورده متکی نیست.

### Maya
- مرجع canonical: NU-Brain-Repository-NUGS؛ گزارش کامل وضعیت: [MAYA-NUGS Training Readiness Audit](https://github.com/mobinabinshun-beep/NU-Brain-Repository-NUGS/blob/main/docs/MAYA-NUGS-TRAINING-READINESS-AUDIT-2026-12-20-fa.md).
- Foundation و Factory محدود وجود دارند؛ مدل آموزش‌دیده وجود ندارد: profile=DESIGN_ONLY، checkpoint/tokenizer unavailable.
- Curriculum: 25 حوزه؛ تمام 25 حوزه source/license review pending و training data NOT_INGESTED.
- Source plan: 9 منبع pending review؛ corpus-candidates: 16 نمونه، همه CANDIDATE و هیچ‌کدام approved نیستند.
- Tools PRهای MAYA #71/#73/#77/#79/#83 هنوز Candidate/Open هستند؛ هیچ‌کدام merge یا به‌عنوان مدل آموزش‌دیده پذیرفته نشده‌اند.
- Training باید تا تکمیل source/license/privacy/quality review، corpus، split، tokenizer و benchmark قفل‌شده اجرا نشود.
- آخرین Tools CIهای قابل مشاهده failure هستند و job log/steps برای runهای بررسی‌شده در دسترس نبود؛ بنابراین CI PASS ادعا نمی‌شود.

### آخرین مانع انتشار
- run 50579080778: timeout در Gate Pack browser smoke؛ هیچ upload/deploy انجام نشد.
- run 50586418956: unit test به‌علت مقدار stale برابر 83 شکست خورد؛ مقدار واقعی و manifest برابر 89 است. browser smoke جدید در آن run اجرا نشد.
- assertion به 89 اصلاح شده؛ run بعدی باید unit tests و سپس navigation-based browser smoke را واقعاً اجرا کند.
- job timeout به 35 دقیقه و هر browser smoke step به 8 دقیقه محدود شد تا failure دقیق ثبت شود؛ هیچ گیتی حذف یا bypass نشده است.
