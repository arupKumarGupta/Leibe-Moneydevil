#!/usr/bin/env python3
"""
Tax Optimization & LTCG Harvesting Engine (India & Global)
----------------------------------------------------------
Author: Leibe (MoneyMaster Framework)
Purpose: Calculates annual tax-free ₹1.25L LTCG harvesting limits and tax-loss offsets under the New Tax Regime.
"""

def calculate_tax_harvesting(realized_stcg=0, realized_ltcg=0, unrealized_gains={}, unrealized_losses={}):
    """
    unrealized_gains: dict of stock -> unrealized LTCG amount
    unrealized_losses: dict of stock -> unrealized loss amount (STCL/LTCL)
    """
    ltcg_free_limit = 125000  # ₹1.25 Lakhs tax-free threshold in India
    ltcg_tax_rate = 0.125     # 12.5% LTCG rate
    stcg_tax_rate = 0.200     # 20.0% STCG rate
    
    taxable_ltcg = max(0, realized_ltcg - ltcg_free_limit)
    tax_due = taxable_ltcg * ltcg_tax_rate + realized_stcg * stcg_tax_rate
    
    remaining_free_ltcg = max(0, ltcg_free_limit - realized_ltcg)
    
    print("=" * 70)
    print("           INDIAN NEW TAX REGIME HARVESTING ALGORITHM")
    print("=" * 70)
    print(f"Current Realized LTCG (FY): ₹{realized_ltcg:,.2f}")
    print(f"Current Realized STCG (FY): ₹{realized_stcg:,.2f}")
    print(f"Remaining Tax-Free LTCG Exemption: ₹{remaining_free_ltcg:,.2f}")
    print("-" * 70)
    
    if remaining_free_ltcg > 0:
        print(f"💡 TAX RESET OPPORTUNITY:")
        print(f"   You can sell up to ₹{remaining_free_ltcg:,.2f} of long-term winning positions")
        print(f"   before March 31st and immediately repurchase them.")
        print(f"   Tax Paid: ₹0.00 | Cost Basis Saved: ₹{remaining_free_ltcg:,.2f} | Future Tax Saved: ₹{remaining_free_ltcg * ltcg_tax_rate:,.2f}")
    else:
        print("💡 LTCG exemption limit reached for this financial year.")
        
    print("=" * 70)

if __name__ == "__main__":
    calculate_tax_harvesting(realized_stcg=15000, realized_ltcg=45000)
