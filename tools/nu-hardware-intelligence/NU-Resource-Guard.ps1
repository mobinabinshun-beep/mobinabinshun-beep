# N.U Resource Guard — conservative process launcher for Windows 7 / PowerShell 2.0
# This prototype changes only the launched process priority and (optionally) CPU affinity.
# It does NOT cap RAM, GPU usage, temperature, FPS, draw distance, NPCs, or game internals.
# No services, drivers, registry, startup, or persistent power settings are changed.
param(
  [Parameter(Mandatory=$true)][string]$Target,
  [string]$Arguments = "",
  [ValidateSet("BelowNormal","Normal","Idle")][string]$Priority = "BelowNormal",
  [int]$MaxCpuCores = 0,
  [int]$MonitorSeconds = 0
)
$ErrorActionPreference = "Stop"
if (-not (Test-Path -LiteralPath $Target -PathType Leaf)) {
  Write-Error "Target executable not found: $Target"
  exit 2
}
if ($MaxCpuCores -lt 0) { Write-Error "MaxCpuCores cannot be negative."; exit 2 }
$available = [Environment]::ProcessorCount
if ($MaxCpuCores -gt $available) { $MaxCpuCores = $available }
try {
  $p = Start-Process -FilePath $Target -ArgumentList $Arguments -PassThru
  Start-Sleep -Milliseconds 500
  $p.Refresh()
  if ($p.HasExited) { Write-Host "Target exited before policy could be applied."; exit 3 }
  $p.PriorityClass = $Priority
  if ($MaxCpuCores -gt 0 -and $available -gt 1) {
    $mask = [int64]0
    $count = [Math]::Min($MaxCpuCores, $available)
    for ($i=0; $i -lt $count; $i++) { $mask = $mask -bor ([int64]1 -shl $i) }
    $p.ProcessorAffinity = [IntPtr]$mask
  }
  Write-Host ("N.U Resource Guard: PID " + $p.Id + " | Priority " + $Priority)
  if ($MaxCpuCores -gt 0) { Write-Host ("CPU affinity limited to first " + $MaxCpuCores + " logical processor(s).") }
  Write-Host "This is not a hard CPU/RAM/GPU/temperature limiter."
  if ($MonitorSeconds -gt 0) {
    $end = (Get-Date).AddSeconds($MonitorSeconds)
    while ((Get-Date) -lt $end) {
      $p.Refresh()
      if ($p.HasExited) { break }
      try {
        $cpu = [Math]::Round($p.CPU,1)
        $ws = [Math]::Round($p.WorkingSet64/1MB,0)
        Write-Host ((Get-Date -Format "HH:mm:ss") + " CPU-time(s)=" + $cpu + " WorkingSet(MB)=" + $ws)
      } catch {}
      Start-Sleep -Seconds 2
    }
  }
  Write-Host "Guard finished. Close the target normally. No persistent system settings were changed."
} catch {
  Write-Error ("Could not launch/apply process policy: " + $_.Exception.Message)
  exit 4
}
