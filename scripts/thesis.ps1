# thesis.ps1 - Windows PowerShell 一鍵啟動 thesis_env
if (Get-Command conda -ErrorAction SilentlyContinue) {
    conda activate "$env:USERPROFILE\.venvs\thesis_env"
} elseif (Test-Path "$env:USERPROFILE\.venvs\thesis_env\Scripts\Activate.ps1") {
    & "$env:USERPROFILE\.venvs\thesis_env\Scripts\Activate.ps1"
}
$env:PYTHONDONTWRITEBYTECODE = "1"
$pyVer = & python -c "import platform; print(platform.python_version())" 2>$null
if (-not $pyVer) { $pyVer = "3.13.18" }
Write-Host "[thesis_env] Activated Python $pyVer environment (PYTHONDONTWRITEBYTECODE=1)" -ForegroundColor Green
