# N.U Studio Starter 0.1.1 - Windows PowerShell 2.0 compatible launcher
param([switch]$SmokeTest)
$ErrorActionPreference = "Stop"
trap {
  $failure = $_ | Out-String
  $logRoot = $env:LOCALAPPDATA
  if ([string]::IsNullOrEmpty($logRoot)) { $logRoot = $env:TEMP }
  $logDir = Join-Path $logRoot "N.U\Logs"
  $logPath = Join-Path $logDir "launcher-startup.log"
  try {
    if (-not (Test-Path -LiteralPath $logDir)) { New-Item -ItemType Directory -Path $logDir -Force | Out-Null }
    Add-Content -LiteralPath $logPath -Value ("[" + [DateTime]::Now.ToString("s") + "] STARTUP FAILURE" + [Environment]::NewLine + $failure + [Environment]::NewLine) -Encoding UTF8
  } catch { }
  if ($SmokeTest) {
    Write-Error ("Smoke test startup failure. Details: " + $logPath + [Environment]::NewLine + $failure)
    exit 1
  }
  try {
    Add-Type -AssemblyName System.Windows.Forms -ErrorAction Stop
    [System.Windows.Forms.MessageBox]::Show(("N.U Studio could not start. The error was saved to:" + [Environment]::NewLine + $logPath),"N.U Studio startup error") | Out-Null
  } catch {
    Write-Host ("N.U Studio could not start. Details: " + $logPath)
    Write-Host $failure
  }
  exit 1
}
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
[System.Windows.Forms.Application]::EnableVisualStyles()
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$languageContextPath = Join-Path $base "modules\NU-LanguageContext.ps1"
if (-not (Test-Path -LiteralPath $languageContextPath)) { throw "N.U language context module is missing." }
. $languageContextPath
$script:LanguageCodes = $script:NULanguageCodes
$script:Lang = Get-NULanguage

