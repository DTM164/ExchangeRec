import math

dep_rate = 0.2125
opex_ratio = 25483 / 450000  # 5.66% - renovation cost as % of purchase price, one-time in purchase year
std_ded = 15750
utah_ongoing_dep = 22654
utah_opex = 25483
rental_per_house = 48000
down_pct = 0.10
fed_tax_rate = 0.32
nol_utilization = 0.80
living_expenses = 36000  # aggressive: ~3K/mo personal expenses
mort_rate = 0.07
mort_term = 30
prop_tax_rate = 0.013
insurance = 4000
reno_cost = 40000
w2_base = 198000  # 180K * 1.10 for 2026 (180K is 2025 base)
w2_growth = 0.10
cg_base = 10000
cg_growth = 0.50

def annual_mortgage(price, down_frac):
    principal = price * (1 - down_frac)
    pmt = principal * mort_rate / (1 - (1 + mort_rate)**(-mort_term))
    return pmt + price * prop_tax_rate + insurance

cash = 30000
nol_balance = 0
purchases = []
properties = [(2024, 500000, 0)]

# HELOC params
heloc_appreciation = 0.22  # conservative (half of Utah's 44%)
heloc_ltv = 0.90
heloc_rate = 0.09
heloc_draws = {}  # yr -> amount drawn
heloc_available = {}  # yr -> max available

# Utah HELOC: 155K arriving in 2026, available for 2027 deal
utah_heloc = 155000
total_heloc_drawn = 0
annual_heloc_interest = 0

