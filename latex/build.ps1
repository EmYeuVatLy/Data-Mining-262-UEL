$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
  for ($pass = 1; $pass -le 3; $pass++) {
    & xelatex -interaction=nonstopmode -halt-on-error main.tex
    if ($LASTEXITCODE -ne 0) { throw "LaTeX failed, pass $pass" }
  }
  $dest = Join-Path $PSScriptRoot '..\pdf\Tong_on_Khai_pha_du_lieu_BMA4002.pdf'
  Copy-Item -LiteralPath (Join-Path $PSScriptRoot 'main.pdf') -Destination $dest -Force
} finally { Pop-Location }
