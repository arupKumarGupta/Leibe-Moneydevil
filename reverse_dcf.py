#!/usr/bin/env python3
"""
Quantitative Reverse DCF & Intrinsic Valuation Terminal
--------------------------------------------------------
Author: Leibe (MoneyMaster Framework)
Purpose: Calculates market-implied Free Cash Flow growth rate (g_market) vs actual company growth.
         Engineers use this to identify mispriced moats without relying on lagging P/E ratios.
"""

def reverse_dcf(fcf0, current_price, shares_outstanding, wacc=0.11, terminal_growth=0.04, forecast_years=10):
    """
    fcf0: Current Annual Free Cash Flow (in Millions or Crores)
    current_price: Current Stock Price
    shares_outstanding: Total Shares Outstanding (in Millions or Crores)
    wacc: Weighted Average Cost of Capital (Discount Rate)
    terminal_growth: Perpetual Growth Rate after year 10
    """
    market_cap = current_price * shares_outstanding
    
    # Binary Search for implied growth rate g
    low, high = -0.20, 0.60
    implied_g = 0.0
    
    for _ in range(100):
        mid = (low + high) / 2
        
        # Calculate PV of FCFs for 10 years
        pv_fcf = 0.0
        fcf_t = fcf0
        for t in range(1, forecast_years + 1):
            fcf_t *= (1 + mid)
            pv_fcf += fcf_t / ((1 + wacc) ** t)
            
        # Terminal Value
        terminal_val = (fcf_t * (1 + terminal_growth)) / (wacc - terminal_growth)
        pv_terminal = terminal_val / ((1 + wacc) ** forecast_years)
        
        calculated_ev = pv_fcf + pv_terminal
        
        if calculated_ev < market_cap:
            low = mid
        else:
            high = mid
            
        implied_g = mid
        
    fcf_yield = (fcf0 / market_cap) * 100
    
    print("=" * 70)
    print("               QUANTITATIVE REVERSE DCF TERMINAL")
    print("=" * 70)
    print(f"Current Stock Price:        ${current_price:,.2f}" if current_price < 1000 else f"Current Stock Price:        ₹{current_price:,.2f}")
    print(f"Market Capitalization:      {market_cap:,.2f}")
    print(f"Current Free Cash Flow:     {fcf0:,.2f}")
    print(f"FCF Yield:                  {fcf_yield:.2f}%")
    print(f"Discount Rate (WACC):       {wacc*100:.1f}%")
    print(f"Terminal Growth Rate:       {terminal_growth*100:.1f}%")
    print("-" * 70)
    print(f"🔥 MARKET-IMPLIED FCF GROWTH RATE (g_market): {implied_g*100:.2f}% / year")
    print("=" * 70)
    print("💡 DECISION ALGORITHM:")
    print(f"   • If your expected company growth > {implied_g*100:.2f}% -> UNDERVALUED (BUY)")
    print(f"   • If your expected company growth < {implied_g*100:.2f}% -> OVERVALUED (SKIP)")
    print("=" * 70)
    
    return implied_g

if __name__ == "__main__":
    print("Testing Reverse DCF Engine with sample stock parameters...\n")
    # Sample public tech stock valuation parameters
    reverse_dcf(fcf0=5000, current_price=200, shares_outstanding=1500, wacc=0.10, terminal_growth=0.035)
