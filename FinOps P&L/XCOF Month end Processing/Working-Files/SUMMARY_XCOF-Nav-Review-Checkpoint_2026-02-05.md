---
Type: SUMMARY
Purpose: Checkpoint summary for January 2026 XCOF NAV review build
Date: 2026-02-05
Status: Working
---

**XBTO Crypto Opportunities Fund (XCOF) Net Asset Value (NAV) Review Checkpoint**

# ❯ Checkpoint summary
This file captures the current build state and references for the January 2026 XCOF NAV review workbook.

## Current artifacts
- **Workbook** `G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\Jan Nav Review Jan 2026 V56.xlsx`.
- **README** `G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Review\2026\Crypto Notebook Review\DOCUMENTATION_XCOF-Nav-Review-README_2026-02-05.md`.
- **NAV packages** `G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Jan\`.

## Key build state
- **SubRed tab** refreshed from Investor Capital Roll History for January 2026 with columns H to K set to User to populate.
- **Nav Fund Token Quantities** includes NAV Market Value (Base) in column I pulled from Nav Base Asset Quantity using Fund, Currency, and Account Name.
- **Nav Base Asset Quantity** uses row aligned Key mapping in column K.
- **XBTO Portal column M** pulls NAV Quantity from Nav Fund Token Quantities column E using Fund, Currency, and Account Name.
- **XBTO Portal column N** pulls NAV Market Value (Base) from Nav Fund Token Quantities column I using the same keys.

## Manual updates
- **User edits** were applied after this checkpoint and should be merged into the next version before further automation.

## Monthly account statement extraction (recurring)
Each month after NAV packages arrive, extract the Account Statement PDF from each fund zip and copy to `G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Reports\Account Statements\`.

**Naming convention:** `YYYYMM XCOF [Fund Name] Account Statement.PDF`

**Six funds:**
- XCOF Original
- XCOF Trend USD
- XCOF Trend ETH
- XCOF Trend SOL
- XCOF Trend BTC
- XCOF DH BTC

**Source:** `G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\[Year]\[Month]\` (zip files contain `Account Statement.PDF` inside)

**Status for Jan 2026:** All 6 account statements copied on 2026-02-09.

## Monthly fee file generation (recurring)
Each month after the Nav Review workbook is finalized, generate the fee file from the Fees Summary sheet and save to `G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF Fees\`.

**Naming convention:**
- Non-quarterly months (Jan, Feb, Apr, May, Jul, Aug, Oct, Nov): `YYYYMM XCOF Management Fees.xlsx`
- Quarterly months (Mar, Jun, Sep, Dec): `YYYYMM XCOF Management & Performance Fees.xlsx`

**Data sources (from Nav Review workbook):**
- **Fees Summary sheet:** Fund, Currency, Management Fee, Performance Fee per fund
- **Check tab (row 3-8, col J):** FX conversion rates (BTC, ETH, SOL to USD)

**Structure (MIF payable sheet):**
- Rows 1-7: Header + 6 fund management fee liability rows (AccountId, Account Name, Fund, Balance in Currency, Currency, ABSVALUE, Conversion Rate, Balance in USD, LCY Balance)
- Row 9: Fireblocks Description header
- Rows 10-15: Fireblocks management fee payment lines (description, fund, amount, currency)
- Quarterly files add performance fee liability rows and a second Fireblocks Description section for performance fees

**Fixed account IDs:** Original=1996, DH BTC=2279, Trend USD=2658, Trend BTC=3054, Trend ETH=3157, Trend SOL=3055

**Script:** `c:\Users\DanPeterson\temp_build_fees.py` (update PERIOD, PERIOD_LABEL, IS_QUARTERLY each month)

**Status for Jan 2026:** Management fee file generated on 2026-02-09.

## Next actions
- **Merge manual edits** into the latest workbook and save a new version.
- **Validate mappings** for Account Name coverage in the Key and Mapping tabs.
- **Refresh sources** when any new NAV package arrives.
- **Extract account statements** from NAV packages each month (see section above).
