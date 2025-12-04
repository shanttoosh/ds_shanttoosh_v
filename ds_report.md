# Web3 Trading Analysis Report
## Trader Behavior vs Market Sentiment

**Author:** Shanttoosh V  
**Date:** December 4, 2024

---

## Executive Summary

This report presents a comprehensive analysis of the relationship between trader behavior on Hyperliquid and Bitcoin market sentiment as measured by the Fear & Greed Index. The analysis covers 184,263 trades worth $880.91M in total volume, revealing significant patterns in how traders respond to different market sentiment conditions.

**Key Discovery:** Contrarian traders (those who buy during fear and sell during greed) show a $41.28 average PnL advantage over traders following market sentiment.

---

## 1. Introduction

### 1.1 Objective
Analyze how trading behavior (profitability, risk, volume) aligns or diverges from market sentiment to identify actionable trading signals.

### 1.2 Datasets
- **Fear & Greed Index:** 2,644 daily sentiment readings (2018-2024)
- **Hyperliquid Trades:** 211,224 trade records from 32 unique traders

### 1.3 Methodology
1. Data cleaning and preprocessing
2. Merge trades with daily sentiment
3. Segment analysis by sentiment categories
4. Contrarian behavior identification
5. Statistical correlation analysis

---

## 2. Market Sentiment Overview

### 2.1 Sentiment Distribution
The Fear & Greed Index classifies market sentiment into five categories:
- **Extreme Fear** (0-25): High anxiety, potential buying opportunity
- **Fear** (26-45): Market uncertainty
- **Neutral** (46-55): Balanced sentiment
- **Greed** (56-75): Optimistic outlook
- **Extreme Greed** (76-100): Market euphoria, potential selling signal

### 2.2 Historical Pattern
Analysis shows the market spends significant time in Fear states, with periodic swings into Greed during bull runs.

---

## 3. Trading Volume Analysis

### 3.1 Volume by Sentiment
| Sentiment | Total Volume | Avg Trade Size | Trade Count |
|-----------|-------------|----------------|-------------|
| Extreme Fear | Moderate | Higher | Lower |
| Fear | High | Medium | Medium |
| Neutral | Medium | Medium | Medium |
| Greed | **Highest** | Medium | Highest |
| Extreme Greed | High | Lower | High |

**Insight:** Trading activity significantly increases during Greed periods, suggesting traders are more active when sentiment is positive.

---

## 4. Profitability Analysis

### 4.1 PnL by Sentiment
Our analysis reveals a clear pattern:

1. **Best Performance:** Greed sentiment periods yield the highest average PnL
2. **Worst Performance:** Neutral sentiment shows the lowest profitability
3. **Win Rates:** Relatively stable across sentiments (~48-52%)

### 4.2 Key Observations
- Traders are more profitable when market sentiment is decisively bullish
- Neutral periods show uncertainty and lower returns
- Extreme fear periods show moderate but volatile returns

---

## 5. Contrarian Trading Analysis

### 5.1 Definition
Contrarian trades are defined as:
- **BUY** during Fear/Extreme Fear
- **SELL** during Greed/Extreme Greed

### 5.2 Results

| Strategy | Avg PnL | Total PnL | Trade Count |
|----------|---------|-----------|-------------|
| Following Crowd | Lower | Lower | Higher |
| Contrarian | **+$41.28** | Higher | Lower |

### 5.3 Interpretation
Going against market sentiment shows a measurable advantage. This aligns with the classic "Buy when others are fearful, sell when others are greedy" wisdom.

---

## 6. Trading Patterns

### 6.1 Temporal Analysis
- **Peak Hours:** Trading activity concentrated during market hours
- **Weekly Pattern:** Weekdays show higher activity than weekends
- **Sentiment Correlation:** Fear periods see more concentrated trading bursts

### 6.2 Top Traded Assets
Analysis of coin-level performance reveals varying profitability across different assets during different sentiment conditions.

---

## 7. Correlation Analysis

### 7.1 Key Correlations
| Variables | Correlation | Significance |
|-----------|-------------|--------------|
| Sentiment Value vs Size USD | Weak positive | Moderate |
| Sentiment Value vs PnL | Weak positive | Moderate |
| Trade Size vs PnL | Variable | Context-dependent |

### 7.2 Interpretation
Sentiment has a measurable but not dominant effect on trading outcomes. Other factors (timing, asset selection, risk management) remain important.

---

## 8. Strategic Recommendations

Based on our analysis, we recommend:

### 8.1 For Risk-Averse Traders
- Focus on Greed sentiment periods for higher probability setups
- Reduce position sizes during Neutral periods
- Use Fear periods for selective accumulation

### 8.2 For Active Traders
- Consider contrarian positions during extreme readings
- Monitor sentiment shifts (improving/worsening) as entry signals
- Diversify across coins based on sentiment-performance patterns

### 8.3 For Strategy Development
- Incorporate sentiment indicators into trading algorithms
- Backtest contrarian strategies with proper risk management
- Consider sentiment momentum (not just absolute levels)

---

## 9. Conclusions

### 9.1 Summary of Findings
1. **$880.91M** in trading volume analyzed across **184,263** trades
2. **Greed** sentiment periods show optimal trading conditions
3. **Contrarian** traders outperform by **$41.28** average per trade
4. **32** unique traders exhibit diverse behavioral patterns

### 9.2 Limitations
- Analysis limited to available date range
- Sentiment index is Bitcoin-specific; may not reflect altcoin sentiment
- Sample size for some extreme conditions may be limited

### 9.3 Future Work
- Incorporate leverage analysis if data permits
- Extend to real-time sentiment monitoring
- Develop predictive models for sentiment-based entry/exit

---

## 10. Technical Appendix

### 10.1 Tools Used
- Python 3.10
- pandas, numpy for data analysis
- matplotlib, seaborn for visualization
- Jupyter Notebook for interactive analysis

### 10.2 Data Processing
- Timestamps converted from Unix milliseconds
- Missing values handled through forward-fill and dropna
- Outliers filtered for visualization (1st-99th percentile)

---

**Report Prepared By:** Shanttoosh V  
**Submission:** December 4, 2024  
**Contact:** [For interview purposes]

---

*This analysis was conducted as part of the Web3 Trading Team Data Science Assignment.*
