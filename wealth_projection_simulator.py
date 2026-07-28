#!/usr/bin/env python3
"""
15-Year Wealth Compounding Simulator & Financial Engine
-------------------------------------------------------
Author: Leibe (MoneyMaster Framework)
Purpose: Generic parameterizable wealth simulation engine. Loads configuration
         from git-ignored `config.json` (or `config.example.json`).
"""

import json
import os
import argparse

def load_config():
    config_file = 'config.json' if os.path.exists('config.json') else 'config.example.json'
    if os.path.exists(config_file):
        with open(config_file, 'r') as f:
            return json.load(f)
    return {
        "starting_liquid_corpus": 1000000,
        "starting_monthly_sip": 50000,
        "sip_annual_stepup": 0.10,
        "annual_windfall_net": 1000000,
        "windfall_annual_stepup": 0.08,
        "starting_epf_corpus": 2000000,
        "annual_epf_contribution": 300000,
        "epf_interest_rate": 0.0815,
        "equity_target_cagr": 0.15,
        "projection_years": 15
    }

def simulate_wealth(cfg):
    start_liquid = cfg.get("starting_liquid_corpus", 1000000)
    starting_sip = cfg.get("starting_monthly_sip", 50000)
    sip_stepup = cfg.get("sip_annual_stepup", 0.10)
    lump = cfg.get("annual_windfall_net", 1000000)
    lump_stepup = cfg.get("windfall_annual_stepup", 0.08)
    epf_corpus = cfg.get("starting_epf_corpus", 2000000)
    epf_annual = cfg.get("annual_epf_contribution", 300000)
    epf_interest = cfg.get("epf_interest_rate", 0.0815)
    equity_cagr = cfg.get("equity_target_cagr", 0.15)
    years = cfg.get("projection_years", 15)

    liquid_corpus = start_liquid
    monthly_sip = starting_sip
    
    print("=" * 110)
    print("                      15-YEAR WEALTH COMPOUNDING ENGINE")
    print("=" * 110)
    print(f"{'Yr':<3} | {'FY':<7} | {'Monthly SIP':<12} | {'Net Windfall':<15} | {'Liquid In/Yr':<15} | {'Liquid Corpus':<15} | {'EPF Corpus':<12} | {'TOTAL NET WORTH':<15}")
    print("-" * 110)
    
    for yr in range(1, years + 1):
        fy = 2025 + yr
        
        # Liquid Asset Compounding
        open_liquid = liquid_corpus
        annual_sip = monthly_sip * 12
        invested_liquid_this_yr = annual_sip + lump
        growth_liquid = open_liquid * equity_cagr + invested_liquid_this_yr * (equity_cagr / 2)
        close_liquid = open_liquid + invested_liquid_this_yr + growth_liquid
        
        # EPF Compounding
        open_epf = epf_corpus
        growth_epf = open_epf * epf_interest + epf_annual * (epf_interest / 2)
        close_epf = open_epf + epf_annual + growth_epf
        
        total_nw = close_liquid + close_epf
        
        print(f"{yr:<3} | {fy} | ₹{monthly_sip/1e3:6.1f}k/mo | ₹{lump/1e5:6.2f} Lakhs     | ₹{invested_liquid_this_yr/1e5:6.2f} Lakhs    | ₹{close_liquid/1e7:6.2f} Crores    | ₹{close_epf/1e7:5.2f} Cr   | ₹{total_nw/1e7:6.2f} Crores")
        
        liquid_corpus = close_liquid
        epf_corpus = close_epf
        monthly_sip *= (1 + sip_stepup)
        lump *= (1 + lump_stepup)
        epf_annual *= 1.05  # 5% annual increment on PF base
        
    print("=" * 110)
    print(f"🎯 Simulation Summary (Year {years}):")
    print(f"   • Liquid Corpus:   ₹{close_liquid/1e7:.2f} Crores")
    print(f"   • Debt/EPF Corpus: ₹{close_epf/1e7:.2f} Crores")
    print(f"   • TOTAL NET WORTH: ₹{total_nw/1e7:.2f} Crores")
    print("=" * 110)

if __name__ == "__main__":
    cfg = load_config()
    simulate_wealth(cfg)
