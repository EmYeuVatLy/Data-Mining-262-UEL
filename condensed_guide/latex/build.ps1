$ErrorActionPreference = 'Stop'
$taskTexDirectory = Split-Path -Parent $MyInvocation.MyCommand.Path
$taskEngineCommand = Get-Command xelatex -ErrorAction SilentlyContinue
if ($taskEngineCommand) {
    $taskEngine = $taskEngineCommand.Source
} else {
    $taskEngine = Join-Path $env:LOCALAPPDATA 'Programs\MiKTeX\miktex\bin\x64\xelatex.exe'
    if (-not (Test-Path -LiteralPath $taskEngine)) {
        throw 'Can cai XeLaTeX (MiKTeX hoac TeX Live) de bien dich main.tex.'
    }
}
Push-Location -LiteralPath $taskTexDirectory
try {
    for ($taskPass = 1; $taskPass -le 3; $taskPass++) {
        & $taskEngine '-interaction=nonstopmode' '-halt-on-error' 'main.tex'
        if ($LASTEXITCODE -ne 0) { throw "XeLaTeX failed on pass $taskPass. See main.log." }
    }
    Write-Output (Join-Path $taskTexDirectory 'main.pdf')
} finally {
    Pop-Location
}
