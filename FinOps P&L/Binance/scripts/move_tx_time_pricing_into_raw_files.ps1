param(
  [string]$Year = "2025"
)

$ErrorActionPreference = "Stop"

$base = "G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Binance\PNL 2025"

$months = @(
  "01. January",
  "02. February",
  "03. March",
  "04. April",
  "05. May",
  "06. June",
  "07. July",
  "08. August",
  "09. September",
  "10. October",
  "11. November",
  "12. December"
)

foreach ($m in $months) {
  $monthDir = Join-Path $base $m
  $src = Join-Path $monthDir "Transaction-Time-Pricing"
  $dst = Join-Path (Join-Path $monthDir "Raw Files") "Transaction-Time-Pricing"

  if (-not (Test-Path -LiteralPath $src)) {
    Write-Output ("SKIP (missing) " + $src)
    continue
  }

  New-Item -ItemType Directory -Force -Path $dst | Out-Null

  $items = Get-ChildItem -LiteralPath $src -Force
  foreach ($it in $items) {
    Move-Item -LiteralPath $it.FullName -Destination $dst -Force
  }

  Remove-Item -LiteralPath $src -Recurse -Force
  Write-Output ("MOVED " + $src + " -> " + $dst)
}

