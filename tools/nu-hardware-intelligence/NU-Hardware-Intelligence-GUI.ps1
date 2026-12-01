# N.U Hardware Intelligence 0.2 - Visual shell (Windows PowerShell 2.0+)
param([string]$Language = $env:NU_STUDIO_LANGUAGE)
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$languageContextPath = Join-Path $scriptDir "NU-LanguageContext.ps1"
if (-not (Test-Path -LiteralPath $languageContextPath)) { $languageContextPath = Join-Path $scriptDir "..\..\products\nu-studio\modules\NU-LanguageContext.ps1" }
if (-not (Test-Path -LiteralPath $languageContextPath)) { throw "N.U language context module is missing." }
. $languageContextPath
$script:Language = Get-NULanguage $Language
# Read-only UI. Delegates inventory to NU-Hardware-Inventory.ps1.
$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
[System.Windows.Forms.Application]::EnableVisualStyles()
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$inventory = Join-Path $base "NU-Hardware-Inventory.ps1"
if (-not (Test-Path $inventory)) { [System.Windows.Forms.MessageBox]::Show("The inventory script was not found. Keep all files in one folder.","N.U") | Out-Null; exit 1 }
$form = New-Object System.Windows.Forms.Form
$form.Text = "N.U | شناخت رایانه"; $form.StartPosition = "CenterScreen"; $form.Size = New-Object System.Drawing.Size(760,620); $form.MinimumSize = New-Object System.Drawing.Size(620,500)
$form.Font = New-Object System.Drawing.Font("Tahoma",10); $form.BackColor = [System.Drawing.Color]::FromArgb(245,248,252); $form.RightToLeft = [System.Windows.Forms.RightToLeft]::Yes; $form.RightToLeftLayout = $true
$header = New-Object System.Windows.Forms.Label; $header.Text = "سلام! بیا رایانه‌ات را بشناسیم"; $header.Font = New-Object System.Drawing.Font("Tahoma",17,[System.Drawing.FontStyle]::Bold); $header.ForeColor = [System.Drawing.Color]::FromArgb(25,65,105); $header.Location = New-Object System.Drawing.Point(22,18); $header.Size = New-Object System.Drawing.Size(410,42); $form.Controls.Add($header)
$intro = New-Object System.Windows.Forms.Label; $intro.Text = "این بررسی فقط اطلاعات را می‌خواند؛ درایورها و تنظیمات ویندوز را تغییر نمی‌دهد."; $intro.Location = New-Object System.Drawing.Point(26,68); $intro.Size = New-Object System.Drawing.Size(690,32); $form.Controls.Add($intro)
$run = New-Object System.Windows.Forms.Button; $run.Text = "بررسی رایانه"; $run.Font = New-Object System.Drawing.Font("Tahoma",12,[System.Drawing.FontStyle]::Bold); $run.Location = New-Object System.Drawing.Point(26,112); $run.Size = New-Object System.Drawing.Size(210,48); $run.BackColor = [System.Drawing.Color]::FromArgb(40,120,190); $run.ForeColor = [System.Drawing.Color]::White; $run.FlatStyle = "Flat"; $form.Controls.Add($run)
$save = New-Object System.Windows.Forms.Button; $save.Text = "باز کردن گزارش"; $save.Location = New-Object System.Drawing.Point(250,112); $save.Size = New-Object System.Drawing.Size(190,48); $save.Enabled = $false; $form.Controls.Add($save)
$help = New-Object System.Windows.Forms.Button; $help.Text = "این برنامه چه می‌کند؟"; $help.Location = New-Object System.Drawing.Point(454,112); $help.Size = New-Object System.Drawing.Size(250,48); $form.Controls.Add($help)
$status = New-Object System.Windows.Forms.Label; $status.Text = "برای شروع، دکمهٔ بررسی رایانه را بزن."; $status.Location = New-Object System.Drawing.Point(28,174); $status.Size = New-Object System.Drawing.Size(680,28); $form.Controls.Add($status)
$view = New-Object System.Windows.Forms.TextBox; $view.Multiline = $true; $view.ReadOnly = $true; $view.ScrollBars = "Both"; $view.WordWrap = $false; $view.Font = New-Object System.Drawing.Font("Tahoma",10); $view.Location = New-Object System.Drawing.Point(26,210); $view.Size = New-Object System.Drawing.Size(690,330); $view.Anchor = "Top,Bottom,Left,Right"; $view.BackColor = [System.Drawing.Color]::White
$nl = [Environment]::NewLine; $view.Text = "گزارش هنوز ساخته نشده است." + $nl + $nl + "۱) بررسی رایانه را انتخاب کن." + $nl + "۲) منتظر بمان تا بررسی تمام شود." + $nl + "۳) گزارش را بخوان و پیش از فرستادن، اطلاعات خصوصی را بررسی کن."; $form.Controls.Add($view)
$foot = New-Object System.Windows.Forms.Label; $foot.Text = "N.U از داشته‌هایت محافظت می‌کند. این نسخه فقط‌خواندنی و آفلاین است."; $foot.Location = New-Object System.Drawing.Point(28,550); $foot.Size = New-Object System.Drawing.Size(680,25); $foot.Anchor = "Bottom,Left,Right"; $form.Controls.Add($foot)