$script:Words = @{
 fa = @{title="N.U Studio | میزکار خلاقیت";welcome="سلام! به میزکار N.U خوش آمدی";intro="یک کار را انتخاب کن. فایل‌های تو روی همین رایانه می‌مانند.";create="بازی تازه بساز";hardware="شناخت رایانه";games="پیدا کردن بازی و فایل نصب";projects="بازی‌های من";playLearn="بازی کن و یاد بگیر";moreTools="ابزارهای بیشتر برای بزرگ‌ترها";lessTools="بستن ابزارهای بیشتر";pixel="کارگاه پیکسل";adults="ابزارهای بزرگ‌ترها";languageSaveError="ذخیرهٔ زبان ممکن نشد.";guide="راهنما";uninstall="حذف برنامه";footer="آفلاین • بدون موتور خارجی • ابزارهای بررسی فقط‌خواندنی";missing="فایل لازم پیدا نشد:";created="پوشهٔ پروژه‌ها باز شد."}
 en = @{title="N.U Studio | Creative Workbench";welcome="Hello! Welcome to N.U Studio";intro="Choose one task. Your files stay on this computer.";create="Build a new world";hardware="Know your computer";games="Find a game or setup file";projects="My games";playLearn="Play and learn";moreTools="More tools for grown-ups";lessTools="Hide extra tools";pixel="Pixel Workshop";adults="Extra tools";languageSaveError="Language preference could not be saved.";guide="User guide";uninstall="Uninstall";footer="Offline • No external engine • Read-only inspection";missing="Required file was not found:";created="Project folder opened."}
 zh = @{title="N.U Studio | 创作工作台";welcome="你好！欢迎来到 N.U Studio";intro="选择一项任务。文件保存在这台电脑上。";create="创建新世界";hardware="了解电脑";games="查找游戏或安装文件";projects="我的游戏";playLearn="玩游戏和学习";moreTools="更多成人工具";lessTools="隐藏其他工具";pixel="像素工作室";adults="其他工具";languageSaveError="无法保存语言设置。";guide="使用指南";uninstall="卸载";footer="离线 • 无外部引擎 • 只读检查";missing="未找到所需文件：";created="项目文件夹已打开。"}
 hi = @{title="N.U Studio | रचनात्मक कार्यक्षेत्र";welcome="नमस्ते! N.U Studio में आपका स्वागत है";intro="एक काम चुनें। आपकी फ़ाइलें इसी कंप्यूटर पर रहेंगी।";create="नई दुनिया बनाएँ";hardware="कंप्यूटर की जानकारी";games="गेम या सेटअप फ़ाइल खोजें";projects="मेरे गेम";playLearn="खेलें और सीखें";moreTools="बड़ों के लिए और टूल";lessTools="अतिरिक्त टूल छिपाएँ";pixel="पिक्सेल कार्यशाला";adults="अतिरिक्त टूल";languageSaveError="भाषा सेटिंग सहेजी नहीं जा सकी।";guide="उपयोगकर्ता मार्गदर्शिका";uninstall="अनइंस्टॉल";footer="ऑफ़लाइन • बाहरी इंजन नहीं • केवल-पठन जाँच";missing="आवश्यक फ़ाइल नहीं मिली:";created="प्रोजेक्ट फ़ोल्डर खुल गया।"}
 es = @{title="N.U Studio | Espacio creativo";welcome="¡Hola! Bienvenido a N.U Studio";intro="Elige una tarea. Tus archivos permanecen en este equipo.";create="Crear un mundo nuevo";hardware="Conocer el equipo";games="Buscar juego o instalador";projects="Mis juegos";playLearn="Jugar y aprender";moreTools="Más herramientas para adultos";lessTools="Ocultar herramientas";pixel="Taller de píxeles";adults="Herramientas adicionales";languageSaveError="No se pudo guardar el idioma.";guide="Guía de usuario";uninstall="Desinstalar";footer="Sin conexión • Sin motor externo • Solo lectura";missing="No se encontró el archivo:";created="Carpeta de proyectos abierta."}
 pt = @{title="N.U Studio | Espaço criativo";welcome="Olá! Bem-vindo ao N.U Studio";intro="Escolha uma tarefa. Seus arquivos ficam neste computador.";create="Criar um mundo novo";hardware="Conhecer o computador";games="Encontrar jogo ou instalador";projects="Meus jogos";playLearn="Jogar e aprender";moreTools="Mais ferramentas para adultos";lessTools="Ocultar ferramentas";pixel="Oficina de pixels";adults="Ferramentas extras";languageSaveError="Não foi possível salvar o idioma.";guide="Guia do usuário";uninstall="Desinstalar";footer="Offline • Sem motor externo • Somente leitura";missing="Arquivo necessário não encontrado:";created="Pasta de projetos aberta."}
 fr = @{title="N.U Studio | Atelier créatif";welcome="Bonjour ! Bienvenue dans N.U Studio";intro="Choisissez une tâche. Vos fichiers restent sur cet ordinateur.";create="Créer un nouveau monde";hardware="Découvrir l’ordinateur";games="Trouver un jeu ou installateur";projects="Mes jeux";playLearn="Jouer et apprendre";moreTools="Outils supplémentaires pour adultes";lessTools="Masquer les outils";pixel="Atelier pixel";adults="Outils supplémentaires";languageSaveError="Impossible d’enregistrer la langue.";guide="Guide utilisateur";uninstall="Désinstaller";footer="Hors ligne • Sans moteur externe • Lecture seule";missing="Fichier requis introuvable :";created="Dossier de projets ouvert."}
 ar = @{title="N.U Studio | مساحة الإبداع";welcome="مرحباً! أهلاً بك في N.U Studio";intro="اختر مهمة. تبقى ملفاتك على هذا الكمبيوتر.";create="أنشئ عالماً جديداً";hardware="تعرّف على الكمبيوتر";games="ابحث عن لعبة أو ملف تثبيت";projects="ألعابي";playLearn="العب وتعلّم";moreTools="أدوات إضافية للكبار";lessTools="إخفاء الأدوات الإضافية";pixel="ورشة البكسل";adults="أدوات إضافية";languageSaveError="تعذر حفظ إعداد اللغة.";guide="دليل المستخدم";uninstall="إزالة التثبيت";footer="دون اتصال • بلا محرك خارجي • فحص للقراءة فقط";missing="الملف المطلوب غير موجود:";created="تم فتح مجلد المشاريع."}
}
$form = New-Object System.Windows.Forms.Form
$form.Text = $script:Words[$script:Lang].title
$iconPath = Join-Path $base "N.U-Studio.ico"
if (Test-Path -LiteralPath $iconPath) { try { $form.Icon = New-Object System.Drawing.Icon($iconPath) } catch { } }
$form.StartPosition = "CenterScreen"
$form.Size = New-Object System.Drawing.Size(920,580)
$form.MinimumSize = New-Object System.Drawing.Size(800,540)
$form.BackColor = [System.Drawing.Color]::FromArgb(17,27,43)
$form.ForeColor = [System.Drawing.Color]::White
$form.Font = New-Object System.Drawing.Font("Tahoma",10)
$form.RightToLeft = [System.Windows.Forms.RightToLeft]::No
$form.RightToLeftLayout = $false
$header = New-Object System.Windows.Forms.Label
$header.Location = New-Object System.Drawing.Point(28,22); $header.Size = New-Object System.Drawing.Size(860,45)
$header.Font = New-Object System.Drawing.Font("Tahoma",18,[System.Drawing.FontStyle]::Bold)
$header.ForeColor = [System.Drawing.Color]::FromArgb(120,220,180)
$header.Text = $script:Words[$script:Lang].welcome; $form.Controls.Add($header)
$intro = New-Object System.Windows.Forms.Label
$intro.Location = New-Object System.Drawing.Point(30,75); $intro.Size = New-Object System.Drawing.Size(860,35)
$intro.Text = $script:Words[$script:Lang].intro; $form.Controls.Add($intro)
$languagePicker = New-Object System.Windows.Forms.ComboBox
$languagePicker.DropDownStyle = "DropDownList"; $languagePicker.Location = New-Object System.Drawing.Point(30,120); $languagePicker.Size = New-Object System.Drawing.Size(210,30)
@("English","中文","हिन्दी","Español","Português","Français","فارسی","العربية") | ForEach-Object { [void]$languagePicker.Items.Add($_) }
$languagePicker.SelectedIndex = [Array]::IndexOf($script:LanguageCodes,$script:Lang); if ($languagePicker.SelectedIndex -lt 0) { $languagePicker.SelectedIndex = 0 }; $form.Controls.Add($languagePicker)
$panel = New-Object System.Windows.Forms.FlowLayoutPanel
$panel.Location = New-Object System.Drawing.Point(25,155); $panel.Size = New-Object System.Drawing.Size(850,210)
$panel.Anchor = "Top,Left,Right"; $panel.FlowDirection = "LeftToRight"; $panel.WrapContents = $false
$form.Controls.Add($panel)
$status = New-Object System.Windows.Forms.Label
$status.Location = New-Object System.Drawing.Point(30,485); $status.Size = New-Object System.Drawing.Size(850,25); $status.Anchor = "Bottom,Left,Right"
$status.ForeColor = [System.Drawing.Color]::FromArgb(120,220,180); $form.Controls.Add($status)
$moreButton = New-Object System.Windows.Forms.Button
$moreButton.Location = New-Object System.Drawing.Point(30,375); $moreButton.Size = New-Object System.Drawing.Size(260,38); $moreButton.Anchor = "Top,Left"
$moreButton.Text = $script:Words[$script:Lang].moreTools; $moreButton.Font = New-Object System.Drawing.Font("Tahoma",10,[System.Drawing.FontStyle]::Bold)
$moreButton.BackColor = [System.Drawing.Color]::FromArgb(220,232,240); $moreButton.FlatStyle = "Flat"; $form.Controls.Add($moreButton)
$adultPanel = New-Object System.Windows.Forms.FlowLayoutPanel
$adultPanel.Location = New-Object System.Drawing.Point(25,420); $adultPanel.Size = New-Object System.Drawing.Size(850,58); $adultPanel.Anchor = "Top,Left,Right"
$adultPanel.WrapContents = $false; $adultPanel.Visible = $false; $adultPanel.BackColor = [System.Drawing.Color]::FromArgb(29,45,65); $form.Controls.Add($adultPanel)
$adultLabel = New-Object System.Windows.Forms.Label
$adultLabel.Text = $script:Words[$script:Lang].adults; $adultLabel.ForeColor = [System.Drawing.Color]::White; $adultLabel.Width = 105; $adultLabel.Height = 45; $adultLabel.TextAlign = "MiddleCenter"; [void]$adultPanel.Controls.Add($adultLabel)
$footer = New-Object System.Windows.Forms.Label
$footer.Location = New-Object System.Drawing.Point(30,520); $footer.Size = New-Object System.Drawing.Size(850,25); $footer.Anchor = "Bottom,Left,Right"
$footer.Text = $script:Words[$script:Lang].footer; $footer.ForeColor = [System.Drawing.Color]::FromArgb(185,205,220); $form.Controls.Add($footer)