for yr_idx, yr in enumerate([2026, 2027, 2028, 2029, 2030]):
    w2 = round(w2_base * ((1 + w2_growth) ** yr_idx), 0)
    cg = round(cg_base * ((1 + cg_growth) ** yr_idx), 0)
    interest = 254

    num_renting = 0
    existing_rental_cf = 0
    for (yb, pr, mp) in properties:
        if yr >= yb + 1 or (yb == 2024 and yr >= 2026):
            num_renting += 1
            existing_rental_cf += rental_per_house - mp

    rental = num_renting * rental_per_house

    # HELOC cash available this year (from prior year's property, 1yr lag)
    heloc_cash_this_year = 0
    if yr == 2027:
        heloc_cash_this_year = utah_heloc  # Utah HELOC arrives 2026, available for 2027
    for (yb, pr, mp) in properties[1:]:  # skip Utah
        if yb == yr - 1:  # property bought last year -> HELOC available now
            appraised = pr * (1 + heloc_appreciation)
            mort_bal = pr * (1 - down_pct)  # approx, minimal paydown in yr 1
            heloc_amt = appraised * heloc_ltv - mort_bal
            heloc_cash_this_year += heloc_amt

    if yr == 2026:
        new_purchase = 1000000
    else:
        last_purchase = purchases[-1]
        # Available cash = existing cash + W2 + rental CF + HELOC - living - reno - buffer
        available = cash + w2 + existing_rental_cf + heloc_cash_this_year - living_expenses - reno_cost - annual_heloc_interest - 10000
        max_affordable = math.floor(available / down_pct / 50000) * 50000

        # Target: 10% bigger than last year
        target = round(last_purchase * 1.10 / 50000) * 50000

        if target <= max_affordable:
            new_purchase = target
        elif max_affordable > last_purchase:
            new_purchase = max_affordable
        else:
            new_purchase = last_purchase + 50000

        new_purchase = min(new_purchase, 3000000)

    down = new_purchase * down_pct
    new_mort = annual_mortgage(new_purchase, down_pct)
    properties.append((yr, new_purchase, new_mort))
    purchases.append(new_purchase)

    # Track HELOC draws (draw only what's needed for down payment shortfall)
    if heloc_cash_this_year > 0:
        heloc_drawn_this_year = min(heloc_cash_this_year, down)  # draw up to down payment
        total_heloc_drawn += heloc_drawn_this_year
        heloc_draws[yr] = heloc_drawn_this_year
        heloc_available[yr] = heloc_cash_this_year
    else:
        heloc_drawn_this_year = 0
        heloc_draws[yr] = 0
        heloc_available[yr] = 0

    annual_heloc_interest = total_heloc_drawn * heloc_rate

    num_props = len(properties)
    total_opex = new_purchase * opex_ratio

    ongoing_dep = utah_ongoing_dep
    for i, (yb2, pr2, mp2) in enumerate(properties[1:]):
        if yb2 < yr:
            remaining_basis = pr2 * 0.85 * 0.75
            annual_sl = remaining_basis / 27.5
            ongoing_dep += annual_sl
    new_cost_seg = new_purchase * dep_rate
    total_dep = ongoing_dep + new_cost_seg

    taxable = w2 + interest + cg + rental - total_opex - std_ded - total_dep - annual_heloc_interest

    if taxable > 0 and nol_balance > 0:
        nol_used = min(nol_balance, taxable * nol_utilization)
        nol_balance -= nol_used
        taxable_final = taxable - nol_used
    else:
        nol_used = 0
        taxable_final = taxable

    if taxable_final < 0:
        new_nol = abs(taxable_final)
        nol_balance += new_nol
        tax_owed = 0
    else:
        new_nol = 0
        tax_owed = round(taxable_final * fed_tax_rate, 0)

    net_rental = existing_rental_cf
    cash = cash + w2 + net_rental + heloc_drawn_this_year - tax_owed - down - reno_cost - living_expenses - annual_heloc_interest

    print(f"--- {yr} ---")
    print(f"  Purchase:        ${new_purchase:>12,}")
    print(f"  Down (10%):      ${down:>12,.0f}")
    print(f"  HELOC Available: ${heloc_cash_this_year:>12,.0f}")
    print(f"  HELOC Drawn:     ${heloc_drawn_this_year:>12,.0f}")
    print(f"  HELOC Interest:  ${-annual_heloc_interest:>12,.0f}")
    print(f"  W2 Income:       ${w2:>12,.0f}")
    print(f"  Capital Gain:    ${cg:>12,}")
    print(f"  Rental Income:   ${rental:>12,}  ({num_renting} properties renting)")
    print(f"  OpEx (reno):     ${-total_opex:>12,.0f}")
    print(f"  Total Dep:       ${-total_dep:>12,.0f}")
    print(f"  Std Deduction:   ${-std_ded:>12,}")
    print(f"  Taxable Income:  ${taxable:>12,.0f}")
    print(f"  NOL Created:     ${new_nol:>12,.0f}")
    print(f"  NOL Balance:     ${nol_balance:>12,.0f}")
    print(f"  Tax Owed:        ${tax_owed:>12,.0f}")
    print(f"  Cash After:      ${cash:>12,.0f}")
    print(f"  Properties:      {num_props}")
    print()

print("=== SUMMARY ===")
print(f"Final NOL stack:       ${nol_balance:,.0f}")
print(f"Final cash:            ${cash:,.0f}")
print(f"Total properties:      {len(properties)}")
total_value = sum(pr for yb, pr, mp in properties)
print(f"Portfolio at cost:     ${total_value:,.0f}")
print(f"Total HELOC drawn:     ${total_heloc_drawn:,.0f}")
print(f"Annual HELOC interest: ${annual_heloc_interest:,.0f}")
print()
print("Property Schedule:")
for yb, pr, mp in properties:
    name = "Utah Triplex" if yb == 2024 else f"Property ({yb})"
    print(f"  {name}: ${pr:,.0f}, annual mortgage+tax+ins: ${mp:,.0f}")
print()
print("HELOC Schedule:")
print(f"  Utah HELOC (2026): ${utah_heloc:,} available, drawn as needed")
for yr in [2027, 2028, 2029, 2030]:
    avail = heloc_available.get(yr, 0)
    drawn = heloc_draws.get(yr, 0)
    print(f"  {yr} HELOC: ${avail:,.0f} available, ${drawn:,.0f} drawn")
