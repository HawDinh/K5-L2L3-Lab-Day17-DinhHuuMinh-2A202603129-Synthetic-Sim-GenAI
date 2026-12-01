$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$env:PYTHONUTF8 = '1'
if (-not (Test-Path -LiteralPath '.venv/Scripts/python.exe')) {
    py -3.12 -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw 'Cannot create Python 3.12 environment' }
}
& './.venv/Scripts/python.exe' -m pip install -r requirements.txt
if ($LASTEXITCODE -ne 0) { throw 'Dependency installation failed' }
& './.venv/Scripts/python.exe' scripts/validate_submission.py
if ($LASTEXITCODE -ne 0) { throw 'Submission validation failed' }
& './.venv/Scripts/python.exe' scripts/label_ai.py --resume ai_images/boxes.xml
if ($LASTEXITCODE -ne 0) { throw 'Label editor generation failed' }
Write-Host 'Ready. Open out/label_ai.html to inspect or adjust annotations.'