function New-CardImage($kind) {
 $bmp = New-Object System.Drawing.Bitmap(88,88)
 $g = [System.Drawing.Graphics]::FromImage($bmp)
 $g.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
 $bg = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(232,244,249))
 $g.FillEllipse($bg,4,4,80,80); $bg.Dispose()
 if ($kind -eq "create") {
  $handle = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(104,75,53),9)
  $handle.StartCap = [System.Drawing.Drawing2D.LineCap]::Round; $handle.EndCap = [System.Drawing.Drawing2D.LineCap]::Round
  $g.DrawLine($handle,25,65,60,28); $handle.Dispose()
  $tip = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(238,164,64))
  $pts = New-Object 'System.Drawing.Point[]' 3
  $pts[0] = New-Object System.Drawing.Point(56,24); $pts[1] = New-Object System.Drawing.Point(68,18); $pts[2] = New-Object System.Drawing.Point(62,34)
  $g.FillPolygon($tip,$pts); $tip.Dispose()
  $shine = New-Object System.Drawing.Pen([System.Drawing.Color]::White,3); $g.DrawLine($shine,29,60,54,34); $shine.Dispose()
 } elseif ($kind -eq "projects") {
  $folder = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(246,190,75))
  $pts = New-Object 'System.Drawing.Point[]' 6
  $pts[0] = New-Object System.Drawing.Point(14,28); $pts[1] = New-Object System.Drawing.Point(39,28); $pts[2] = New-Object System.Drawing.Point(47,37); $pts[3] = New-Object System.Drawing.Point(74,37); $pts[4] = New-Object System.Drawing.Point(70,67); $pts[5] = New-Object System.Drawing.Point(14,67)
  $g.FillPolygon($folder,$pts); $folder.Dispose()
  $edge = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(180,126,47),3); $g.DrawRectangle($edge,14,36,58,31); $edge.Dispose()
 } else {
  $pole = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(65,79,94),5); $g.DrawLine($pole,28,17,28,72); $pole.Dispose()
  $flag = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(70,184,119))
  $pts = New-Object 'System.Drawing.Point[]' 3
  $pts[0] = New-Object System.Drawing.Point(31,18); $pts[1] = New-Object System.Drawing.Point(69,29); $pts[2] = New-Object System.Drawing.Point(31,42)
  $g.FillPolygon($flag,$pts); $flag.Dispose()
  $ground = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(116,188,115)); $g.FillEllipse($ground,14,69,55,9); $ground.Dispose()
 }
 $g.Dispose()
 return $bmp
}
$script:CardButtons = @(); $script:CardImages = @(); $script:AdultButtons = @()
function Add-ActionCard($key,$kind,$action) {
 $b = New-Object System.Windows.Forms.Button
 $b.Text = $script:Words[$script:Lang][$key]; $b.Width = 265; $b.Height = 195; $b.Margin = New-Object System.Windows.Forms.Padding(7)
 $b.Font = New-Object System.Drawing.Font("Tahoma",12,[System.Drawing.FontStyle]::Bold)
 $b.BackColor = [System.Drawing.Color]::FromArgb(246,250,252); $b.ForeColor = [System.Drawing.Color]::FromArgb(35,65,90)
 $b.FlatStyle = "Flat"; $b.FlatAppearance.BorderColor = [System.Drawing.Color]::FromArgb(150,190,205)
 $img = New-CardImage $kind; $b.Image = $img; $b.ImageAlign = "TopCenter"; $b.TextImageRelation = "ImageAboveText"; $b.TextAlign = "BottomCenter"
 $b.Add_Click($action); [void]$panel.Controls.Add($b)
 $script:CardButtons += $b; $script:CardImages += $img
}
function Add-AdultButton($key,$action) {
 $b = New-Object System.Windows.Forms.Button
 $b.Text = $script:Words[$script:Lang][$key]; $b.Width = 132; $b.Height = 42; $b.Margin = New-Object System.Windows.Forms.Padding(3)
 $b.Font = New-Object System.Drawing.Font("Tahoma",9,[System.Drawing.FontStyle]::Bold)
 $b.BackColor = [System.Drawing.Color]::FromArgb(242,248,250); $b.ForeColor = [System.Drawing.Color]::FromArgb(35,65,90)
 $b.FlatStyle = "Flat"; $b.Add_Click($action); [void]$adultPanel.Controls.Add($b)
 $script:AdultButtons += $b
}
function Open-Local($relative,$acceptsLanguage=$false,$mode="") {
 $full = Join-Path $base $relative
 if (-not (Test-Path -LiteralPath $full)) { [System.Windows.Forms.MessageBox]::Show(($script:Words[$script:Lang].missing + " " + $relative),$script:Words[$script:Lang].title) | Out-Null; return }
 $extension = [System.IO.Path]::GetExtension($full).ToLowerInvariant()
 if ($extension -eq ".ps1") {
  $powershell = Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0\powershell.exe"
  $arguments = '-NoProfile -ExecutionPolicy Bypass -STA -File "' + $full + '"'
  if ($acceptsLanguage) { $arguments += ' -Language "' + $script:Lang + '"' }
  if (-not [string]::IsNullOrEmpty($mode)) { $arguments += ' -Mode "' + $mode + '"' }
  Start-Process -FilePath $powershell -ArgumentList $arguments
 } elseif ($extension -eq ".md" -or $extension -eq ".txt") {
  Start-Process -FilePath "notepad.exe" -ArgumentList ('"' + $full + '"')
 } else { Start-Process -FilePath $full }
}
Add-ActionCard "create" "create" { Open-Local "NU-Tiny-World.ps1" $true "Create" }
Add-ActionCard "projects" "projects" {
 $folder = Join-Path ([Environment]::GetFolderPath("MyDocuments")) "N.U Projects"
 if (-not (Test-Path -LiteralPath $folder)) { New-Item -ItemType Directory -Path $folder -Force | Out-Null }
 Start-Process -FilePath $folder; $status.Text = $script:Words[$script:Lang].created
}
Add-ActionCard "playLearn" "play" { Open-Local "NU-Tiny-World.ps1" $true "Play" }
Add-AdultButton "pixel" { Open-Local "NU-Pixel-Workshop.ps1" $true }
Add-AdultButton "hardware" { Open-Local "modules\NU-Hardware-Intelligence-GUI.ps1" $true }
Add-AdultButton "games" { Open-Local "modules\NU-Game-Discovery-GUI.ps1" $true }
Add-AdultButton "guide" { Open-Local "START-HERE.txt" }
Add-AdultButton "uninstall" { Open-Local "Uninstall.cmd" }
$moreButton.Add_Click({
 $adultPanel.Visible = -not $adultPanel.Visible
 if ($adultPanel.Visible) { $moreButton.Text = $script:Words[$script:Lang].lessTools }
 else { $moreButton.Text = $script:Words[$script:Lang].moreTools }
})
$languagePicker.Add_SelectedIndexChanged({
 $map = @("en","zh","hi","es","pt","fr","fa","ar")
 if ($languagePicker.SelectedIndex -lt 0) { return }
 $script:Lang = $map[$languagePicker.SelectedIndex]
 try { $script:Lang = Set-NULanguage $script:Lang }
 catch { $status.Text = $script:Words[$script:Lang].languageSaveError }
 $cardKeys = @("create","projects","playLearn")
 for ($i=0; $i -lt $script:CardButtons.Count; $i++) { $script:CardButtons[$i].Text = $script:Words[$script:Lang][$cardKeys[$i]] }
 $adultKeys = @("pixel","hardware","games","guide","uninstall")
 for ($i=0; $i -lt $script:AdultButtons.Count; $i++) { $script:AdultButtons[$i].Text = $script:Words[$script:Lang][$adultKeys[$i]] }
 $moreButton.Text = if ($adultPanel.Visible) { $script:Words[$script:Lang].lessTools } else { $script:Words[$script:Lang].moreTools }
 $adultLabel.Text = $script:Words[$script:Lang].adults
 if ($script:Lang -eq "fa" -or $script:Lang -eq "ar") { $form.RightToLeft = [System.Windows.Forms.RightToLeft]::Yes; $form.RightToLeftLayout = $true; $panel.RightToLeft = [System.Windows.Forms.RightToLeft]::Yes; $adultPanel.RightToLeft = [System.Windows.Forms.RightToLeft]::Yes }
 else { $form.RightToLeft = [System.Windows.Forms.RightToLeft]::No; $form.RightToLeftLayout = $false; $panel.RightToLeft = [System.Windows.Forms.RightToLeft]::No; $adultPanel.RightToLeft = [System.Windows.Forms.RightToLeft]::No }
 $form.Text = $script:Words[$script:Lang].title
 $header.Text = $script:Words[$script:Lang].welcome
 $intro.Text = $script:Words[$script:Lang].intro
 $footer.Text = $script:Words[$script:Lang].footer
})
$form.Add_FormClosed({ foreach ($img in $script:CardImages) { if ($img) { $img.Dispose() } } })
if ($SmokeTest) {
 $languagePicker.SelectedIndex = 6
 if ($script:Lang -ne "fa") { throw "Language picker did not switch the launcher to Persian." }
 $languagePicker.SelectedIndex = 0
 if ($script:Lang -ne "en") { throw "Language picker did not switch the launcher back to English." }
 foreach ($img in $script:CardImages) { if ($img) { $img.Dispose() } }
 $form.Dispose()
 exit 0
}
[void]$form.ShowDialog()
