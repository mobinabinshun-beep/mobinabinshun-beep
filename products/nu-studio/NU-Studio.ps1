# N.U Studio Starter 0.1.0 - Windows PowerShell 2.0 compatible launcher
$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
[System.Windows.Forms.Application]::EnableVisualStyles()
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$script:LanguageCodes = @("en","zh","hi","es","pt","fr","fa","ar")
$script:LanguagePath = Join-Path (Join-Path $env:LOCALAPPDATA "N.U") "language.txt"
$script:Lang = "en"
if (Test-Path -LiteralPath $script:LanguagePath) {
 try {
  $savedLanguage = ([System.IO.File]::ReadAllText($script:LanguagePath,[System.Text.Encoding]::UTF8)).Trim()
  if ($script:LanguageCodes -contains $savedLanguage) { $script:Lang = $savedLanguage }
 } catch { $script:Lang = "en" }
}
$env:NU_STUDIO_LANGUAGE = $script:Lang
$script:Words = @{
 fa = @{title="N.U Studio | میزکار خلاقیت";welcome="سلام! به میزکار N.U خوش آمدی";intro="یک کار را انتخاب کن. فایل‌های تو روی همین رایانه می‌مانند.";create="✎ نقاشی و ساخت شخصیت و دنیا";hardware="▣ شناخت رایانه";games="⌕ پیدا کردن بازی و فایل نصب";projects="▤ پروژه‌های من";guide="؟ راهنمای استفاده";uninstall="حذف برنامه";footer="آفلاین • بدون موتور خارجی • ابزارهای بررسی فقط‌خواندنی";missing="فایل لازم پیدا نشد:";created="پوشهٔ پروژه‌ها باز شد."}
 en = @{title="N.U Studio | Creative Workbench";welcome="Hello! Welcome to N.U Studio";intro="Choose one task. Your files stay on this computer.";create="✎ Draw characters and build a world";hardware="▣ Know your computer";games="⌕ Find a game or setup file";projects="▤ My projects";guide="? User guide";uninstall="Uninstall";footer="Offline • No external engine • Read-only inspection";missing="Required file was not found:";created="Project folder opened."}
 zh = @{title="N.U Studio | 创作工作台";welcome="你好！欢迎来到 N.U Studio";intro="选择一项任务。文件保存在这台电脑上。";create="✎ 绘制角色并创造世界";hardware="▣ 了解电脑";games="⌕ 查找游戏或安装文件";projects="▤ 我的项目";guide="? 使用指南";uninstall="卸载";footer="离线 • 无外部引擎 • 只读检查";missing="未找到所需文件：";created="项目文件夹已打开。"}
 hi = @{title="N.U Studio | रचनात्मक कार्यक्षेत्र";welcome="नमस्ते! N.U Studio में आपका स्वागत है";intro="एक काम चुनें। आपकी फ़ाइलें इसी कंप्यूटर पर रहेंगी।";create="✎ पात्र बनाएँ और दुनिया रचें";hardware="▣ कंप्यूटर की जानकारी";games="⌕ गेम या सेटअप फ़ाइल खोजें";projects="▤ मेरे प्रोजेक्ट";guide="? उपयोगकर्ता मार्गदर्शिका";uninstall="अनइंस्टॉल";footer="ऑफ़लाइन • बाहरी इंजन नहीं • केवल-पठन जाँच";missing="आवश्यक फ़ाइल नहीं मिली:";created="प्रोजेक्ट फ़ोल्डर खुल गया।"}
 es = @{title="N.U Studio | Espacio creativo";welcome="¡Hola! Bienvenido a N.U Studio";intro="Elige una tarea. Tus archivos permanecen en este equipo.";create="✎ Dibujar personajes y crear mundos";hardware="▣ Conocer el equipo";games="⌕ Buscar juego o instalador";projects="▤ Mis proyectos";guide="? Guía de usuario";uninstall="Desinstalar";footer="Sin conexión • Sin motor externo • Solo lectura";missing="No se encontró el archivo:";created="Carpeta de proyectos abierta."}
 pt = @{title="N.U Studio | Espaço criativo";welcome="Olá! Bem-vindo ao N.U Studio";intro="Escolha uma tarefa. Seus arquivos ficam neste computador.";create="✎ Desenhar personagens e criar mundos";hardware="▣ Conhecer o computador";games="⌕ Encontrar jogo ou instalador";projects="▤ Meus projetos";guide="? Guia do usuário";uninstall="Desinstalar";footer="Offline • Sem motor externo • Somente leitura";missing="Arquivo necessário não encontrado:";created="Pasta de projetos aberta."}
 fr = @{title="N.U Studio | Atelier créatif";welcome="Bonjour ! Bienvenue dans N.U Studio";intro="Choisissez une tâche. Vos fichiers restent sur cet ordinateur.";create="✎ Dessiner des personnages et créer un monde";hardware="▣ Découvrir l’ordinateur";games="⌕ Trouver un jeu ou installateur";projects="▤ Mes projets";guide="? Guide utilisateur";uninstall="Désinstaller";footer="Hors ligne • Sans moteur externe • Lecture seule";missing="Fichier requis introuvable :";created="Dossier de projets ouvert."}
 ar = @{title="N.U Studio | مساحة الإبداع";welcome="مرحباً! أهلاً بك في N.U Studio";intro="اختر مهمة. تبقى ملفاتك على هذا الكمبيوتر.";create="✎ ارسم الشخصيات واصنع عالماً";hardware="▣ تعرّف على الكمبيوتر";games="⌕ ابحث عن لعبة أو ملف تثبيت";projects="▤ مشاريعي";guide="؟ دليل المستخدم";uninstall="إزالة التثبيت";footer="دون اتصال • بلا محرك خارجي • فحص للقراءة فقط";missing="الملف المطلوب غير موجود:";created="تم فتح مجلد المشاريع."}
}
$form = New-Object System.Windows.Forms.Form
$form.Text = $script:Words[$script:Lang].title
$iconPath = Join-Path $base "N.U-Studio.ico"
if (Test-Path -LiteralPath $iconPath) { try { $form.Icon = New-Object System.Drawing.Icon($iconPath) } catch { } }
$form.StartPosition = "CenterScreen"
$form.Size = New-Object System.Drawing.Size(760,590)
$form.MinimumSize = New-Object System.Drawing.Size(650,520)
$form.BackColor = [System.Drawing.Color]::FromArgb(17,27,43)
$form.ForeColor = [System.Drawing.Color]::White
$form.Font = New-Object System.Drawing.Font("Tahoma",10)
$form.RightToLeft = [System.Windows.Forms.RightToLeft]::No
$form.RightToLeftLayout = $false
$header = New-Object System.Windows.Forms.Label
$header.Location = New-Object System.Drawing.Point(28,22); $header.Size = New-Object System.Drawing.Size(680,45)
$header.Font = New-Object System.Drawing.Font("Tahoma",18,[System.Drawing.FontStyle]::Bold)
$header.ForeColor = [System.Drawing.Color]::FromArgb(120,220,180)
$header.Text = $script:Words[$script:Lang].welcome; $form.Controls.Add($header)
$intro = New-Object System.Windows.Forms.Label
$intro.Location = New-Object System.Drawing.Point(30,75); $intro.Size = New-Object System.Drawing.Size(680,35)
$intro.Text = $script:Words[$script:Lang].intro; $form.Controls.Add($intro)
$lang = New-Object System.Windows.Forms.ComboBox
$lang.DropDownStyle = "DropDownList"; $lang.Location = New-Object System.Drawing.Point(30,120); $lang.Size = New-Object System.Drawing.Size(210,30)
@("🇬🇧 English","🇨🇳 中文","🇮🇳 हिन्दी","🇪🇸 Español","🇧🇷 Português","🇫🇷 Français","🇮🇷 فارسی","🇸🇦 العربية") | ForEach-Object { [void]$lang.Items.Add($_) }
$lang.SelectedIndex = [Array]::IndexOf($script:LanguageCodes,$script:Lang); if ($lang.SelectedIndex -lt 0) { $lang.SelectedIndex = 0 }; $form.Controls.Add($lang)
$panel = New-Object System.Windows.Forms.FlowLayoutPanel
$panel.Location = New-Object System.Drawing.Point(25,165); $panel.Size = New-Object System.Drawing.Size(700,300)
$panel.Anchor = "Top,Bottom,Left,Right"; $panel.FlowDirection = "LeftToRight"; $panel.WrapContents = $true; $panel.AutoScroll = $true
$form.Controls.Add($panel)
function Add-ActionButton($text,$action) {
 $b = New-Object System.Windows.Forms.Button
 $b.Text = $text; $b.Width = 315; $b.Height = 88; $b.Margin = New-Object System.Windows.Forms.Padding(5,5,5,5)
 $b.Font = New-Object System.Drawing.Font("Tahoma",12,[System.Drawing.FontStyle]::Bold)
 $b.BackColor = [System.Drawing.Color]::FromArgb(242,248,250); $b.ForeColor = [System.Drawing.Color]::FromArgb(35,65,90)
 $b.FlatStyle = "Flat"; $b.FlatAppearance.BorderColor = [System.Drawing.Color]::FromArgb(150,190,205)
 $b.Add_Click($action); [void]$panel.Controls.Add($b); $script:ActionButtons += $b
}
$script:ActionButtons = @()
$status = New-Object System.Windows.Forms.Label
$status.Location = New-Object System.Drawing.Point(30,480); $status.Size = New-Object System.Drawing.Size(680,28); $status.Anchor = "Bottom,Left,Right"
$status.ForeColor = [System.Drawing.Color]::FromArgb(120,220,180); $form.Controls.Add($status)
$footer = New-Object System.Windows.Forms.Label
$footer.Location = New-Object System.Drawing.Point(30,520); $footer.Size = New-Object System.Drawing.Size(680,25); $footer.Anchor = "Bottom,Left,Right"
$footer.Text = $script:Words[$script:Lang].footer; $form.Controls.Add($footer)
function Open-Local($relative,$acceptsLanguage=$false) {
 $full = Join-Path $base $relative
 if (-not (Test-Path -LiteralPath $full)) { [System.Windows.Forms.MessageBox]::Show(($script:Words[$script:Lang].missing + " " + $relative),"N.U Studio") | Out-Null; return }
 $extension = [System.IO.Path]::GetExtension($full).ToLowerInvariant()
 if ($extension -eq ".ps1") {
  $powershell = Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0\powershell.exe"
  $arguments = '-NoProfile -ExecutionPolicy Bypass -STA -File "' + $full + '"'
  if ($acceptsLanguage) { $arguments += ' -Language "' + $script:Lang + '"' }
  Start-Process -FilePath $powershell -ArgumentList $arguments
 }
 elseif ($extension -eq ".md") { Start-Process -FilePath "notepad.exe" -ArgumentList ('"' + $full + '"' ) }
 else { Start-Process -FilePath $full }
}
Add-ActionButton $script:Words[$script:Lang].create { Open-Local "NU-Pixel-Workshop.ps1" $true }
Add-ActionButton $script:Words[$script:Lang].hardware { Open-Local "modules\NU-Hardware-Intelligence-GUI.ps1" $true }
Add-ActionButton $script:Words[$script:Lang].games { Open-Local "modules\NU-Game-Discovery-GUI.ps1" }
Add-ActionButton $script:Words[$script:Lang].projects {
 $folder = Join-Path $env:USERPROFILE "Documents\N.U Projects"
 if (-not (Test-Path -LiteralPath $folder)) { New-Item -ItemType Directory -Path $folder -Force | Out-Null }
 Start-Process -FilePath $folder; $status.Text = $script:Words[$script:Lang].created
}
Add-ActionButton $script:Words[$script:Lang].guide { Open-Local "USER-GUIDE-fa.md" }
Add-ActionButton $script:Words[$script:Lang].uninstall { Open-Local "Uninstall.cmd" }
$lang.Add_SelectedIndexChanged({
 $map = @("en","zh","hi","es","pt","fr","fa","ar")
 $script:Lang = $map[$lang.SelectedIndex]
 $env:NU_STUDIO_LANGUAGE = $script:Lang
 try {
  $languageFolder = Split-Path -Parent $script:LanguagePath
  if (-not (Test-Path -LiteralPath $languageFolder)) { New-Item -ItemType Directory -Path $languageFolder -Force | Out-Null }
  [System.IO.File]::WriteAllText($script:LanguagePath,$script:Lang,(New-Object System.Text.UTF8Encoding($true)))
 } catch { $status.Text = "Language preference could not be saved." }
 $keys = @("create","hardware","games","projects","guide","uninstall")
 for ($i=0; $i -lt $script:ActionButtons.Count; $i++) { $script:ActionButtons[$i].Text = $script:Words[$script:Lang][$keys[$i]] }
 if ($script:Lang -eq "fa" -or $script:Lang -eq "ar") { $form.RightToLeft = [System.Windows.Forms.RightToLeft]::Yes; $form.RightToLeftLayout = $true } else { $form.RightToLeft = [System.Windows.Forms.RightToLeft]::No; $form.RightToLeftLayout = $false }
 $form.Text = $script:Words[$script:Lang].title
 $header.Text = $script:Words[$script:Lang].welcome
 $intro.Text = $script:Words[$script:Lang].intro
 $footer.Text = $script:Words[$script:Lang].footer
})
[void]$form.ShowDialog()
