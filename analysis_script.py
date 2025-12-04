# Web3 Trading Analysis - Data Science Assignment
# Author: Shanttoosh V
# Objective: Analyze trader behavior vs market sentiment (Fear/Greed)

"""
=== SETUP AND DATA LOADING ===
First things first - let's get our tools ready and load the data
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Setting up the visual style - gotta make those charts look good!
plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 11

print("Loading our datasets...")

# Load the Fear & Greed Index data
fg_df = pd.read_csv('csv_files/fear_greed_index.csv')
print(f"Fear/Greed data loaded: {fg_df.shape[0]} rows")

# Load the Hyperliquid trades data
trades_df = pd.read_csv('csv_files/hyperliquid_trades.csv')
print(f"Trades data loaded: {trades_df.shape[0]} rows")

print("\n--- Fear & Greed Index Preview ---")
print(fg_df.head())
print(f"\nColumns: {list(fg_df.columns)}")

print("\n--- Hyperliquid Trades Preview ---")
print(trades_df.head())
print(f"\nColumns: {list(trades_df.columns)}")
