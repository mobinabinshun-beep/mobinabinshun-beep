# Gate Pack — Local Layer Surgery Adapter

**Status:** QA-ONLY · LOCALHOST-ONLY · NOT PUBLIC · NOT THE HEX GATEWAY

این نسخهٔ سازگارشده، ابزار جراحی لایه‌ای برای Emergency است. فایل تاریخی `pack-gate.js` حفظ شده و جایگزین نشده است؛ این ابزار مسیرهای بازنشستهٔ `/main/` و `/emergency/` را استفاده نمی‌کند.

## اجرای محلی
دو مخزن را در یک پوشهٔ والد کنار هم clone کن:

```text
workspace/
  mobinabinshun-beep/
    pack-hub/
      gate-pack-surgery.html
  Emergency-Live-Pack/
    emergency-demo.html
```

از پوشهٔ `workspace` یک static server اجرا کن:

```bash
python -m http.server 8000
```

سپس باز کن:

`http://localhost:8000/mobinabinshun-beep/pack-hub/gate-pack-surgery.html`

اگر نام پوشهٔ Product را تغییر داده‌ای، مسیر URL را مطابق نام واقعی تنظیم کن. صفحه عمداً روی دامنهٔ عمومی اجرا نمی‌شود و در هر host غیرمحلی کنترل‌ها را می‌بندد.

## ترتیب لایه‌ها
1. Sky/Horizon
2. Pixel World/World Canvas
3. Dynamic Layers
4. Game Canvas (visual hide only; simulation is not stopped)
5. HUD
6. Hex Gateway (navigation only)

تمام ایزوله‌سازی‌ها در DOM همان صفحهٔ Emergency اعمال می‌شوند و با برداشتن تیک یا Reload بازمی‌گردند. Background/Dynamic freeze فقط در صورت وجود API مربوطه اعمال می‌شود. این نسخه هنوز جداسازی کامل dependency graph یا توقف قطعی تمام game loops را ادعا نمی‌کند؛ هر لایه باید با تست مستقل و گزارش مالک بازمهندسی شود.

Gate Pack هیچ مسیر عمومی، Pages deployment، Live-Pack promotion یا تغییر در Player Save/Wallet انجام نمی‌دهد. Emergency wrapper همچنان باید manifest/hash checks را پاس کند.
