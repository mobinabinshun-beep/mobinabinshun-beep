# N.U Game Creator and Shareable Mod Packages — Architecture v0.1

**Status:** product design and data contract; no mod editor or game patcher is implemented yet.

## User promise
A child or beginner can choose a game they are allowed to modify, create a personal experience preset, test it safely, and share only their own configuration/mod package with a friend. The recipient can inspect it, preview its effects, and apply it to their own separately obtained game installation.

## Safety and rights boundaries
- Never bundle, copy, or redistribute commercial game executables, original assets, music, maps, or other copyrighted game data.
- Export only N.U manifests, user-authored configuration, and files the creator has the right to distribute.
- Each package declares supported game title/version, platform, architecture, required dependencies, changed paths, and provenance.
- Do not overwrite original files. Work on a separate user-selected copy or a game-supported mod folder.
- Back up every changed file; include a one-click rollback manifest.
- Reject path traversal, absolute paths, symlinks/reparse-point escapes, executable payloads by default, and unexpected file types.
- Display a plain-language change summary before import; require adult/owner confirmation for system-wide or executable changes.
- Offline sharing via folder/ZIP is a first-class mode; no account or cloud is required.

## Package format (draft)
A package is a ZIP containing:
- manifest.json — schema version, package ID, display name, creator alias (optional), target game/version, supported OS/architecture, dependencies, declared files and SHA-256 hashes, license, and safety classification.
- profile/ — user-created settings in a documented, game-specific schema.
- assets/ — only creator-owned or redistributable assets.
- README.txt — plain-language install, preview, and removal steps.
- preview/ — optional screenshots created by the author.

Import must validate the schema and hashes before showing the package. Unknown schema versions fail closed. No code runs during preview.

## First adapter: GTA San Andreas
The first experiment must identify the exact game edition and executable version. Start with documented configuration and reversible settings. Do not patch executable bytes, inject code, or redistribute game files. Graphics options that the game itself exposes are preferred. Draw-distance, population and LOD changes are only offered when a known, tested adapter supports them.

## Accessibility
- Large illustrated steps: Choose game → Make a copy → Choose a preset → Preview → Apply to copy → Share.
- Pair each icon with a short label and spoken/help explanation.
- Show a before/after preview and a plain-language explanation.
- Beginner mode uses safe presets; advanced mode exposes detailed values.
- Never label a package “safe” solely because it passes hash/schema validation.

## Roadmap
1. v0.1: read-only hardware inventory and GUI prototype.
2. v0.2: local game detection (read-only) and game version report.
3. v0.3: backup/copy workspace and restore test.
4. v0.4: one reversible profile adapter for a verified game version.
5. v0.5: package export/import with schema validation and hashes.
6. v0.6: child-friendly guided creator and offline share workflow.
7. Later: curated adapter SDK and compatibility providers.

## Acceptance criteria before public release
- Tests on supported Windows versions and 32/64-bit architectures.
- No writes to the source game folder in default workflow.
- Import/export round trip preserves hashes.
- Malformed and hostile archives are rejected in tests.
- Backup restoration reproduces original files.
- Rights/license review for all bundled content.
- Clear warning that emulation and graphics virtualization do not guarantee support for every game or device.


## N.U Creator: از تجربهٔ یک بازی تا ساخت یک بازی مستقل

این بخش، توسعهٔ مفهومیِ خواستهٔ بنیان‌گذار در گفت‌وگوست: کودک می‌خواهد در یک صحنه تصمیم بگیرد «اگر من جای شخصیت اصلی بودم چه می‌کردم؟»، شخصیت‌ها و نام‌ها را تغییر دهد، مأموریت و گفت‌وگوی خودش را بنویسد و در پایان اثری با هویت مستقل بسازد.

### اصل هویت مستقل
- اگر محتوا فقط یک تنظیم گرافیکی یا تغییر کوچک در بازی میزبان باشد، آن را «پروفایل/ماد» می‌نامیم.
- اگر داستان، شخصیت‌ها، مأموریت‌ها، مکان‌ها، قوانین و هویت اثر به‌طور معنادار مستقل شوند، خروجی باید به‌عنوان «بازی/تجربهٔ مستقل ساخته‌شده با N.U Creator» معرفی شود؛ نه اینکه ادعا کند نسخهٔ رسمی یا خودِ GTA است.
- GTA یا هر بازی دیگر می‌تواند صرفاً نقطهٔ شروع الهام، بستر آزمایش مجاز یا میزبان فنی باشد. بستهٔ قابل اشتراک نباید فایل اجرایی، نقشه، صدا، موسیقی، بافت یا دارایی‌های متعلق به بازی اصلی را در خود داشته باشد.
- اگر اجرای تجربه به بازی اصلی وابسته است، این وابستگی باید شفاف در manifest نوشته شود و دریافت‌کننده باید نسخهٔ قانونی و مستقل خودش را داشته باشد. اگر وابستگی حذف شده و همهٔ دارایی‌ها و کد لازم متعلق به سازنده‌اند، محصول مستقل می‌تواند بدون بازی میزبان منتشر شود.

