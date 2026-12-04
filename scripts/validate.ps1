<#
.SYNOPSIS
    Runs the AXN validation suite from PowerShell.
    Uses Git Bash on Windows when available.
#>
[CmdletBinding()]
param()

$ErrorActionPreference = 'Stop'
$AxnRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path

$bashPath = Get-Command bash -CommandType Application -ErrorAction SilentlyContinue |
    Select-Object -First 1 -ExpandProperty Source
if ($env:OS -eq 'Windows_NT') {
    $gitPath = Get-Command git -CommandType Application -ErrorAction SilentlyContinue |
        Select-Object -First 1 -ExpandProperty Source
    if ($gitPath) {
        $gitBash = Join-Path (Split-Path -Parent $gitPath) '..\bin\bash.exe'
        if (Test-Path -LiteralPath $gitBash -PathType Leaf) {
            $bashPath = (Resolve-Path -LiteralPath $gitBash).Path
        }
    }
}

if (-not $bashPath) {
    throw 'Bash is required for AXN validation. On Windows, use Git for Windows with Git Bash.'
}

Push-Location -LiteralPath $AxnRoot
try {
    Write-Host "Running AXN validation via $bashPath"
    & $bashPath './scripts/validate.sh'
    $validationExit = $LASTEXITCODE
} finally {
    Pop-Location
}
exit $validationExit
