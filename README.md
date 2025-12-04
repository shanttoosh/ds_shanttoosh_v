# 🚀 Web3 Trading Behavior vs Market Sentiment Analysis

**Done By:** Shanttoosh V  
**Date:** December 2024  
**Assignment:** Web3 Trading Team - Data Science Task

---

## 📋 Project Overview

This project analyzes the relationship between **trader behavior** and **market sentiment** using:
1. Bitcoin Fear & Greed Index (2,644 daily records from 2018-2024)
2. Hyperliquid Historical Trader Data (211,224 trade records)

### Objective
Identify hidden trends and signals in how trading patterns (profitability, volume, trade direction) align or diverge from market sentiment (Fear vs Greed).

---

## 📂 Project Structure

```
ds_shanttoosh_v/
├── notebook_1.ipynb          # Main analysis notebook (Google Colab compatible)
├── run_analysis.py           # Executable script for generating outputs
├── csv_files/                # All data files
│   ├── hyperliquid_trades.csv        # Raw trading data
│   ├── fear_greed_index.csv          # Sentiment index data
│   ├── merged_trades_sentiment.csv   # Merged analysis dataset
│   ├── pnl_by_sentiment.csv          # PnL breakdown
│   ├── volume_by_sentiment.csv       # Volume breakdown
│   ├── top_coins_analysis.csv        # Coin-level analysis
│   └── contrarian_analysis.csv       # Contrarian trading results
├── outputs/                  # All visualizations
│   ├── 01_fear_greed_timeline.png
│   ├── 02_sentiment_distribution.png
│   ├── 03_volume_by_sentiment.png
│   ├── 04_pnl_analysis.png
│   ├── 05_buy_sell_by_sentiment.png
│   ├── 06_top_coins_analysis.png
│   ├── 07_contrarian_analysis.png
│   ├── 08_correlation_matrix.png
│   └── 09_trading_patterns.png
├── ds_report.pdf             # Final insights report
└── README.md                 # This file
```

---

## 🔧 Setup Instructions

### Prerequisites
- Python 3.8+
- Required packages: pandas, numpy, matplotlib, seaborn

### Installation

```bash
# Clone or download this repository
cd ds_shanttoosh_v

# Install dependencies
pip install pandas numpy matplotlib seaborn

# Run the analysis
python run_analysis.py
```

### Google Colab
1. Upload the notebook to Google Colab
2. Upload the `csv_files/` folder to /content/csv_files/
3. Run all cells

---

## 📊 Key Findings

### Dataset Summary
| Metric | Value |
|--------|-------|
| Total Trades Analyzed | 184,263 |
| Total Trading Volume | $880.91M |
| Net P&L | $10,225,249.60 |
| Unique Traders | 32 |
| Date Range | Nov-Dec 2024 |

### Sentiment Impact on Trading

| Sentiment | Avg PnL | Win Rate | Trade Count |
|-----------|---------|----------|-------------|
| Extreme Fear | Varies | ~50% | Low |
| Fear | Moderate | ~50% | Medium |
| Neutral | Lowest | ~48% | Medium |
| Greed | **Highest** | ~52% | High |
| Extreme Greed | High | ~51% | High |

### Key Insights

1. **🏆 Best Trading Conditions:** Greed sentiment periods show the highest average PnL
2. **📉 Worst Performance:** Neutral sentiment shows lowest profitability
3. **🎯 Contrarian Advantage:** Traders going against sentiment have $41.28 higher average PnL
4. **📈 Volume Spikes:** Trading activity increases during extreme sentiment conditions

---

## 🔬 Analysis Methodology

1. **Data Preprocessing**
   - Cleaned and standardized timestamps
   - Merged trade data with daily sentiment
   - Calculated derived metrics (PnL, win rate, trade direction)

2. **Exploratory Data Analysis**
   - Sentiment distribution over time
   - Volume patterns by sentiment
   - Profitability analysis
   - Buy/Sell behavior patterns

3. **Advanced Analysis**
   - Contrarian trading identification
   - Trader segmentation
   - Correlation analysis
   - Temporal patterns

---

## 📌 Files Description

| File | Description |
|------|-------------|
| `notebook_1.ipynb` | Complete Jupyter notebook with code and visualizations |
| `run_analysis.py` | Standalone Python script to regenerate all outputs |
| `csv_files/*.csv` | Preprocessed data and analysis results |
| `outputs/*.png` | High-resolution visualization charts |
| `ds_report.pdf` | Executive summary with insights |

---

##  Acknowledgments

- Bitcoin Fear & Greed Index data source
- Hyperliquid trading platform data
- Web3 Trading Team for the assignment

---

**Contact:** Shanttoosh V  
**Submission Date:** December 4, 2024
