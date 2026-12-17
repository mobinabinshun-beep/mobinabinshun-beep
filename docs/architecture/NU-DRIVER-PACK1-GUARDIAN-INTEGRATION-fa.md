# قرارداد یکپارچه N.U Driver Pack 1 و N.U GUARDIAN

- شناسهٔ تصمیم: NUD-PACK1-GUARDIAN-INTEGRATION-001
- وضعیت: معماری پیشنهادی برای بازبینی؛ پیاده‌سازی و انتشار تأیید نشده
- دامنه: تجربهٔ نصب یکپارچهٔ N.U روی PC، لایهٔ Driver، آماده‌سازی میزبان، Guardian، Launcher و Runtime
- اصل مالکیت: GUARDIAN یک جزء زیرساختی از N.U Driver Pack 1 است؛ محصول یا مخزن مستقل نیست.
- مرجع: `NU-PACK-1-USER-LIFECYCLE.md` و سند مادر مهندسی N.U

## 1. تصمیم محصول

کاربر یک بستهٔ واحد N.U دریافت می‌کند، یک آیکن/ورودی واحد می‌بیند و با اجرای آن وارد Setup می‌شود. Setup مسیر نصب را از کاربر می‌گیرد، سازگاری میزبان را ارزیابی می‌کند، پیش‌نیازهای لازم Driver و گرافیک را به‌صورت مرحله‌ای آماده می‌کند و سپس اجزای N.U را در همان نصب ثبت می‌کند. پس از نصب، آیکن N.U از مسیر انتخاب‌شده اجرا می‌شود؛ بستر و Launcher بالا می‌آیند، میزبان ارزیابی و کالیبره می‌شود و فقط ماژول‌هایی که با قابلیت‌ها و بودجهٔ واقعی سیستم سازگارند اجرا می‌شوند.

GUARDIAN مسئول پایش و سیاست منابع در این زنجیره است؛ مالک نصب‌کننده، مالک Driver Store یا جایگزین سیستم‌عامل/درایور سازنده نیست.

## 2. تجربهٔ کاربر (نقطهٔ پایان طراحی)

1. **Download:** دریافت یک بستهٔ کامل و قابل نصب N.U؛ بسته باید شناسه، نسخه، فهرست اجزا، digest و امضای قابل اعتبارسنجی داشته باشد.
2. **First launch:** اجرای آیکن واحد N.U Setup؛ ناشر، نسخه، حجم و وضعیت امضای بسته به‌روشنی نمایش داده شود.
3. **Destination:** انتخاب مسیر نصب؛ کشف نصب قبلی فقط با install identity معتبر و نمایش نسخه/مسیر تشخیص‌داده‌شده.
4. **Host assessment:** بررسی معماری CPU، نسخه/قابلیت OS، RAM، فضای آزاد، GPU، APIهای گرافیکی، Driverها و نیاز به reboot. نبود قابلیت باید به حالت سازگار منجر شود، نه نصب اجباری یا crash.
5. **Driver foundation:** شناسایی وضعیت درایورهای موجود؛ فقط اجزای لازم و سازگار پیشنهاد/نصب شوند. هیچ درایور ناشناس، unsigned یا نامتناسب به‌صورت خودکار نصب نشود. ارتقا/جایگزینی Driver حساس نیازمند تأیید روشن کاربر و مسیر بازگشت/Restore Point در صورت پشتیبانی است.
6. **Graphics prerequisites:** تشخیص DirectX و مؤلفه‌های لازم بر اساس سیستم‌عامل و GPU؛ از نصب مجدد کورکورانه یا فرض وجود یک نسخهٔ واحد DirectX پرهیز شود. نصب فقط از بستهٔ معتبر و مجاز انجام شود.
7. **N.U platform:** نصب هسته، Package Manager، Runtime، Launcher و اجزای انتخاب‌شده با staging، digest/signature verification، journal پایدار و activation قابل rollback.
8. **Completion:** نمایش مسیر دقیق نصب و ساخت shortcut با آیکن N.U؛ نگهداری installer دانلودشده خارج از install root.
9. **Second launch:** اجرای shortcut؛ Launcher ابتدا وضعیت نصب، نسخه، سلامت اجزا و قابلیت‌های میزبان را بررسی می‌کند.
10. **Calibration:** اجرای ارزیابی کوتاه و قابل فهم؛ اعمال پروفایل محافظه‌کارانه و برگشت‌پذیر. کاربر نتیجه و علت انتخاب پروفایل را می‌بیند.
11. **Run:** انتخاب ماژول/بازی؛ Runtime بر اساس capability و بودجهٔ لحظه‌ای، کیفیت/رزولوشن/بار را انتخاب می‌کند. ماژول حق افزایش سقف منابع یا دورزدن isolation را ندارد.
12. **Safe exit/recovery:** با خروج یا خطا، منابع N.U آزاد و وضعیت تراکنش‌ها بازیابی می‌شود؛ گزارش قابل فهم در دسترس است.

