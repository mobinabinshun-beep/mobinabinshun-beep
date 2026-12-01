# N.U shared language context — Windows PowerShell 2.0 compatible
# This file owns language-code validation, per-user persistence and child-process propagation.
$script:NULanguageCodes = @("en","zh","hi","es","pt","fr","fa","ar")
$script:NULanguagePath = $null
if (-not [string]::IsNullOrEmpty($env:LOCALAPPDATA)) {
  $script:NULanguagePath = Join-Path (Join-Path $env:LOCALAPPDATA "N.U") "language.txt"
}

function Test-NULanguage([string]$Language) {
  if ([string]::IsNullOrEmpty($Language)) { return $false }
  return ($script:NULanguageCodes -contains $Language)
}

function Get-NULanguage([string]$Requested = "") {
  $selected = "en"
  if (Test-NULanguage $Requested) {
    $selected = $Requested
  }
  elseif (Test-NULanguage $env:NU_STUDIO_LANGUAGE) {
    $selected = $env:NU_STUDIO_LANGUAGE
  }
  else {
    $hasSavedLanguage = $false
    if (-not [string]::IsNullOrEmpty($script:NULanguagePath) -and (Test-Path -LiteralPath $script:NULanguagePath)) {
      try {
        $saved = ([System.IO.File]::ReadAllText($script:NULanguagePath,[System.Text.Encoding]::UTF8)).Trim()
        if (Test-NULanguage $saved) { $selected = $saved; $hasSavedLanguage = $true }
      } catch { $hasSavedLanguage = $false }
    }
    if (-not $hasSavedLanguage) {
      try {
        $osLanguage = [System.Globalization.CultureInfo]::CurrentUICulture.TwoLetterISOLanguageName
        if (Test-NULanguage $osLanguage) { $selected = $osLanguage }
      } catch { $selected = "en" }
    }
  }
  $env:NU_STUDIO_LANGUAGE = $selected
  return $selected
}

function Set-NULanguage([string]$Language) {
  if (-not (Test-NULanguage $Language)) { throw "Unsupported N.U language code." }
  if ([string]::IsNullOrEmpty($script:NULanguagePath)) { throw "LocalAppData is not available; language preference was not saved." }
  $folder = Split-Path -Parent $script:NULanguagePath
  if (-not (Test-Path -LiteralPath $folder)) { New-Item -ItemType Directory -Path $folder -Force | Out-Null }
  [System.IO.File]::WriteAllText($script:NULanguagePath,$Language,(New-Object System.Text.UTF8Encoding($true)))
  $env:NU_STUDIO_LANGUAGE = $Language
  return $Language
}

function Set-NUChildLanguage([string]$Language) {
  if (-not (Test-NULanguage $Language)) { throw "Unsupported N.U language code." }
  $env:NU_STUDIO_LANGUAGE = $Language
  return $Language
}
