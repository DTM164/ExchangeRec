param(
  [Parameter(Mandatory=$true)]
  [string]$Month,

  [int]$OutVersion = 13,

  [switch]$ForceTxSlice,

  [switch]$SkipReconcile
)

$ErrorActionPreference = "Stop"

# Resolve repo root from this script location:
# .../FinOps P&L/Binance/modular/modules/run_qw.ps1 -> repo root is 4 levels up.
$repoRoot = Resolve-Path (Join-Path $PSScriptRoot "..\\..\\..\\..")
$pipeline = Join-Path $PSScriptRoot "run_quantity_walk_pipeline.py"

if (-not (Test-Path $pipeline)) {
  throw "Missing pipeline script: $pipeline"
}

Write-Host "[INFO] RepoRoot: $repoRoot"
Write-Host "[INFO] Pipeline: $pipeline"
Write-Host "[INFO] Month: $Month | OutVersion: $OutVersion | ForceTxSlice: $ForceTxSlice | SkipReconcile: $SkipReconcile"

$args = @(
  $pipeline,
  "--month", $Month,
  "--out-version", "$OutVersion"
)

if ($ForceTxSlice) { $args += "--force-tx-slice" }
if ($SkipReconcile) { $args += "--skip-reconcile" }

Push-Location $repoRoot
try {
  python @args
} finally {
  Pop-Location
}