## 3. لایه‌بندی و مرز مسئولیت

```
N.U Single Download / Setup Bootstrapper
  └─ Install & Recovery Manager
      ├─ Host / OS / Hardware Capability Probe
      ├─ N.U Driver Foundation
      │   ├─ Existing driver inventory
      │   ├─ Approved driver packages
      │   └─ Graphics / DirectX capability checks
      ├─ N.U Core + Package Manager + Runtime
      ├─ N.U GUARDIAN (resource policy / telemetry / calibration)
      └─ N.U Launcher + selected modules
```

- **Bootstrapper/Installer:** orchestration، UI نصب، انتخاب مقصد، بررسی امضا، staging، نصب/ارتقا، shortcut، journal و rollback.
- **Driver Foundation:** inventory و نصب بسته‌های تأییدشدهٔ سخت‌افزاری. GUARDIAN نباید جایگزین این لایه شود.
- **Capability Probe:** تشخیص امکانات واقعی و نسخه‌های پشتیبانی‌شده؛ نتیجه باید شامل supported/unsupported/unknown باشد.
- **GUARDIAN:** پایش، تخمین بودجه، سیاست‌های نرم CPU/GPU، مدیریت بار N.U، کیفیت تطبیقی و گزارش سلامت. تغییرات خارج از کنترل N.U یا تغییرات مخرب سیستم در محدودهٔ آن نیست.
- **Launcher:** تجربهٔ ورود، انتخاب ماژول، نمایش سازگاری و آغاز کالیبراسیون.
- **Runtime/Core:** مالک lifecycle، isolation، hard limits قابل اثبات و قرارداد منابع ماژول‌ها.

## 4. اصل سازگاری PC و سیستم‌عامل

هدف، PCهای کم‌توان و چند نسل Windows است؛ بنابراین سازگاری باید capability-based باشد، نه صرفاً مقایسهٔ نام نسخهٔ Windows.

- هستهٔ قابل حمل و قراردادهای پایه تا حد امکان مستقل از API سیستم‌عامل باشند.
- adapterهای پلتفرم جداگانه برای APIهای هر خانواده/نسخهٔ Windows نگهداری شوند.
- قابلیت‌های سخت‌افزاری/گرافیکی در زمان اجرا probe شوند؛ نسخهٔ DirectX یا وجود DLL به‌تنهایی اثبات پشتیبانی GPU/driver نیست.
- معماری x86/x64، محدودیت حافظه، CPUهای تک‌هسته‌ای/کم‌توان، دستگاه‌های بدون GPU مناسب و سیستم‌های بدون قابلیت اختیاری باید در ماتریس آزمون باشند.
- هر سیستم‌عامل فقط پس از build و آزمون واقعی در ماتریس پشتیبانی اعلام شود. metadata مربوط به PE subsystem یا موفقیت cross-build، اثبات سازگاری Windows قدیمی نیست.
- برای هر capability یک fallback مشخص تعریف شود: renderer ساده‌تر، رزولوشن پایین‌تر، جلوه‌های کمتر، ماژول ناسازگار غیرفعال یا پیام روشن؛ هرگز crash خاموش.
- اگر نسخهٔ فعلی یک ابزار به API موجود در سیستم هدف وابسته باشد، آن ابزار فقط adapter همان سیستم است و نباید به‌عنوان هستهٔ portable معرفی شود.

