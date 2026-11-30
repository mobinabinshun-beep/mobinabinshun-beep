# N.U Hardware Inventory 0.2
param([string]$OutputPath = "")
# Read-only WMI inventory for Windows 7+ / Windows PowerShell.
# No network access, no admin requirement, no registry/driver/system changes.
# Output: NU-Hardware-Report.txt on the current user's Desktop.

$ErrorActionPreference = "Continue"
if ([string]::IsNullOrEmpty($OutputPath)) { $OutputPath = Join-Path ([Environment]::GetFolderPath("Desktop")) "NU-Hardware-Report.txt" }
$reportDirectory = Split-Path -Parent $OutputPath
if (-not (Test-Path $reportDirectory)) { New-Item -ItemType Directory -Path $reportDirectory -Force | Out-Null }

function Get-SafeValue($Value) {
  if ($null -eq $Value -or [string]::IsNullOrEmpty([string]$Value)) { return "نامشخص" }
  return [string]$Value
}

function Add-Section($Title, $Lines) {
  $script:Report.Add("")
  $script:Report.Add("=== " + $Title + " ===")
  foreach ($line in $Lines) { $script:Report.Add([string]$line) }
}

$Report = New-Object System.Collections.ArrayList
[void]$Report.Add("N.U Hardware Inventory 0.1")
[void]$Report.Add("زمان تهیه گزارش: " + (Get-Date -Format "yyyy-MM-dd HH:mm:ss"))
[void]$Report.Add("این گزارش فقط‌خواندنی است؛ اطلاعات ممکن است توسط WMI ناقص گزارش شوند.")

try {
  $os = Get-WmiObject Win32_OperatingSystem
  $osLines = @(
    "سیستم عامل: " + (Get-SafeValue $os.Caption),
    "نسخه: " + (Get-SafeValue $os.Version),
    "معماری سیستم عامل: " + (Get-SafeValue $os.OSArchitecture),
    "آخرین راه‌اندازی: " + (Get-SafeValue $os.LastBootUpTime)
  )
  Add-Section "سیستم عامل" $osLines
} catch { Add-Section "سیستم عامل" @("خواندن اطلاعات ناموفق بود: " + $_.Exception.Message) }

try {
  $processors = @(Get-WmiObject Win32_Processor)
  $cpuLines = @()
  foreach ($cpu in $processors) {
    $cpuLines += "پردازنده: " + (Get-SafeValue $cpu.Name)
    $cpuLines += "هسته‌ها: " + (Get-SafeValue $cpu.NumberOfCores)
    $cpuLines += "پردازنده‌های منطقی: " + (Get-SafeValue $cpu.NumberOfLogicalProcessors)
    $cpuLines += "حداکثر سرعت گزارش‌شده (MHz): " + (Get-SafeValue $cpu.MaxClockSpeed)
  }
  Add-Section "پردازنده" $cpuLines
} catch { Add-Section "پردازنده" @("خواندن اطلاعات ناموفق بود: " + $_.Exception.Message) }

try {
  $modules = @(Get-WmiObject Win32_PhysicalMemory)
  $totalBytes = 0
  $ramLines = @()
  foreach ($module in $modules) {
    if ($module.Capacity) { $totalBytes += [double]$module.Capacity }
    $ramLines += ("ماژول: " + (Get-SafeValue $module.DeviceLocator) + " | ظرفیت: " + (Get-SafeValue $module.Capacity) + " bytes | سرعت: " + (Get-SafeValue $module.Speed) + " MHz")
  }
  if ($totalBytes -gt 0) { $ramLines += ("مجموع RAM نصب‌شده: " + [Math]::Round($totalBytes / 1GB, 2) + " GB") }
  Add-Section "حافظه RAM" $ramLines
} catch { Add-Section "حافظه RAM" @("خواندن اطلاعات ناموفق بود: " + $_.Exception.Message) }

try {
  $videos = @(Get-WmiObject Win32_VideoController)
  $gpuLines = @()
  foreach ($gpu in $videos) {
    $gpuLines += "نام: " + (Get-SafeValue $gpu.Name)
    $gpuLines += "درایور: " + (Get-SafeValue $gpu.DriverVersion)
    $gpuLines += "تاریخ درایور: " + (Get-SafeValue $gpu.DriverDate)
    if ($gpu.AdapterRAM) { $gpuLines += "حافظهٔ گزارش‌شده: " + [Math]::Round(([double]$gpu.AdapterRAM / 1MB), 0) + " MB" }
    $gpuLines += "وضعیت: " + (Get-SafeValue $gpu.Status)
  }
  Add-Section "گرافیک و درایور نمایشگر" $gpuLines
} catch { Add-Section "گرافیک و درایور نمایشگر" @("خواندن اطلاعات ناموفق بود: " + $_.Exception.Message) }

try {
  $disks = @(Get-WmiObject Win32_DiskDrive)
  $diskLines = @()
  foreach ($disk in $disks) {
    $diskLines += "مدل: " + (Get-SafeValue $disk.Model) + " | ظرفیت: " + (Get-SafeValue $disk.Size) + " bytes | رابط: " + (Get-SafeValue $disk.InterfaceType)
  }
  Add-Section "دیسک‌های فیزیکی" $diskLines
} catch { Add-Section "دیسک‌های فیزیکی" @("خواندن اطلاعات ناموفق بود: " + $_.Exception.Message) }

try {
  $volumes = @(Get-WmiObject Win32_LogicalDisk -Filter "DriveType=3")
  $volumeLines = @()
  foreach ($volume in $volumes) {
    $freeGB = "نامشخص"
    $sizeGB = "نامشخص"
    if ($volume.FreeSpace) { $freeGB = [Math]::Round(([double]$volume.FreeSpace / 1GB), 2).ToString() + " GB" }
    if ($volume.Size) { $sizeGB = [Math]::Round(([double]$volume.Size / 1GB), 2).ToString() + " GB" }
    $volumeLines += ($volume.DeviceID + " | کل: " + $sizeGB + " | آزاد: " + $freeGB)
  }
  Add-Section "فضای درایوها" $volumeLines
} catch { Add-Section "فضای درایوها" @("خواندن اطلاعات ناموفق بود: " + $_.Exception.Message) }

$desktop = [Environment]::GetFolderPath("Desktop")
if ([string]::IsNullOrEmpty($OutputPath)) { if ([string]::IsNullOrEmpty($desktop)) { $desktop = $env:TEMP }; $OutputPath = Join-Path $desktop "NU-Hardware-Report.txt" }
$outputDirectory = Split-Path -Parent $OutputPath
if (-not (Test-Path $outputDirectory)) { New-Item -ItemType Directory -Path $outputDirectory -Force | Out-Null }
try {
  $Report | Out-File -FilePath $OutputPath -Encoding UTF8
  Write-Host ""
  Write-Host "گزارش N.U ساخته شد:"
  Write-Host $OutputPath
  Write-Host "این فایل را پیش از اشتراک‌گذاری بازبینی کن و اطلاعات خصوصی را حذف کن."
} catch {
  Write-Host "ذخیرهٔ گزارش ناموفق بود: " $_.Exception.Message
  exit 2
}
