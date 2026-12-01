# Changelog — N.U Studio Standalone

## 0.1.0-preview
- افزودن لانچر بومی Windows Forms با انتخاب زبان محلی.
- افزودن Tiny World نمونه: grid ثابت، ابزارهای درخت/ستاره/آب/پاک‌کن، حرکت بازیکن و جمع‌آوری ستاره.
- افزودن ذخیره و بازگشایی پروژهٔ XML با مسیر انتخابی کاربر.
- افزودن ابزارهای اختیاری و فقط‌خواندنی شناخت سخت‌افزار و کشف بازی/installer.
- افزودن Setup و Uninstall برای حساب فعلی Windows با فهرست فایل‌های شناخته‌شده.
- افزودن بسته‌بندی مستقل با allowlist و SHA-256.

### محدودیت‌های شناخته‌شده
- نمونهٔ اولیه است؛ موتور کامل N.U یا ویرایشگر کامل بازی‌سازی نیست.
- اجرای فیزیکی Windows 7 SP1 x86/x64 هنوز تأیید نشده است.
- آزمون واقعی نصب، اجرا، ذخیره/بازگشایی و حذف باید روی دستگاه انجام شود.
- وضعیت انتشار فقط Preview است تا CI، بسته و تست انسانی تکمیل شوند.


## Unreleased — 0.2.0 UX redesign
- Stop public release after first human usability test failed.
- Add child-first visual onboarding and guided creation requirements.
- Replace letter-based grid symbols as primary interaction with recognizable object artwork.
- Require first-run path to create, play, and save without verbal guidance.
- Keep hardware/game inspection outside the child flow and read-only.
- No claim of child suitability until acceptance tests pass.


## Unreleased — 0.2.0 first creative-workbench increment
- Add an offline native 16×16 pixel-art workshop as the primary create entry.
- Add editable hero, tree and rock starter stencils, color swatches, freehand painting, N.U Pixel save/open and PNG export.
- Include the new editor in the installer copy list and strict standalone ZIP allowlist/parser checks.
- Redesign launcher actions as larger two-column visual cards and prioritize drawing/character creation.
- Future scope (not implemented): sprite animation timeline, multi-angle camera, tile/material editor, SVG/asset import, 3D editing/skinning, photo/drawing import, asset packs and collaboration.
