#!/usr/bin/env python3
"""
Kelly Criterion & Volatility Sizing Engine
------------------------------------------
Author: Leibe (MoneyMaster Framework)
Purpose: Calculates mathematically optimal allocation percentages for Fund 1 (Concentrated Moats)
         to maximize long-term growth while keeping Risk-of-Ruin at 0%.
"""

def kelly_criterion(win_probability, upside_downside_ratio, fractional_kelly=0.5):
    """
    win_probability (p): Probability of thesis playing out (e.g. 0.65 for 65%)
    upside_downside_ratio (b): Upside potential vs Downside risk (e.g. 3.0 for 3:1 reward-to-risk)
    fractional_kelly: Half-Kelly (0.5) is standard to prevent volatility drag.
    """
    p = win_probability
    q = 1.0 - p
    b = upside_downside_ratio
    
    full_kelly = (p * b - q) / b
    recommended_allocation = max(0, full_kelly * fractional_kelly)
    
    print("=" * 65)
    print("            KELLY CRITERION POSITION SIZING TERMINAL")
    print("=" * 65)
    print(f"Thesis Win Probability (p):   {p*100:.1f}%")
    print(f"Reward-to-Risk Ratio (b):    {b:.2f} : 1")
    print(f"Full Kelly Allocation:       {full_kelly*100:.2f}%")
    print(f"🔥 RECOMMENDED (HALF-KELLY): {recommended_allocation*100:.2f}% of Fund 1 Portfolio")
    print("=" * 65)
    
    return recommended_allocation

if __name__ == "__main__":
    kelly_criterion(win_probability=0.65, upside_downside_ratio=2.5)