## 5. سیاست کالیبراسیون و ایمنی

- کالیبراسیون ابتدا مشاهده‌محور و read-only است؛ benchmark کوتاه و محدود، بدون فشار غیرضروری به سخت‌افزار.
- پروفایل پیش‌فرض محافظه‌کارانه است و هر تغییر باید reversible و ثبت‌شده باشد.
- «مدیریت منابع» به معنای تضمین درصد hard cap برای GPU/CPU نیست مگر API معتبر و آزمون اندازه‌گیری آن را ثابت کند. در غیر این صورت مقدار به‌عنوان soft budget گزارش شود.
- هیچ فرایند سیستم یا برنامهٔ ثالث صرفاً به‌خاطر unsigned بودن، مسیر فایل یا RiskScore نباید suspend/terminate شود.
- هرگونه کنترل process باید فقط به فرایندهای متعلق به N.U، با هویت PID + StartTime + image path، و با recovery journal پایدار محدود شود.
- عملیات پاک‌سازی فقط روی inventory صریح فایل‌های متعلق به N.U و cache قابل بازتولید مجاز است؛ مسیرهای خارج از root، reparse point و فایل ناشناخته ممنوع‌اند.
- هیچ تغییر خودکار در BIOS، firmware، registry، service، startup، power plan یا Driver Store بدون قرارداد جداگانه، رضایت کاربر و آزمون بازگشت انجام نشود.
- در صورت خطا، timeout یا وضعیت نامعلوم، رفتار fail-safe است: عدم اعمال تغییر و ادامه با پروفایل پایه در صورت امکان.

## 6. تطبیق GUARDIAN فعلی با هدف

سورس بازیابی‌شده از `PS.rtf` یک برنامهٔ PowerShell 5.1/WPF با وابستگی‌های Windows-specific است. این سورس به‌عنوان prototype/مرجع رفتاری نگهداری می‌شود، نه هستهٔ آمادهٔ توزیع برای تمام PCها یا تمام نسخه‌های Windows.

پیش از بسته‌بندی باید:
1. منطق قابل حمل از UI و APIهای Windows جدا شود.
2. قرارداد telemetry/capability و resource policy مستقل از PowerShell/WPF تعریف شود.
3. adapterهای OS جدا و نسخه‌دار شوند.
4. رفتارهای خطرناک بازطراحی شوند: پاک‌سازی recursive، freeze بر پایهٔ risk score، حافظه‌ای بودن فهرست processهای suspendشده و اجرای task پس از شکست dequeue.
5. CPU/GPU metrics بر پایهٔ نرخ زمانی و دادهٔ قابل اتکا محاسبه شوند.
6. تست‌های unit، integration و Windows VM/physical hardware برای هر سیستم هدف اجرا شوند.

تا پایان این موارد، `WatchdogAutoFreeze` باید خاموش بماند و پاک‌سازی واقعی Temp/سیستم در مسیر پیش‌فرض نصب/اجرا فعال نشود. بررسی ایستای سورس، معادل تست runtime نیست.

## 7. قرارداد بسته‌بندی

