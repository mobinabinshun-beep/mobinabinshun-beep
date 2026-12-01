# گزارش مهندسی هویت بصری و ورودی‌های نصب N.U Launcher — 2026-12-01

- شناسه: NUD-G1-BRANDING-SETUP-20261201-001
- وضعیت: IMPLEMENTED-IN-CANDIDATE / CI-PENDING / HUMAN-QA-PENDING
- منبع کد: `mobinabinshun-beep/mobinabinshun-beep`
- شاخه: `feat/nu-native-g1-branding-installer-entrypoints`
- PR: https://github.com/mobinabinshun-beep/mobinabinshun-beep/pull/269
- مبنای runtime: PR #195 / `feat/nu-native-runtime-gen1-foundation`

## 1. منبع آیکن

آیکن جدید طراحی نشد؛ اثر موجود N.U از مخزن خصوصی `mobinabinshun-beep/Repository` بازیابی شد:

- commit منبع: `c5e0b861e5a84df2f7df80ec3e954041dc30b74e`
- SVG: `Material/Icon Launcher N.U.svg`, blob `80831d95035064a38b504ece197c3fc25917eb58`
- ICO: `Material/Icon Launcher N.U.ico`, blob `406ef454dffc37eea840d9c6a7cc837332e71929`
- PNG: `Material/Icon Launcher N.U.png`, blob `ec2e5a1815bee5e69df442e9927d6a8baf1c015c`

SVG به‌عنوان منبع برداری قابل ویرایش حفظ شده است. ICO اصلی به‌صورت base64 متنی نگهداری می‌شود تا از طریق API فایل متنی GitHub، بایت‌های باینری آن بدون تبدیل محتوایی حفظ شوند. build آن را decode و header/directory را validate می‌کند.

## 2. تغییرات اجرایی

- افزودن Windows icon resource به PE executable با فایل `native/nu_launcher.rc`.
- اتصال icon بزرگ/کوچک به `WNDCLASSEXA` برای نمایش هویت در پنجره و taskbar.
- ساخت `dist/nu-launcher.ico` از منبع canonical در `native/build.py`.
- افزودن Inno Setup per-user candidate در `native/installer/N.U-Launcher.iss`.
- اتصال همان هویت به Setup wizard، uninstall display، Start Menu و Desktop shortcut.
- Desktop shortcut در نصب نخست به‌صورت پیش‌فرض انتخاب شده اما قابل لغو است.
- نصب بدون elevation و اجرای پس از نصب به‌عنوان گزینهٔ setup تعریف شده است.
- CI به cross-compile resource، checksum/artifact آیکن و job ساخت Inno Setup در Windows runner گسترش یافته است.

## 3. مرزهای محصول و سازگاری

این Setup فعلاً فقط host بومی، تصویر ثابت و README را بسته‌بندی می‌کند. هنوز:
- payload بومی Bubble Hunt، Mana Collector و Chaos Attack به NUPK/1 متصل نشده است؛
- Package Manager تراکنشی، staging، durable journal، activation و rollback فایل‌سیستم کامل نیست؛
- امضای ناشر و trust root تولیدی وجود ندارد؛
- نصب/حذف انسانی و Windows XP SP3 x86 runtime test اجرا نشده است.

بنابراین این artifact در صورت build موفق فقط **Setup Candidate برای میزبان Runtime** است، نه اولین نسخهٔ نهایی بازی‌ها یا انتشار عمومی.

## 4. گیت‌های پذیرش

1. CI portable C90 و manifest.
2. Win32 x86 compile با resource آیکن و PE inspection.
3. Inno Setup compilation و artifact upload.
4. بررسی آیکن در Explorer، پنجره، taskbar، Setup و Add/Remove Programs.
5. نصب استاندارد بدون elevation، Start Menu، Desktop shortcut، post-install launch.
6. uninstall/reinstall و اثبات حفاظت Save/Wallet/Profile/Assets/Settings و installer archive.
7. تست واقعی XP SP3 x86 پیش از هر ادعای سازگاری XP.
8. سپس اتصال بازی‌ها و تکمیل چرخهٔ نصب/ارتقا/حذف و data migration.

## 5. مرجع و سوابق

- [آیکن و provenance](../../../native/assets/ICON-PROVENANCE.md)
- [PR #269 — Branding and setup entrypoints](https://github.com/mobinabinshun-beep/mobinabinshun-beep/pull/269)
- [PR #195 — Native Runtime Foundation](https://github.com/mobinabinshun-beep/mobinabinshun-beep/pull/195)
- [چرخهٔ Private Packaging → General Package](https://github.com/mobinabinshun-beep/N.U-Driver-Private-Packaging/blob/main/01-PACKAGING/PACKAGE-TRANSFER-LIFECYCLE-fa.md)
- [دروازهٔ انتشار عمومی](https://github.com/mobinabinshun-beep/NU-Driver-General-Package/blob/main/01-SPECIFICATION/PUBLIC-RELEASE-ACCEPTANCE-fa.md)

این گزارش هیچ CI PASS، نصب موفق، QA انسانی یا تأیید انتشار را بدون شاهد اعلام نمی‌کند.
