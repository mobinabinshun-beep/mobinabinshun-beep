# N.U Game Discovery 0.1
# Read-only discovery for a user-selected game folder. Does not execute installers or modify files.
param(
  [Parameter(Mandatory=$true)][string]$Path,
  [string]$OutputPath = "",
  [string]$Language = $env:NU_STUDIO_LANGUAGE
)
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$languageContextPath = Join-Path $scriptDir "NU-LanguageContext.ps1"
if (-not (Test-Path -LiteralPath $languageContextPath)) { $languageContextPath = Join-Path $scriptDir "..\..\products\nu-studio\modules\NU-LanguageContext.ps1" }
if (-not (Test-Path -LiteralPath $languageContextPath)) { throw "N.U language context module is missing." }
. $languageContextPath
$Language = Get-NULanguage $Language
$labels = @{
 en = @{missing="Selected folder does not exist.";title="N.U Game Discovery 0.1";unknown="Unknown";folder="Selected folder: ";time="Scan time: ";count="Files inspected: ";games="=== Recognized game markers ===";noGames="No supported game executable marker found.";installers="=== Possible setup / installer files (not executed) ===";noInstallers="No likely installer filename or MSI package found in selected folder.";safety="Safety: This report is heuristic. It does not prove authenticity, ownership, game version, integrity, or safety.";unchanged="No installer was launched. No game file or Windows setting was changed.";gta="GTA San Andreas executable: ";possible="Possible installer (not executed): "}
 zh = @{missing="所选文件夹不存在。";title="N.U 游戏发现 0.1";unknown="未知";folder="所选文件夹：";time="扫描时间：";count="检查的文件数：";games="=== 已识别的游戏标记 ===";noGames="未找到受支持的游戏可执行文件标记。";installers="=== 可能的安装文件（未执行）===";noInstallers="所选文件夹中未找到可能的安装程序或 MSI 文件。";safety="安全说明：此报告基于启发式检测，不证明文件真实性、所有权、游戏版本、完整性或安全性。";unchanged="未启动任何安装程序。未更改游戏文件或 Windows 设置。";gta="GTA San Andreas 可执行文件：";possible="可能的安装程序（未执行）："}
 hi = @{missing="चुना गया फ़ोल्डर मौजूद नहीं है।";title="N.U गेम खोज 0.1";unknown="अज्ञात";folder="चुना गया फ़ोल्डर: ";time="जाँच का समय: ";count="जाँची गई फ़ाइलें: ";games="=== पहचाने गए गेम संकेत ===";noGames="समर्थित गेम executable संकेत नहीं मिला।";installers="=== संभावित सेटअप फ़ाइलें (नहीं चलाई गईं) ===";noInstallers="चुने गए फ़ोल्डर में संभावित installer या MSI नहीं मिला।";safety="सुरक्षा: यह अनुमान-आधारित रिपोर्ट है; यह प्रामाणिकता, स्वामित्व, संस्करण, अखंडता या सुरक्षा सिद्ध नहीं करती।";unchanged="कोई installer नहीं चलाया गया। गेम फ़ाइल या Windows सेटिंग नहीं बदली गई।";gta="GTA San Andreas executable: ";possible="संभावित installer (नहीं चलाया गया): "}
 es = @{missing="La carpeta seleccionada no existe.";title="N.U | Detección de juegos 0.1";unknown="Desconocido";folder="Carpeta seleccionada: ";time="Hora del análisis: ";count="Archivos examinados: ";games="=== Indicadores de juegos reconocidos ===";noGames="No se encontró ningún indicador de ejecutable compatible.";installers="=== Posibles instaladores (no ejecutados) ===";noInstallers="No se encontró ningún instalador probable ni paquete MSI.";safety="Seguridad: Este informe es heurístico; no demuestra autenticidad, propiedad, versión, integridad ni seguridad.";unchanged="No se ejecutó ningún instalador. No se modificaron archivos del juego ni ajustes de Windows.";gta="Ejecutable de GTA San Andreas: ";possible="Posible instalador (no ejecutado): "}
 pt = @{missing="A pasta selecionada não existe.";title="N.U | Descoberta de jogos 0.1";unknown="Desconhecido";folder="Pasta selecionada: ";time="Hora da análise: ";count="Arquivos examinados: ";games="=== Indicadores de jogos reconhecidos ===";noGames="Nenhum indicador de executável compatível foi encontrado.";installers="=== Possíveis instaladores (não executados) ===";noInstallers="Nenhum instalador provável ou pacote MSI foi encontrado.";safety="Segurança: Este relatório é heurístico; não comprova autenticidade, propriedade, versão, integridade ou segurança.";unchanged="Nenhum instalador foi executado. Nenhum arquivo do jogo ou configuração do Windows foi alterado.";gta="Executável do GTA San Andreas: ";possible="Possível instalador (não executado): "}
 fr = @{missing="Le dossier sélectionné n’existe pas.";title="N.U | Découverte de jeux 0.1";unknown="Inconnu";folder="Dossier sélectionné : ";time="Heure de l’analyse : ";count="Fichiers inspectés : ";games="=== Indicateurs de jeux reconnus ===";noGames="Aucun indicateur d’exécutable compatible trouvé.";installers="=== Installateurs possibles (non exécutés) ===";noInstallers="Aucun installateur probable ni package MSI trouvé.";safety="Sécurité : ce rapport est heuristique ; il ne prouve ni authenticité, ni propriété, ni version, ni intégrité, ni sécurité.";unchanged="Aucun installateur n’a été lancé. Aucun fichier de jeu ni paramètre Windows n’a été modifié.";gta="Exécutable GTA San Andreas : ";possible="Installateur possible (non exécuté) : "}
 fa = @{missing="پوشهٔ انتخاب‌شده وجود ندارد.";title="گزارش شناسایی بازی N.U 0.1";unknown="نامشخص";folder="پوشهٔ انتخاب‌شده: ";time="زمان بررسی: ";count="تعداد فایل‌های بررسی‌شده: ";games="=== نشانه‌های بازی شناسایی‌شده ===";noGames="نشانه‌ای از فایل اجرایی بازی پشتیبانی‌شده پیدا نشد.";installers="=== فایل‌های احتمالی نصب (اجرا نشده‌اند) ===";noInstallers="فایل نصب احتمالی یا بستهٔ MSI در پوشه پیدا نشد.";safety="ایمنی: این گزارش بر پایهٔ حدس و نشانه‌هاست و اصالت، مالکیت، نسخه، سلامت یا امنیت را اثبات نمی‌کند.";unchanged="هیچ فایل نصبی اجرا نشد. هیچ فایل بازی یا تنظیم ویندوزی تغییر نکرد.";gta="فایل اجرایی GTA San Andreas: ";possible="فایل نصب احتمالی (اجرا نشده): "}
 ar = @{missing="المجلد المحدد غير موجود.";title="N.U | اكتشاف الألعاب 0.1";unknown="غير معروف";folder="المجلد المحدد: ";time="وقت الفحص: ";count="الملفات التي تم فحصها: ";games="=== مؤشرات الألعاب المعروفة ===";noGames="لم يتم العثور على مؤشر لملف لعبة مدعوم.";installers="=== ملفات تثبيت محتملة (لم يتم تشغيلها) ===";noInstallers="لم يتم العثور على ملف تثبيت محتمل أو حزمة MSI.";safety="السلامة: هذا التقرير استدلالي ولا يثبت الأصالة أو الملكية أو الإصدار أو السلامة.";unchanged="لم يتم تشغيل أي ملف تثبيت. لم يتم تغيير ملفات اللعبة أو إعدادات Windows.";gta="ملف GTA San Andreas التنفيذي: ";possible="ملف تثبيت محتمل (لم يتم تشغيله):"}
}
if ([string]::IsNullOrEmpty($Language) -or -not $labels.ContainsKey($Language)) { $Language = "en" }
$L = $labels[$Language]
$ErrorActionPreference = "Stop"
if (-not (Test-Path -LiteralPath $Path -PathType Container)) { throw $L.missing }
$root = (Get-Item -LiteralPath $Path).FullName
$desktop = [Environment]::GetFolderPath("Desktop")
if ([string]::IsNullOrEmpty($OutputPath)) {
  if ([string]::IsNullOrEmpty($desktop)) { $desktop = $env:TEMP }
  $OutputPath = Join-Path $desktop ("NU-Game-Discovery-" + (Get-Date -Format "yyyyMMdd-HHmmss") + ".txt")
}
$files = @(Get-ChildItem -LiteralPath $root -Recurse -Force -ErrorAction SilentlyContinue | Where-Object { -not $_.PSIsContainer })
$games = @()
$installers = @()
foreach ($file in $files) {
  $name = $file.Name.ToLowerInvariant()
  if ($name -eq "gta_sa.exe") {
    $version = $L.unknown
    try { if ($file.VersionInfo.FileVersion) { $version = $file.VersionInfo.FileVersion } } catch {}
    $games += ($L.gta + $file.FullName + " | FileVersion: " + $version + " | Size: " + $file.Length)
  }
  if ($name -eq "gta_sa.set" -or $name -eq "gta_sa.exe") {
    # Presence is evidence only; it does not establish edition, legitimacy, or mod state.
  }
  if ($name -match '^(setup|install|installer|unins[0-9]*|uninstall)\.(exe|msi)$' -or $file.Extension.ToLowerInvariant() -eq ".msi") {
    $description = ""
    $version = ""
    try { $description = $file.VersionInfo.FileDescription; $version = $file.VersionInfo.FileVersion } catch {}
    $installers += ($L.possible + $file.FullName + " | Description: " + $description + " | Version: " + $version + " | Size: " + $file.Length)
  }
}
$lines = New-Object System.Collections.ArrayList
[void]$lines.Add($L.title)
[void]$lines.Add($L.folder + $root)
[void]$lines.Add($L.time + (Get-Date -Format "yyyy-MM-dd HH:mm:ss"))
[void]$lines.Add($L.count + $files.Count)
[void]$lines.Add("")
[void]$lines.Add($L.games)
if ($games.Count -eq 0) { [void]$lines.Add($L.noGames) } else { foreach ($item in $games) { [void]$lines.Add($item) } }
[void]$lines.Add("")
[void]$lines.Add($L.installers)
if ($installers.Count -eq 0) { [void]$lines.Add($L.noInstallers) } else { foreach ($item in $installers) { [void]$lines.Add($item) } }
[void]$lines.Add("")
[void]$lines.Add($L.safety)
[void]$lines.Add($L.unchanged)
$outDir = Split-Path -Parent $OutputPath
if (-not [string]::IsNullOrEmpty($outDir) -and -not (Test-Path -LiteralPath $outDir)) { New-Item -ItemType Directory -Path $outDir -Force | Out-Null }
$lines | Out-File -LiteralPath $OutputPath -Encoding UTF8
Write-Host ("Report saved: " + $OutputPath)
