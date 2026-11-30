# N.U Hardware Intelligence 0.2 - Visual shell (Windows PowerShell 2.0+)
# Read-only UI. Delegates inventory to NU-Hardware-Inventory.ps1.
$ErrorActionPreference = "Stop"
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
[System.Windows.Forms.Application]::EnableVisualStyles()
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$inventory = Join-Path $base "NU-Hardware-Inventory.ps1"
if (-not (Test-Path $inventory)) { [System.Windows.Forms.MessageBox]::Show("فایل بررسی رایانه پیدا نشد. همه فایل‌ها را در یک پوشه نگه دار.","N.U") | Out-Null; exit 1 }
$form = New-Object System.Windows.Forms.Form
$form.Text = "N.U | شناخت رایانه"; $form.StartPosition = "CenterScreen"; $form.Size = New-Object System.Drawing.Size(760,620); $form.MinimumSize = New-Object System.Drawing.Size(620,500)
$form.Font = New-Object System.Drawing.Font("Tahoma",10); $form.BackColor = [System.Drawing.Color]::FromArgb(245,248,252); $form.RightToLeft = [System.Windows.Forms.RightToLeft]::Yes; $form.RightToLeftLayout = $true
$header = New-Object System.Windows.Forms.Label; $header.Text = "سلام! بیا رایانه‌ات را بشناسیم"; $header.Font = New-Object System.Drawing.Font("Tahoma",17,[System.Drawing.FontStyle]::Bold); $header.ForeColor = [System.Drawing.Color]::FromArgb(25,65,105); $header.Location = New-Object System.Drawing.Point(22,18); $header.Size = New-Object System.Drawing.Size(700,42); $form.Controls.Add($header)
$intro = New-Object System.Windows.Forms.Label; $intro.Text = "این بررسی فقط اطلاعات را می‌خواند؛ درایورها و تنظیمات ویندوز را تغییر نمی‌دهد."; $intro.Location = New-Object System.Drawing.Point(26,68); $intro.Size = New-Object System.Drawing.Size(690,32); $form.Controls.Add($intro)
$run = New-Object System.Windows.Forms.Button; $run.Text = "بررسی رایانه"; $run.Font = New-Object System.Drawing.Font("Tahoma",12,[System.Drawing.FontStyle]::Bold); $run.Location = New-Object System.Drawing.Point(26,112); $run.Size = New-Object System.Drawing.Size(210,48); $run.BackColor = [System.Drawing.Color]::FromArgb(40,120,190); $run.ForeColor = [System.Drawing.Color]::White; $run.FlatStyle = "Flat"; $form.Controls.Add($run)
$save = New-Object System.Windows.Forms.Button; $save.Text = "باز کردن گزارش"; $save.Location = New-Object System.Drawing.Point(250,112); $save.Size = New-Object System.Drawing.Size(190,48); $save.Enabled = $false; $form.Controls.Add($save)
$help = New-Object System.Windows.Forms.Button; $help.Text = "این برنامه چه می‌کند؟"; $help.Location = New-Object System.Drawing.Point(454,112); $help.Size = New-Object System.Drawing.Size(250,48); $form.Controls.Add($help)
$status = New-Object System.Windows.Forms.Label; $status.Text = "برای شروع، دکمهٔ بررسی رایانه را بزن."; $status.Location = New-Object System.Drawing.Point(28,174); $status.Size = New-Object System.Drawing.Size(680,28); $form.Controls.Add($status)
$view = New-Object System.Windows.Forms.TextBox; $view.Multiline = $true; $view.ReadOnly = $true; $view.ScrollBars = "Both"; $view.WordWrap = $false; $view.Font = New-Object System.Drawing.Font("Tahoma",10); $view.Location = New-Object System.Drawing.Point(26,210); $view.Size = New-Object System.Drawing.Size(690,330); $view.Anchor = "Top,Bottom,Left,Right"; $view.BackColor = [System.Drawing.Color]::White
$nl = [Environment]::NewLine; $view.Text = "گزارش هنوز ساخته نشده است." + $nl + $nl + "۱) بررسی رایانه را انتخاب کن." + $nl + "۲) منتظر بمان تا بررسی تمام شود." + $nl + "۳) گزارش را بخوان و پیش از فرستادن، اطلاعات خصوصی را بررسی کن."; $form.Controls.Add($view)
$foot = New-Object System.Windows.Forms.Label; $foot.Text = "N.U از داشته‌هایت محافظت می‌کند. این نسخه فقط‌خواندنی و آفلاین است."; $foot.Location = New-Object System.Drawing.Point(28,550); $foot.Size = New-Object System.Drawing.Size(680,25); $foot.Anchor = "Bottom,Left,Right"; $form.Controls.Add($foot)
$reportPath = Join-Path ([Environment]::GetFolderPath("Desktop")) "NU-Hardware-Report.txt"
$run.Add_Click({
 $run.Enabled = $false; $save.Enabled = $false; $status.Text = "در حال شناخت قطعات رایانه... لطفاً صبر کن."; $view.Text = "در حال بررسی پردازنده، حافظه، گرافیک و فضای دیسک..."; $form.Refresh()
 try {
  $exe = Join-Path $env:SystemRoot "System32\WindowsPowerShell\v1.0\powershell.exe"; if (-not (Test-Path $exe)) { $exe = "powershell.exe" }
  $procArgs = '-NoProfile -ExecutionPolicy Bypass -File "' + $inventory + '"'
  $p = Start-Process -FilePath $exe -ArgumentList $procArgs -Wait -PassThru -WindowStyle Hidden
  if (Test-Path $reportPath) { $view.Text = [System.IO.File]::ReadAllText($reportPath,[System.Text.Encoding]::UTF8); $status.Text = "بررسی تمام شد. گزارش روی Desktop ذخیره شد."; $save.Enabled = $true }
  else { $view.Text = "گزارش ساخته نشد. فضای خالی دیسک و اجازهٔ نوشتن روی Desktop را بررسی کن."; $status.Text = "ذخیرهٔ گزارش انجام نشد." }
 } catch { $view.Text = "بررسی کامل نشد:" + $nl + $_.Exception.Message; $status.Text = "نیاز به بررسی" }
 $run.Enabled = $true
})
$save.Add_Click({ if (Test-Path $reportPath) { Start-Process -FilePath "notepad.exe" -ArgumentList ('"' + $reportPath + '"' ) } })
$help.Add_Click({ [System.Windows.Forms.MessageBox]::Show("این نسخه فقط مشخصات رایانه را می‌خواند و گزارش متنی می‌سازد." + $nl + "هیچ درایوری نصب یا حذف نمی‌شود. اینترنت لازم نیست." + $nl + "پیش از فرستادن گزارش، اطلاعات خصوصی احتمالی را بررسی کن.","راهنمای N.U") | Out-Null })
[void]$form.ShowDialog()