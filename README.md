# 🏦 MoneyMaster: Quantitative Wealth & Investment Engine

An engineering-first, quantitative framework and 12-week intensive masterclass designed to outperform traditional financial planners and market benchmarks across **Indian (NSE/BSE)** and **Global (US)** equity markets.

---

## 🌟 Overview

**MoneyMaster** translates complex corporate finance, macroeconomics, and portfolio architecture into logical control loops, quantitative valuation algorithms, and friction-minimized tax harvesting frameworks.

Whether you are building a 15-year multi-crore wealth engine or evaluating mispriced moat stocks, MoneyMaster provides privacy-first python terminals and parameterizable configuration files.

---

## 🚀 Core Features & Tools

### 1. 📈 15-Year Wealth Compounding Simulator (`wealth_projection_simulator.py`)
Models multi-asset wealth trajectories incorporating:
* Monthly SIP auto-debits with dynamic annual step-up percentages.
* Variable annual windfall cash flows (vested equity sales & annual bonuses).
* EPF/NPS debt ballast compounding at government interest rates.
* Separate liquid equity CAGR vs debt interest calculations.

```bash
python3 wealth_projection_simulator.py
```

---

### 2. 🧮 Quantitative Reverse-DCF Terminal (`reverse_dcf.py`)
Eliminates reliance on lagging P/E ratios by running a binary-search algorithm to solve for the **Market-Implied Free Cash Flow Growth Rate ($g_{\text{market}}$)**:

$$PV = \sum_{t=1}^{n} \frac{FCF_0 \cdot (1 + g)^t}{(1 + WACC)^t} + \frac{\text{Terminal Value}}{(1 + WACC)^n}$$

```bash
python3 reverse_dcf.py
```

* **Decision Rule:**
  * If $\text{Expected Growth } (g_{\text{actual}}) > g_{\text{market}} \rightarrow$ **UNDERVALUED (BUY)**
  * If $\text{Expected Growth } (g_{\text{actual}}) < g_{\text{market}} \rightarrow$ **OVERVALUED (SKIP)**

---

### 3. ⚖️ Kelly Criterion Position Sizer (`kelly_position_sizer.py`)
Computes mathematically optimal allocation percentages for concentrated moat portfolios (**Fund 1 Alpha**) while maintaining zero Risk-of-Ruin:

$$f^* = \frac{p \cdot b - q}{b}$$

```bash
python3 kelly_position_sizer.py
```

---

### 4. 🛡️ Tax Optimization & LTCG Harvesting Engine (`tax_harvesting_engine.py`)
Optimizes capital gains under the **Indian New Tax Regime**:
* Calculates remaining annual tax-free Long-Term Capital Gains (LTCG) limits.
* Executes tax-loss harvesting offsets prior to the financial year close.
* Tracks cross-border US equity tax efficiency (Form W-8BEN, DTAA Form 67 FTC, Schedule FA).

```bash
python3 tax_harvesting_engine.py
```

---

## 📚 12-Week Intensive Masterclass (`masterclass_curriculum.md`)

MoneyMaster includes a full 12-week syllabus structured into 4 key phases:

* **Phase 1: Financial System Foundations (Weeks 1–3)**
  * Financial Statement Physics, Central Bank Liquidity Loops, & ROIC-WACC Spread Mechanics.
* **Phase 2: Quantitative Valuation & Forensic Accounting (Weeks 4–5)**
  * Forensic Red Flags (10-K / DRHP) & Reverse DCF Modeling.
* **Phase 3: Market Microstructure & Trading Mechanics (Weeks 6–7)**
  * Volume Profile (POC/VAH/VAL), Weinstein 4-Stage Model, & Relative Strength Sizing.
* **Phase 4: Portfolio Architecture, Tax & Hedging (Weeks 8–12)**
  * Fund 1 Concentrated Alpha vs Fund 2 Smart SIP, Options Tail-Risk Hedging, Tax Arbitrage, & Capstone Valuation Defense.

See [`masterclass_curriculum.md`](masterclass_curriculum.md) for full module details and practical labs.

---

## ⚙️ Quickstart & Privacy Setup

MoneyMaster is designed to be **100% privacy-safe for GitHub**. All personal financial data is stored locally in git-ignored configuration files.

### Step 1: Clone the Repository
```bash
git clone https://github.com/your-username/moneymaster.git
cd moneymaster
```

### Step 2: Configure Your Personal Data Locally
Copy the example template to `config.json` (which is listed in `.gitignore`):
```bash
cp config.example.json config.json
```

Edit `config.json` with your private financial figures:
```json
{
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
```

### Step 3: Run the Compounding Simulator
```bash
python3 wealth_projection_simulator.py
```

---

## 📂 Repository Structure

```
moneymaster/
├── README.md                          # Repository documentation & guide
├── masterclass_curriculum.md          # 12-Week Intensive Masterclass syllabus
├── config.example.json                # Public template configuration (git-tracked)
├── .gitignore                         # Protects local config.json & personal files
├── wealth_projection_simulator.py     # 15-Year wealth compounding engine
├── reverse_dcf.py                     # Quantitative Reverse DCF valuation tool
├── kelly_position_sizer.py            # Half-Kelly position sizing algorithm
└── tax_harvesting_engine.py           # Tax harvesting & LTCG reset calculator
```

---

## ⚖️ Disclaimer

*This repository and its tools are built for educational and quantitative analysis purposes only. They do not constitute financial advice. Always consult a qualified tax professional or advisor for personal financial decisions.*