- شناسهٔ ماژول داخلی پیشنهادی: `nu.driver.guardian`؛ این شناسه به معنی ایجاد محصول یا repository جدید نیست.
- محل سورس: در مخزن موجود محصول، زیر درخت ابزارهای Driver؛ مسیر دقیق پس از تطبیق tree و قرارداد موجود تثبیت می‌شود.
- Private Packaging فقط candidate intake، manifest، digest، امضا/گواهی، dependency و وضعیت QA را نگه می‌دارد؛ مرجع سورس نیست.
- General Package فقط artifact نهایی تأییدشده را دریافت می‌کند.
- کتابخانهٔ دانش فقط دانش reusable و راهنمای فنی را دریافت می‌کند؛ سورس اختصاصی محصول در آن کپی نمی‌شود.
- Manual Testing گزارش سخت‌افزار/OS و نتایج واقعی را نگه می‌دارد.
- Archive فقط snapshot تأییدشده/بازنشسته را پس از تعیین وضعیت نگه می‌دارد.
- GUARDIAN به `nu.gen1.core-pack` به‌عنوان یکی از سه بازی اضافه نمی‌شود. ارتباط آن با Pack 1 از مسیر Driver/installer component inventory تعریف می‌شود؛ اگر manifest اصلی Pack 1 به توسعه نیاز داشته باشد، تغییر جداگانه و با حفظ قرارداد بازی‌ها پیشنهاد می‌شود.

## 8. گیت‌های پذیرش پیش از انتشار

1. **Source gate:** سورس، مالکیت، license، نسخه، dependency و reproducible build روشن.
2. **Compatibility gate:** ماتریس OS/CPU/GPU/RAM و capability probes با نتایج واقعی.
3. **Driver gate:** بسته‌های امضاشده، مدل/نسخهٔ سخت‌افزار تأییدشده، رضایت کاربر و مسیر recovery.
4. **Installer gate:** انتخاب مسیر، تشخیص نصب قبلی، verify، staging، journal پایدار، activation اتمی و rollback.
5. **Data-safety gate:** تفکیک Core/Modules/Cache/Save/Profile/Assets/Settings و حفظ دادهٔ کاربر.
6. **Guardian gate:** telemetry معتبر، calibration برگشت‌پذیر، بدون freeze خطرناک یا حذف خارج از inventory.
7. **Runtime gate:** budget enforcement، isolation و fallback قابل مشاهده.
8. **Human QA gate:** نصب پاک، upgrade، uninstall، recovery، reboot، low-resource و اجرای چند ماژول روی سیستم‌های واقعی.
9. **Release gate:** digest، امضای ناشر، SBOM/dependency inventory، release notes و artifact نهایی.

تا وقتی این گیت‌ها پاس نشده‌اند، وضعیت باید development candidate / QA pending باشد و نباید تجربهٔ کامل نصب و اجرای ایمن به‌عنوان قابلیت تحویل‌شده تبلیغ شود.

## 9. وضعیت فعلی و کارهای باز

- سند چرخهٔ Pack 1 از نصب کامل، انتخاب مقصد، verify، journal، rollback، حفظ داده و محدودیت ادعاهای انتشار پشتیبانی می‌کند.
- سند مادر مهندسی N.U، هستهٔ portable C90 و هدف PC کم‌توان/Windows قدیمی را معیار قرار می‌دهد.
- GUARDIAN فعلی از نظر PowerShell 5.1/WPF با این هدف portable هم‌ارز نیست؛ باید به لایهٔ مناسب بازطراحی/پورت شود.
- این سند فقط قرارداد معماری و پذیرش را ثبت می‌کند؛ installer، driver deployment، DirectX setup، Launcher calibration یا runtime integration را پیاده‌سازی نمی‌کند.
- Windows runtime test برای سورس فعلی هنوز انجام‌نشده است؛ هیچ ادعای قبولی تست از این سند استنتاج نشود.

## 10. معیار موفقیت از دید کاربر

کاربر فقط یک بار N.U را دانلود و نصب می‌کند؛ مسیر را انتخاب می‌کند؛ مراحل Driver و آماده‌سازی را با توضیح روشن می‌بیند؛ پس از اتمام، یک آیکن N.U در محل نصب دارد؛ با اجرای آن Launcher باز می‌شود؛ کالیبراسیون کوتاه و قابل فهم انجام می‌شود؛ سپس فقط قابلیت‌ها و ماژول‌های سازگار با میزبان اجرا می‌شوند. اگر چیزی پشتیبانی نشود، سیستم علت و جایگزین را نشان می‌دهد و دادهٔ کاربر و پایداری سیستم حفظ می‌شود.