### ابزارهای خلاقیت کودک
1. **نام و هویت:** نام بازی، تصویر جلد ساختهٔ کاربر، توضیح کوتاه و نام مستعار اختیاری.
2. **شخصیت‌ها:** ساخت شخصیت تازه، نقش، هدف، ویژگی‌ها و رابطه‌ها؛ یا نوشتن شخصیت جایگزین با دارایی‌های اصیل.
3. **صحنه‌ساز روایت:** انتخاب نقطهٔ آغاز، اتفاق محرک، انتخاب بازیکن و پیامدها.
4. **Quest Builder:** هدف، شرط شروع، مراحل، انتخاب‌های چندگانه، موفقیت/شکست و پاداش‌های غیرتجاری.
5. **گفت‌وگو و اجرا:** متن دیالوگ، دستور صحنه، زمان‌بندی و انتخاب واکنش.
6. **آزمایش:** اجرای پیش‌نمایش در sandbox محدود، نمایش خطا و بازگشت به ویرایش.
7. **بسته‌سازی:** ساخت ZIP مستقل از فایل‌های مجاز، پیش‌نمایش، راهنمای اجرا، نسخه و checksum.
8. **اشتراک آفلاین:** کپی پوشه/ZIP برای دوست؛ دریافت‌کننده پیش از واردکردن، محتوا و مجوزها را می‌بیند.

### قالب محتوای داستانی پیشنهادی
- project.json: شناسه، عنوان مستقل، نسخه، زبان، سازندهٔ اختیاری و توضیح.
- story/chapters.json: فصل‌ها و صحنه‌ها.
- story/characters.json: شخصیت‌های اصیل و رابطه‌ها.
- story/quests.json: مأموریت‌ها و گراف پیش‌نیازها.
- story/dialogue.json: دیالوگ‌های شاخه‌ای.
- assets/: فقط فایل‌های ساخته‌شده توسط کاربر یا دارای مجوز توزیع.
- manifest.json: وابستگی میزبان، نسخه، مجوز، هش فایل‌ها و طبقه‌بندی ایمنی.
- README.txt: شیوهٔ پیش‌نمایش، نصب، حذف و محدودیت‌ها.

### مرز فنی مهم
ویرایش داستان و بسته‌بندی داده به‌تنهایی به معنی امکان تزریق آن به GTA نیست. هر بازی به adapter مخصوص نسخهٔ دقیق و فرمت‌های مستند خودش نیاز دارد. تا وقتی adapter آزمایش‌شده نداریم، N.U باید داستان را در پیش‌نمایش/موتور مستقل خودش اجرا کند و وعدهٔ تبدیل خودکار مأموریت‌ها به مأموریت GTA ندهد. دست‌کاری حافظه، تزریق کد یا patch فایل اجرایی در نسخهٔ آغازین خارج از دامنه است.

### نمونهٔ تجربهٔ کودک
کودک می‌نویسد: «اگر من جای قهرمان بودم، به‌جای دعوا با همسایه، اول می‌رفتم دلیل اختلاف را می‌فهمیدم.» سپس سه انتخاب می‌سازد، برای هرکدام پیامد می‌نویسد، شخصیت‌های خودش را طراحی می‌کند و پروژه را با نامی تازه برای دوستش می‌فرستد. این یک اثر خلاقانهٔ اوست؛ نه کپی بازی اصلی.

### معیار پذیرش نسخهٔ اولیهٔ Creator
- ساخت پروژهٔ خالی و نام‌گذاری آن
- افزودن حداقل یک شخصیت، صحنه و مأموریت شاخه‌ای
- پیش‌نمایش آفلاین بدون اجرای کد ناشناخته
- ذخیره و بازگشایی پروژه
- خروجی ZIP فقط شامل محتوای مجاز و user-authored
- واردکردن روی یک پوشهٔ آزمایشی و رد کردن ZIP خراب/مخرب
- اشتراک فایل بدون حساب، اینترنت یا آپلود ابری
- تست فهم‌پذیری با کودک فقط با رضایت سرپرست و بدون جمع‌آوری اطلاعات هویتی
