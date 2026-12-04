"""Extensive trinity study model"""

# SPDX-License-Identifier: GPL-3.0-only

import math as np

import iostream as db

IOFILE = "extensive_map.json"
db.fix_file(IOFILE)
map_file = db.load_data(IOFILE)
map_file = {}
MAGIC_DIG = 14.66671875  # Separates the VT and Bond slice of the income over time
yearly_init_cash = 1000000
VT_INTEREST_RATE = 0.08
BOND_INTEREST_RATE = 0.08
WITHDRAWAL_RATE = 0.04
TIMELINE = 24
EXPENSE_RATIO = 0.0007
elapsed_time = 0
total_interest = 0
total_withdrawals = 0
map_file["Year 0"] = {
    "Total annual earning": 0,
    "Annual index earnings": 0,
    "Annual bond earnings": 0,
    "Index percentage slice": 0,
    "Bond percentage slice": 0,
    "Annual withdrawal": 0,
    "Re-invested fund": yearly_init_cash,
}
while elapsed_time <= TIMELINE:
    VT_equity_slice = (
        100
        - (
            (np.exp(elapsed_time * (100 / TIMELINE) / (MAGIC_DIG)) - 1)
            * 6
            / (np.exp(1) - 1)
        )
        / 80
    ) / 100
    bond_slice = 1 - VT_equity_slice
    total_vt_earnings = (
        VT_equity_slice
        * ((yearly_init_cash * VT_INTEREST_RATE) + yearly_init_cash)
        * (1 - EXPENSE_RATIO)
    )
    total_bond_earnings = bond_slice * (
        (yearly_init_cash * BOND_INTEREST_RATE) + yearly_init_cash
    )
    annual_spend = WITHDRAWAL_RATE * (total_vt_earnings + total_bond_earnings)
    yearly_init_cash = total_vt_earnings + total_bond_earnings - annual_spend
    elapsed_time += 1
    map_file[f"Year {elapsed_time}"] = {
        "Total annual earning": total_vt_earnings + total_bond_earnings,
        "Annual index earnings": total_vt_earnings,
        "Annual bond earnings": total_bond_earnings,
        "Index percentage slice": VT_equity_slice * 100,
        "Bond percentage slice": bond_slice * 100,
        "Annual withdrawal": annual_spend,
        "Re-invested fund": yearly_init_cash,
    }
    total_interest += (
        total_vt_earnings
        + total_bond_earnings
        - map_file[f"Year {elapsed_time - 1}"]["Total annual earning"]
    )
    total_withdrawals += annual_spend
db.save_data(map_file, IOFILE)
print(f"Total interest: {total_interest}")
print(f"Total withdrawals: {total_withdrawals}")
