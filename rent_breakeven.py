#!/usr/bin/env python3
"""Compare 0%-fee 1x ACH rent points vs credit card portal surcharges."""
import json, sys

def compare_rent(monthly_rent: float = 2800.0, portal_fee_pct: float = 2.95, card_mult: float = 2.0, cpp: float = 1.6) -> dict:
    ach_pts = min(monthly_rent * 12, 100_000)
    ach_net_usd = round(ach_pts * (cpp / 100.0), 2)
    annual_fee = monthly_rent * 12 * (portal_fee_pct / 100.0)
    cc_pts = monthly_rent * 12 * (1 + portal_fee_pct / 100.0) * card_mult
    cc_net_usd = round(cc_pts * (cpp / 100.0) - annual_fee, 2)
    min_cpp_to_beat_fee = round(portal_fee_pct / ((1 + portal_fee_pct / 100.0) * card_mult), 2)
    return {
        "monthly_rent_usd": monthly_rent,
        "ach_1x_annual_net_usd": ach_net_usd,
        "portal_card_annual_net_usd": cc_net_usd,
        "breakeven_cpp_for_portal": min_cpp_to_beat_fee,
    }

if __name__ == "__main__":
    r = float(sys.argv[1]) if len(sys.argv) > 1 else 2800.0
    print(json.dumps(compare_rent(r), indent=2))
