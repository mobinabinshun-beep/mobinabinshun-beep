# N.U WorldCraft Studio — قرارداد تجربه کاربری و تعامل

- شناسه: `NUGS-WCS-UX-001`
- نسخه: 0.1.0
- وضعیت: PROPOSED
- وابستگی: `NUGS-WCS-001`

## 1. قانون سه میزکار

| سطح | مخاطب | نمایش | قابلیت |
|---|---|---|---|
| Beginner | کودک/تازه‌کار | آیکون بزرگ، یک هدف در هر لحظه، فلش و نمونه | عملیات ساده و امن |
| Creator | سازنده در حال یادگیری | پنل‌های تصویری، Timeline، لایه و نمودار | کنترل عملی پارامترها |
| Advanced | کاربر حرفه‌ای | inspector، graph، event، debug و اعداد | کنترل کامل |

تغییر سطح فقط Presentation/Progressive Disclosure است؛ داده و قابلیت نباید حذف شوند.

## 2. اجزای میزکار

- نوار بالا: پروژه، ذخیره، Undo/Redo، Play/Stop، تغییر دوربین و سطح میزکار.
- کتابخانه سمت چپ: دارایی‌ها، قالب‌ها، اجزای پروژه و جست‌وجوی تصویری.
- Viewport مرکزی: صحنه زنده و ابزارهای gizmo.
- Inspector سمت راست: ویژگی‌های شیء انتخاب‌شده.
- نوار پایین: Timeline، لایه‌ها، آموزش و وضعیت پروژه.
- Visual Coach: فلش، focus ring، spotlight، مسیر حرکت و GIF/loop آموزشی.

در نمایشگر کوچک پنل‌ها به Drawer تبدیل شوند. چیدمان قابل تغییر اندازه، جمع‌کردن، pin و reset داشته باشد.

## 3. آموزش بصری

هر درس یک رکورد داده دارد:
- lessonId، version، prerequisites، goal، targetControl، visualDemo، sampleAsset، actions، successCondition، skipAction، replayAction.
- وضعیت‌ها: NOT_STARTED، ACTIVE، COMPLETED، SKIPPED.
- آموزش نباید بدون رضایت کاربر modal اجباری و مسدودکننده ایجاد کند.
- یک گام در هر لحظه برجسته شود؛ سایر بخش‌ها قابل دسترسی باقی بمانند.
- در حالت کودک، متن کوتاه/اختیاری و narration اختیاری باشد.
- Undo همیشه در دسترس و خطاها بدون تنبیه باشند.

## 4. کنترل دیداری پارامترها

هر پارامتر Creator باید:
- نام تصویری و نماد داشته باشد.
- نمونه کم/زیاد یا قبل/بعد نشان دهد.
- مقدار جاری و دامنه مجاز داشته باشد.
- امکان reset به default داشته باشد.
- با تغییر مقدار، پیش‌نمایش زنده و برگشت‌پذیر ارائه دهد.
- tooltip یا animation کوتاه داشته باشد.

## 5. مدل انیمیشن

### 5.1 Animation Clip
فیلدهای مفهومی:
- clipId, rigId, duration, fps, loopMode, tracks, events, rootMotion, tags, version.
- loopMode: ONCE، LOOP، PING_PONG، HOLD.
- طول کلیپ نباید به نمونه‌های کوتاه محدود شود.

### 5.2 State Machine
حالت‌های نمونه: IdleShort، IdleLong، Sleep، Sit، Stand، Walk، Run، Crawl، JumpUp، JumpForward، Fall، Land، Grab، Swing، Climb، Attack، Defend، Hurt.
Transitionها با شرط، اولویت، blend time، interrupt policy و event کنترل می‌شوند.
IdleLong و Sleep باید بتوانند بدون پایان خودکار باقی بمانند.

### 5.3 Action Sequence
ورودی‌ها به sequence قابل ویرایش نگاشت می‌شوند. نمونه‌های مشت، ترکیب دو ضربه، grab/throw، draw/fire و chain attack صرفاً preset هستند.
هر مرحله:
- input pattern
- timing window
- animation clip
- hitbox/hurtbox state
- cancel window
- cooldown
- stamina/resource cost
- sound/effect
- transition
را دارد.

### 5.4 رویدادهای نبرد
Hitbox فعال‌سازی باید به فاز Active متصل شود، نه به کل کلیپ. آسیب، stun، knockback، invulnerability و مرگ از داده قابل تنظیم باشند.
تعادل سه ضربه برای دشمن عادی و زنجیره‌های طولانی برای باس‌ها preset پیشنهادی‌اند، نه قانون ثابت.

## 6. دسترس‌پذیری
- keyboard، mouse، touch و controller.
- اندازه هدف قابل لمس مناسب.
- high contrast، reduced motion و remapping.
- متن و آیکون هم‌زمان برای نمادهای مبهم.
- عدم وابستگی به رنگ تنها برای اعلام وضعیت.
- پشتیبانی RTL/LTR.
- بدون timeout اجباری در درس‌ها.
