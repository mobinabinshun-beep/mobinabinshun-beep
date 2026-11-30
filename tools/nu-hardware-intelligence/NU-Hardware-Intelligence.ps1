# N.U Hardware Intelligence — offline, read-only inventory
# Windows 7 / PowerShell 2.0 syntax target. No system changes are made.
$ErrorActionPreference = "Continue"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$stamp = Get-Date -Format "yyyyMMdd-HHmmss"
$out = Join-Path $root ("reports\HWI-" + $stamp)
New-Item -ItemType Directory -Path $out -Force | Out-Null
$report = Join-Path $out "hardware-report.txt"
function Read-Wmi($name) {
  try { return @(Get-WmiObject -Class $name -ErrorAction Stop) }
  catch { Add-Content -Path $report -Value ("WMI unavailable: " + $name); return @() }
}
function Line($s) { Add-Content -Path $report -Value $s -Encoding UTF8 }
$os = Read-Wmi "Win32_OperatingSystem"
$board = Read-Wmi "Win32_BaseBoard"
$cpu = Read-Wmi "Win32_Processor"
$gpu = Read-Wmi "Win32_VideoController"
$ram = Read-Wmi "Win32_PhysicalMemory"
$pnp = Read-Wmi "Win32_PnPEntity"
$drivers = Read-Wmi "Win32_PnPSignedDriver"
$disks = Read-Wmi "Win32_DiskDrive"
Line "N.U Hardware Intelligence — OFFLINE READ-ONLY REPORT"
Line ("Generated: " + (Get-Date -Format u))
Line "No driver, registry, service, startup, or power setting was changed."
if ($os.Count) {
  Line ("OS: " + $os[0].Caption + " | Version: " + $os[0].Version + " | Architecture: " + $os[0].OSArchitecture)
} else { Line "OS: Unavailable" }
foreach ($x in $board) { Line ("Baseboard: " + $x.Manufacturer + " | " + $x.Product + " | " + $x.Version) }
foreach ($x in $cpu) { Line ("CPU: " + $x.Name + " | Cores=" + $x.NumberOfCores + " | Logical=" + $x.NumberOfLogicalProcessors) }
foreach ($x in $gpu) { Line ("GPU: " + $x.Name + " | Driver=" + $x.DriverVersion + " | Date=" + $x.DriverDate + " | Status=" + $x.Status) }
$total = 0
foreach ($x in $ram) { $n=[double]$x.Capacity; $total += $n; Line ("RAM module: " + [math]::Round($n/1MB,0) + " MB | " + $x.Speed + " MHz") }
Line ("Physical RAM total: " + [math]::Round($total/1GB,2) + " GB")
foreach ($x in $disks) { Line ("Disk: " + $x.Model + " | " + [math]::Round(([double]$x.Size)/1GB,1) + " GB | " + $x.Status) }
$bad = @($pnp | Where-Object { $_.ConfigManagerErrorCode -ne $null -and $_.ConfigManagerErrorCode -ne 0 })
Line ("PnP devices: " + $pnp.Count + " | Devices with non-zero error code: " + $bad.Count)
foreach ($x in $bad) { Line ("DEVICE ERROR: " + $x.Name + " | Code=" + $x.ConfigManagerErrorCode + " | ID=" + $x.PNPDeviceID) }
if ($os.Count -and $os[0].OSArchitecture -match "32") { Line "ACTION: This is a 32-bit OS. Select x86 drivers only." }
elseif ($os.Count -and $os[0].OSArchitecture -match "64") { Line "ACTION: This is a 64-bit OS. Select x64 drivers unless vendor says otherwise." }
else { Line "ACTION: OS architecture unknown. Do not select a driver yet." }
Line "DRIVER POLICY: Match exact hardware ID, OS version, architecture, INF support, signature, and provenance."
Line "OPTIMIZATION: This version is report-only. No automatic tweaks are applied."
Line "LIMITATION: WMI is diagnostic evidence, not a benchmark or driver compatibility guarantee."
try { $pnp | Select-Object Name,Manufacturer,PNPDeviceID,ConfigManagerErrorCode,Status | Export-Csv (Join-Path $out "pnp-devices.csv") -NoTypeInformation -Encoding UTF8 } catch {}
try { $drivers | Select-Object DeviceName,Manufacturer,DriverProviderName,DriverVersion,DriverDate,InfName,IsSigned,DeviceID | Export-Csv (Join-Path $out "signed-drivers.csv") -NoTypeInformation -Encoding UTF8 } catch {}
Write-Host "Finished. No system settings changed. Report: $out"
