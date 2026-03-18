if ($MyInvocation.InvocationName -ne '.') {
    Write-Host 'Please dot-source ./activate.ps1 instead of executing it.'
    exit 1
}

$ProjectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
$env:PATH = "$ProjectRoot\bin;$env:PATH"

if ($env:VENV_DIR -and (Test-Path "$env:VENV_DIR\Scripts\Activate.ps1")) {
    . "$env:VENV_DIR\Scripts\Activate.ps1"
} elseif (Test-Path "$ProjectRoot\.venv\Scripts\Activate.ps1") {
    . "$ProjectRoot\.venv\Scripts\Activate.ps1"
} elseif (Test-Path "$ProjectRoot\venv\Scripts\Activate.ps1") {
    . "$ProjectRoot\venv\Scripts\Activate.ps1"
}

if (Test-Path "$ProjectRoot\bin\setup-completions.ps1") {
    . "$ProjectRoot\bin\setup-completions.ps1"
}