# Local UI strings: no translation engine, network, or runtime translation work.
$script:Language = "en"
if (@("en","zh","hi","es","pt","fr","fa","ar") -contains $Language) { $script:Language = $Language }
$script:Strings = @{
 en = @{name="🇬🇧 English"; title="N.U | Know your PC"; header="Hello! Let's get to know your computer"; intro="This check only reads information; it does not change drivers or Windows settings."; run="Scan computer"; save="Open report"; help="What does this app do?"; status="Press Scan computer to begin."; waiting="Checking computer hardware... Please wait."; working="Checking processor, memory, graphics and disk space..."; done="Scan complete. Report saved to Desktop."; missing="Report was not created. Check disk space and Desktop write access."; fail="Could not complete scan:"; footer="N.U protects what you have. This version is offline and read-only."; empty="No report has been created yet."; step1="1) Select Scan computer."; step2="2) Wait for the scan to finish."; step3="3) Review the report and check for private information before sharing."; helpText="This version reads computer specifications and creates a text report. No drivers are installed or removed. Internet is not required. Review private information before sharing."; need="Attention required"; language="Language" }
 zh = @{name="🇨🇳 中文"; title="N.U | 认识你的电脑"; header="你好！让我们了解你的电脑"; intro="此检查仅读取信息，不会更改驱动程序或 Windows 设置。"; run="检查电脑"; save="打开报告"; help="此程序有什么作用？"; status="点击检查电脑开始。"; waiting="正在识别电脑硬件…请稍候。"; working="正在检查处理器、内存、显卡和磁盘空间…"; done="检查完成。报告已保存到桌面。"; missing="未能生成报告。请检查磁盘空间和桌面写入权限。"; fail="检查未能完成："; footer="N.U 保护你已有的一切。此版本离线运行且仅读取信息。"; empty="尚未生成报告。"; step1="1）点击检查电脑。"; step2="2）等待检查完成。"; step3="3）阅读报告，分享前请检查私人信息。"; helpText="此版本只读取电脑配置并生成文本报告。不会安装或删除驱动程序。无需联网。分享前请检查私人信息。"; need="需要注意"; language="语言" }
 hi = @{name="🇮🇳 हिन्दी"; title="N.U | अपने कंप्यूटर को जानें"; header="नमस्ते! आइए आपके कंप्यूटर को जानें"; intro="यह जाँच केवल जानकारी पढ़ती है; ड्राइवर या Windows सेटिंग नहीं बदलती।"; run="कंप्यूटर जाँचें"; save="रिपोर्ट खोलें"; help="यह ऐप क्या करता है?"; status="शुरू करने के लिए कंप्यूटर जाँचें दबाएँ।"; waiting="हार्डवेयर की जाँच हो रही है… कृपया प्रतीक्षा करें।"; working="प्रोसेसर, मेमोरी, ग्राफिक्स और डिस्क की जाँच…"; done="जाँच पूरी हुई। रिपोर्ट डेस्कटॉप पर सहेजी गई।"; missing="रिपोर्ट नहीं बनी। डिस्क स्थान और डेस्कटॉप अनुमति जाँचें।"; fail="जाँच पूरी नहीं हो सकी:"; footer="N.U आपकी चीज़ों की रक्षा करता है। यह संस्करण ऑफ़लाइन और केवल-पठन है।"; empty="अभी कोई रिपोर्ट नहीं बनी है।"; step1="1) कंप्यूटर जाँचें चुनें।"; step2="2) जाँच पूरी होने तक प्रतीक्षा करें।"; step3="3) रिपोर्ट पढ़ें और साझा करने से पहले निजी जानकारी जाँचें।"; helpText="यह संस्करण केवल कंप्यूटर की जानकारी पढ़कर टेक्स्ट रिपोर्ट बनाता है। ड्राइवर इंस्टॉल या हटाए नहीं जाते। इंटरनेट आवश्यक नहीं। साझा करने से पहले निजी जानकारी जाँचें।"; need="ध्यान आवश्यक"; language="भाषा" }
 es = @{name="🇪🇸 Español"; title="N.U | Conoce tu PC"; header="¡Hola! Vamos a conocer tu ordenador"; intro="Esta comprobación solo lee información; no cambia controladores ni ajustes de Windows."; run="Analizar equipo"; save="Abrir informe"; help="¿Qué hace esta aplicación?"; status="Pulsa Analizar equipo para empezar."; waiting="Analizando el hardware... Espera, por favor."; working="Comprobando procesador, memoria, gráficos y disco..."; done="Análisis terminado. Informe guardado en el Escritorio."; missing="No se creó el informe. Comprueba el espacio y los permisos del Escritorio."; fail="No se pudo completar el análisis:"; footer="N.U protege lo que tienes. Esta versión funciona sin conexión y solo lee datos."; empty="Todavía no hay ningún informe."; step1="1) Pulsa Analizar equipo."; step2="2) Espera a que termine."; step3="3) Lee el informe y revisa los datos privados antes de compartirlo."; helpText="Esta versión solo lee las especificaciones y crea un informe de texto. No instala ni elimina controladores. No necesita Internet. Revisa los datos privados antes de compartirlo."; need="Se necesita atención"; language="Idioma" }
 pt = @{name="🇵🇹 Português"; title="N.U | Conheça o seu PC"; header="Olá! Vamos conhecer o seu computador"; intro="Esta verificação apenas lê informações; não altera drivers nem definições do Windows."; run="Verificar computador"; save="Abrir relatório"; help="O que faz esta aplicação?"; status="Prima Verificar computador para começar."; waiting="A verificar o hardware... Aguarde."; working="A verificar processador, memória, gráficos e disco..."; done="Verificação concluída. Relatório guardado no Ambiente de Trabalho."; missing="O relatório não foi criado. Verifique o espaço e as permissões."; fail="Não foi possível concluir a verificação:"; footer="N.U protege o que tem. Esta versão é offline e apenas de leitura."; empty="Ainda não foi criado nenhum relatório."; step1="1) Selecione Verificar computador."; step2="2) Aguarde a conclusão."; step3="3) Leia o relatório e verifique os dados privados antes de partilhar."; helpText="Esta versão apenas lê as especificações e cria um relatório de texto. Não instala nem remove drivers. Não precisa de Internet. Verifique os dados privados antes de partilhar."; need="Atenção necessária"; language="Idioma" }
 fr = @{name="🇫🇷 Français"; title="N.U | Découvrir votre PC"; header="Bonjour ! Découvrons votre ordinateur"; intro="Cette vérification lit uniquement les informations ; elle ne modifie ni pilotes ni paramètres Windows."; run="Analyser l’ordinateur"; save="Ouvrir le rapport"; help="Que fait cette application ?"; status="Cliquez sur Analyser l’ordinateur pour commencer."; waiting="Analyse du matériel... Veuillez patienter."; working="Vérification du processeur, de la mémoire, du graphique et du disque..."; done="Analyse terminée. Rapport enregistré sur le Bureau."; missing="Rapport non créé. Vérifiez l’espace disque et les droits du Bureau."; fail="L’analyse n’a pas abouti :"; footer="N.U protège ce que vous possédez. Cette version est hors ligne et en lecture seule."; empty="Aucun rapport n’a encore été créé."; step1="1) Cliquez sur Analyser l’ordinateur."; step2="2) Attendez la fin de l’analyse."; step3="3) Lisez le rapport et vérifiez les données privées avant de le partager."; helpText="Cette version lit les caractéristiques du PC et crée un rapport texte. Elle n’installe ni ne supprime de pilotes. Internet n’est pas nécessaire. Vérifiez les données privées avant le partage."; need="Attention requise"; language="Langue" }
 fa = @{name="🇮🇷 فارسی"; title="N.U | شناخت رایانه"; header="سلام! بیا رایانه‌ات را بشناسیم"; intro="این بررسی فقط اطلاعات را می‌خواند؛ درایورها و تنظیمات ویندوز را تغییر نمی‌دهد."; run="بررسی رایانه"; save="باز کردن گزارش"; help="این برنامه چه می‌کند؟"; status="برای شروع، دکمهٔ بررسی رایانه را بزن."; waiting="در حال شناخت قطعات رایانه... لطفاً صبر کن."; working="در حال بررسی پردازنده، حافظه، گرافیک و فضای دیسک..."; done="بررسی تمام شد. گزارش روی Desktop ذخیره شد."; missing="گزارش ساخته نشد. فضای دیسک و اجازهٔ نوشتن روی Desktop را بررسی کن."; fail="بررسی کامل نشد:"; footer="N.U از داشته‌هایت محافظت می‌کند. این نسخه فقط‌خواندنی و آفلاین است."; empty="گزارش هنوز ساخته نشده است."; step1="۱) بررسی رایانه را انتخاب کن."; step2="۲) منتظر بمان تا بررسی تمام شود."; step3="۳) گزارش را بخوان و پیش از فرستادن، اطلاعات خصوصی را بررسی کن."; helpText="این نسخه فقط مشخصات رایانه را می‌خواند و گزارش متنی می‌سازد. هیچ درایوری نصب یا حذف نمی‌شود. اینترنت لازم نیست. پیش از فرستادن گزارش، اطلاعات خصوصی را بررسی کن."; need="نیاز به بررسی"; language="زبان" }
 ar = @{name="🇸🇦 العربية"; title="N.U | تعرّف على حاسوبك"; header="مرحباً! لنتعرّف على حاسوبك"; intro="هذا الفحص يقرأ المعلومات فقط؛ ولا يغيّر برامج التشغيل أو إعدادات Windows."; run="فحص الكمبيوتر"; save="فتح التقرير"; help="ماذا يفعل هذا التطبيق؟"; status="اضغط على فحص الكمبيوتر للبدء."; waiting="جارٍ فحص مكونات الجهاز... يرجى الانتظار."; working="جارٍ فحص المعالج والذاكرة والرسوميات ومساحة القرص..."; done="اكتمل الفحص. حُفظ التقرير على سطح المكتب."; missing="لم يُنشأ التقرير. تحقق من مساحة القرص وأذونات سطح المكتب."; fail="تعذر إكمال الفحص:"; footer="N.U يحمي ما تملكه. هذا الإصدار يعمل دون اتصال وبوضع القراءة فقط."; empty="لم يتم إنشاء تقرير بعد."; step1="1) اختر فحص الكمبيوتر."; step2="2) انتظر حتى يكتمل الفحص."; step3="3) راجع التقرير وتحقق من المعلومات الخاصة قبل مشاركته."; helpText="هذا الإصدار يقرأ مواصفات الكمبيوتر وينشئ تقريراً نصياً فقط. لا يثبت برامج التشغيل ولا يزيلها. لا يحتاج إلى الإنترنت. راجع المعلومات الخاصة قبل المشاركة."; need="يلزم الانتباه"; language="اللغة" }
}
function Set-Language([string]$code) {
 $script:Language = $code
 $s = $script:Strings[$code]
 $form.Text = $s.title; $header.Text = $s.header; $intro.Text = $s.intro
 $run.Text = $s.run; $save.Text = $s.save; $help.Text = $s.help
 $status.Text = $s.status; $foot.Text = $s.footer
 if ($code -eq "fa" -or $code -eq "ar") { $form.RightToLeft = [System.Windows.Forms.RightToLeft]::Yes; $form.RightToLeftLayout = $true }
 else { $form.RightToLeft = [System.Windows.Forms.RightToLeft]::No; $form.RightToLeftLayout = $false }
 $view.Text = $s.empty + $nl + $nl + $s.step1 + $nl + $s.step2 + $nl + $s.step3
}
$languageLabel = New-Object System.Windows.Forms.Label
$languageLabel.Text = "Language"; $languageLabel.Location = New-Object System.Drawing.Point(440,18); $languageLabel.Size = New-Object System.Drawing.Size(80,25); $form.Controls.Add($languageLabel)
$languageBox = New-Object System.Windows.Forms.ComboBox
$languageBox.DropDownStyle = [System.Windows.Forms.ComboBoxStyle]::DropDownList
$languageBox.Location = New-Object System.Drawing.Point(520,16); $languageBox.Size = New-Object System.Drawing.Size(195,28)
$languageBox.Items.AddRange([object[]]@("🇬🇧 English","🇨🇳 中文","🇮🇳 हिन्दी","🇪🇸 Español","🇵🇹 Português","🇫🇷 Français","🇮🇷 فارسی","🇸🇦 العربية"))
$form.Controls.Add($languageBox)
$languageCodes = @("en","zh","hi","es","pt","fr","fa","ar")
$languageBox.SelectedIndex = [Array]::IndexOf($languageCodes,$script:Language)
if ($languageBox.SelectedIndex -lt 0) { $languageBox.SelectedIndex = 0 }
$languageBox.Add_SelectedIndexChanged({
 $codes = @("en","zh","hi","es","pt","fr","fa","ar")
 $languageLabel.Text = $script:Strings[$codes[$languageBox.SelectedIndex]].language
 Set-Language $codes[$languageBox.SelectedIndex]
})

