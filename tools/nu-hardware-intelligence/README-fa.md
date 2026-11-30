# N.U Hardware Intelligence — Offline Foundation v0.1.0

**Status:** DEVELOPMENT CANDIDATE — NOT A PUBLIC RELEASE  
**Module ID:** nu.hardware-intelligence  
**Target:** Windows 7 SP1, PowerShell 2.0+, x86/x64.

## Purpose
Standalone offline hardware and driver inventory for the N.U Driver ecosystem. Uses built-in WMI only and creates a human-readable report plus PnP and signed-driver CSV inventories.

## Run
Extract this directory and run from Command Prompt:
    
    powershell.exe -NoProfile -ExecutionPolicy Bypass -File ".\NU-Hardware-Intelligence.ps1"

Reports are saved under the module's reports directory. No network, phone, account, or third-party module is required.

## Safety
Read-only. Does not download, install, remove, or replace drivers. Does not modify registry, services, startup, power, or visual-effects settings. Review reports for device identifiers before sharing.

## Integration
The module is isolated under tools/nu-hardware-intelligence. Future pack integration must use a versioned adapter and preserve its independent offline operation.

## Limitations
This is not a driver updater, benchmark, or automatic repair tool. Hardware IDs, OS architecture, INF support, signature, and source provenance must all be checked before any driver installation. Actual Windows 7 x86/x64 testing is still required.

## Visual preview 0.2 (early prototype)
- Run NU-Portable.cmd to open the Persian Windows Forms interface.
- The interface starts the read-only inventory script and displays the generated report.
- Optional per-user desktop shortcut: Install-Shortcut.ps1. Remove it with Remove-Shortcut.ps1; this does not remove the program folder or reports.
- See QUICK-START-fa.md for simple illustrated steps.
- This is still a PowerShell-based portable prototype, not a compiled EXE or signed installer. No physical Windows 7 x86/x64 test has been completed; validate on a disposable/test machine before wider use.

## رابط چندزبانه
- رابط شامل English (پیش‌فرض)، 中文، हिन्दी، Español، Português، Français، فارسی و العربية است.
- انتخاب زبان فقط متن‌های ازپیش‌ذخیره‌شدهٔ محلی را جایگزین می‌کند؛ بدون اینترنت یا موتور ترجمه.
- فارسی و عربی چیدمان راست‌به‌چپ دارند. در Windows 7 ممکن است شکل پرچم‌های ایموجی پشتیبانی نشود.
- جزئیات: LANGUAGE-ARCHITECTURE.md


## نصب و اجرا (بدون اینترنت)
1. فایل ZIP بسته را استخراج کن.
2. روی `Setup.cmd` دوبار کلیک کن.
3. برنامه برای حساب فعلی ویندوز نصب و میانبر N.U روی Desktop ساخته می‌شود.
4. برای حذف برنامه، `Uninstall.cmd` را اجرا کن. گزارش‌های روی Desktop حذف نمی‌شوند.

این بسته به برنامهٔ جانبی نیاز ندارد؛ از Windows PowerShell و .NET Framework/Windows Forms موجود در ویندوز استفاده می‌کند. نصب برای کاربر فعلی است و دسترسی Administrator لازم ندارد.

## اعتبارسنجی و وضعیت انتشار
- اسکریپت GUI اکنون مسیر گزارش یکتا به اسکن می‌دهد و کد خروجی فرایند را بررسی می‌کند؛ گزارش قدیمی به‌اشتباه نتیجهٔ اسکن تازه تلقی نمی‌شود.
- آزمون GitHub Actions برای تجزیهٔ اسکریپت‌ها، اجرای آزمایشی WMI و ساخت ZIP آفلاین اضافه شده است.
- تا زمانی که workflow سبز نشود و آزمون دستی Windows 7 x86/x64 انجام نشود، این نسخه انتشار نهایی یا تضمین‌شده محسوب نمی‌شود.
- نصب‌کننده فقط فایل‌های همین برنامه را در پوشهٔ کاربر کپی و میانبر می‌سازد؛ درایور، رجیستری یا تنظیمات ویندوز را تغییر نمی‌دهد.
