# N.U Game Discovery UI 0.2 - read-only folder picker
param([string]$Language = $env:NU_STUDIO_LANGUAGE)
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$languageContextPath = Join-Path $scriptDir "NU-LanguageContext.ps1"
if (-not (Test-Path -LiteralPath $languageContextPath)) { $languageContextPath = Join-Path $scriptDir "..\..\products\nu-studio\modules\NU-LanguageContext.ps1" }
if (-not (Test-Path -LiteralPath $languageContextPath)) { throw "N.U language context module is missing." }
. $languageContextPath
$Language = Get-NULanguage $Language
$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.Windows.Forms
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$scanner = Join-Path $base "NU-Game-Discovery.ps1"
$strings = @{
 en = @{missing="Game discovery module is missing. Reinstall N.U.";description="Choose the game folder or the folder containing setup files. N.U only reads file names and metadata.";title="N.U - Game Discovery";failed="The scan did not produce a report.";error="Game discovery could not finish:"}
 zh = @{missing="游戏发现模块缺失。请重新安装 N.U。";description="选择游戏文件夹或包含安装文件的文件夹。N.U 只读取文件名和元数据。";title="N.U - 游戏发现";failed="扫描未生成报告。";error="游戏发现无法完成："}
 hi = @{missing="गेम खोज मॉड्यूल नहीं मिला। N.U को फिर से इंस्टॉल करें।";description="गेम फ़ोल्डर या सेटअप फ़ाइलों वाला फ़ोल्डर चुनें। N.U केवल फ़ाइल नाम और मेटाडेटा पढ़ता है।";title="N.U - गेम खोज";failed="जाँच से रिपोर्ट नहीं बनी।";error="गेम खोज पूरी नहीं हो सकी:"}
 es = @{missing="Falta el módulo de detección de juegos. Reinstala N.U.";description="Elige la carpeta del juego o la que contiene los instaladores. N.U solo lee nombres y metadatos.";title="N.U - Detección de juegos";failed="El análisis no generó ningún informe.";error="No se pudo completar la detección:"}
 pt = @{missing="O módulo de descoberta de jogos está ausente. Reinstale o N.U.";description="Escolha a pasta do jogo ou a pasta que contém os instaladores. O N.U apenas lê nomes e metadados.";title="N.U - Descoberta de jogos";failed="A análise não gerou um relatório.";error="Não foi possível concluir a descoberta:"}
 fr = @{missing="Le module de découverte de jeux est absent. Réinstallez N.U.";description="Choisissez le dossier du jeu ou celui contenant les installateurs. N.U lit uniquement les noms et métadonnées.";title="N.U - Découverte de jeux";failed="L’analyse n’a produit aucun rapport.";error="La découverte n’a pas abouti :"}
 fa = @{missing="ماژول شناسایی بازی پیدا نشد. N.U را دوباره نصب کن.";description="پوشهٔ بازی یا پوشهٔ فایل‌های نصب را انتخاب کن. N.U فقط نام فایل‌ها و اطلاعات آن‌ها را می‌خواند.";title="N.U | شناسایی بازی";failed="بررسی گزارشی تولید نکرد.";error="شناسایی بازی کامل نشد:"}
 ar = @{missing="وحدة اكتشاف الألعاب غير موجودة. أعد تثبيت N.U.";description="اختر مجلد اللعبة أو المجلد الذي يحتوي على ملفات التثبيت. يقرأ N.U أسماء الملفات والبيانات الوصفية فقط.";title="N.U | اكتشاف الألعاب";failed="لم ينتج الفحص تقريراً.";error="تعذر إكمال اكتشاف الألعاب:"}
}
if ([string]::IsNullOrEmpty($Language) -or -not $strings.ContainsKey($Language)) { $Language = "en" }
$L = $strings[$Language]
if (-not (Test-Path -LiteralPath $scanner)) { [System.Windows.Forms.MessageBox]::Show($L.missing,$L.title) | Out-Null; exit 1 }
$dialog = New-Object System.Windows.Forms.FolderBrowserDialog
$dialog.Description = $L.description
$dialog.ShowNewFolderButton = $false
if ($dialog.ShowDialog() -ne [System.Windows.Forms.DialogResult]::OK) { exit 0 }
$desktop = [Environment]::GetFolderPath("Desktop")
if ([string]::IsNullOrEmpty($desktop)) { $desktop = $env:TEMP }
$report = Join-Path $desktop ("NU-Game-Discovery-" + (Get-Date -Format "yyyyMMdd-HHmmss") + ".txt")
try {
  & $scanner -Path $dialog.SelectedPath -OutputPath $report -Language $Language
  if (-not (Test-Path -LiteralPath $report)) { throw $L.failed }
  Start-Process -FilePath "notepad.exe" -ArgumentList ('"' + $report + '"')
} catch {
  [System.Windows.Forms.MessageBox]::Show(($L.error + " " + $_.Exception.Message),$L.title) | Out-Null
  exit 1
}