$reportPath = ""
$run.Add_Click({
 $run.Enabled = $false; $save.Enabled = $false; $s = $script:Strings[$script:Language]; $status.Text = $s.waiting; $view.Text = $s.working; $reportPath = Join-Path ([Environment]::GetFolderPath("Desktop")) ("NU-Hardware-Report-" + (Get-Date -Format "yyyyMMdd-HHmmss") + ".txt"); $form.Refresh()
 try {
  $exe = Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0\powershell.exe"; if (-not (Test-Path $exe)) { $exe = "powershell.exe" }
  $procArgs = '-NoProfile -ExecutionPolicy Bypass -File "' + $inventory + '" -OutputPath "' + $reportPath + '" -Language "' + $script:Language + '"'
  $p = Start-Process -FilePath $exe -ArgumentList $procArgs -Wait -PassThru -WindowStyle Hidden
  if (($p.ExitCode -eq 0) -and (Test-Path $reportPath)) { $view.Text = [System.IO.File]::ReadAllText($reportPath,[System.Text.Encoding]::UTF8); $status.Text = $s.done; $save.Enabled = $true }
  elseif (Test-Path $reportPath) { $view.Text = [System.IO.File]::ReadAllText($reportPath,[System.Text.Encoding]::UTF8); $status.Text = $s.fail + " Exit code: " + $p.ExitCode }
  else { $view.Text = $s.missing + $nl + "Exit code: " + $p.ExitCode; $status.Text = $s.need }
 } catch { $view.Text = $s.fail + $nl + $_.Exception.Message; $status.Text = $s.need }
 $run.Enabled = $true
})
$save.Add_Click({ if (Test-Path $reportPath) { Start-Process -FilePath "notepad.exe" -ArgumentList ('"' + $reportPath + '"' ) } })
$help.Add_Click({ $s = $script:Strings[$script:Language]; [System.Windows.Forms.MessageBox]::Show($s.helpText,"N.U") | Out-Null })
$languageLabel.Text = $script:Strings[$script:Language].language
Set-Language $script:Language
[void]$form.ShowDialog()