# Canton validator rewards pull - handoff instructions

Please run this from a machine/network that is already whitelisted for Canton Scan API.

## Objective

Pull total rewards for this validator and return monthly totals plus round-level detail:

`xbto-validator-1::12209b9741b4de98a57f93948b5f4a2911aa13a789b822eb215ef4c4b54060b0e0d3`

## Prerequisites

- Python 3.10+ installed
- Network egress IP is whitelisted for mainnet Scan API
- Access to this script file:
  - `FinOps P&L/canton_scan_rewards.py`

## Quick connectivity check

Open this URL in browser (from same machine/network):

`https://scan.sv-1.global.canton.network.sync.global/api/scan/v0/scans`

- If JSON appears: access is working.
- If `403 Forbidden`: IP is not effectively whitelisted from this route.

## Run command

From repo root:

```bash
python "FinOps P&L/canton_scan_rewards.py" --party "xbto-validator-1::12209b9741b4de98a57f93948b5f4a2911aa13a789b822eb215ef4c4b54060b0e0d3" --base-url "https://scan.sv-1.global.canton.network.sync.global/api/scan/v0" --out-dir "FinOps P&L" --prefix "xbto_validator_1"
```

## Expected output files

- `FinOps P&L/xbto_validator_1_monthly.csv`
- `FinOps P&L/xbto_validator_1_details.csv`

## What to send back

Please send both CSV files above.

## Troubleshooting

- `HTTP 403`: whitelisting path/IP mismatch.
- `Proxy 407`: proxy credentials/authentication issue before Scan API call.
- If very large dataset: test first with `--max-pages 5`, then rerun without limit.

