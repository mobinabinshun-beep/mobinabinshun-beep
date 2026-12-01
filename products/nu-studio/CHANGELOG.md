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


## 0.2.0-preview.2 — human test 2 / release blocked
- Record owner-reported failures: N.U identity/icon missing from installer and shortcut; language change crash/propagation gaps; hard-coded Persian in child tools and reports; confusing setup file identity; insufficient professional 2D tool alignment; unclear hero stencil role; GTA optimizer absent.
- Add P0–P3 remediation plan: official icon integration, unified language context, professional editor alignment, role-aware character templates, explicit separation of read-only game discovery and future reversible GTA optimizer.
- Add release acceptance tests for branding, all eight languages, RTL, persistence, icon assets, character roles, navigation, and optimizer backup/restore.
- Public release remains blocked. No implementation completion is implied by this record.


## Unreleased — P0/P1 remediation candidate (2026-12-01)
- Persist the selected launcher language under the current user's LocalAppData and restore it on the next launch.
- Pass the selected language to Pixel Workshop, Hardware Intelligence and Game Discovery child tools.
- Localize Pixel Workshop controls, statuses, color names and dialogs across all eight supported languages; apply RTL for Persian and Arabic.
- Add a selectable Player / NPC / Companion / Enemy / Neutral role to character artwork and store the role in the .nupixel project metadata. Older schema-1 files without role metadata default to Player.
- Localize Game Discovery UI and generated report headings/safety statements across all eight languages.
- Localize Hardware Inventory report headings, fields, status and safety text across all eight languages.
- Restructure the standalone ZIP so only Setup.cmd is the root .cmd entry point; runtime scripts and tools are staged under app/ and installed into the existing flat per-user program folder.
- Add START-HERE.txt with first-run instructions in all eight languages.
- Machine parse/package checks, Windows runtime tests and human acceptance are still pending. These changes are an implementation candidate, not a release approval.

- Generate a true multi-resolution Windows ICO from official artwork with 16, 24, 32, 48, 64, 128 and 256 px DIB entries, including alpha and transparency masks. Explorer/Windows visual verification remains pending.

- Preserve USER-GUIDE-fa.md and product.json in the installed per-user folder so the launcher guide action continues to work after the ZIP runtime is nested under app/.


## Child-first UX and native Tiny World — 0.2 candidate (2026-12-01)
- Replace the six-button home with three large, illustrated child-first actions: Build a new world, My games, and Play and learn. Extra tools are hidden under a separate grown-up tools section.
- Draw the three home-card icons locally with System.Drawing; no browser, CDN or remote asset is required.
- Add native Tiny World world selection (Meadow, Island, Sky, Empty), visual vector objects (tree, star, water, house, bridge and character), click/drag placement, eraser, undo, play mode, keyboard and on-screen arrow controls.
- Save worlds to Documents/N.U Projects without requiring a typed project name; auto-save dirty work on close and keep a .bak copy when replacing an existing project.
- Write schema-2 world projects and retain schema-1 import compatibility. Reject oversized, malformed, out-of-bounds and unknown-object project data.
- Add one shared NU-LanguageContext.ps1 for supported-language validation, Windows UI-culture fallback, LocalAppData persistence and child-process propagation.
- Use the multilingual START-HERE.txt from the launcher and install it alongside the Persian detailed guide.
- Browser-based Pixel Art Studio remains a separate frozen reference; this branch does not alter its files or claim browser features are available in the offline native package.
- All new UI, save/load, schema migration, visual layout and Windows 7 compatibility tests remain pending.
