"""
Web3 Trading Behavior vs Market Sentiment Analysis
Author: Shanttoosh V
This script runs the full analysis and generates all output files
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import os
import warnings
warnings.filterwarnings('ignore')

# Make sure output folder exists
os.makedirs('outputs', exist_ok=True)
os.makedirs('csv_files', exist_ok=True)

print("=" * 60)
print("🚀 WEB3 TRADING ANALYSIS - STARTING")
print("=" * 60)

# Settings for plots
plt.style.use('seaborn-v0_8-whitegrid')
plt.rcParams['figure.figsize'] = (14, 7)
plt.rcParams['font.size'] = 11
plt.rcParams['axes.titlesize'] = 14

SENTIMENT_COLORS = {
    'Extreme Fear': '#FF4136',
    'Fear': '#FF851B', 
    'Neutral': '#AAAAAA',
    'Greed': '#2ECC40',
    'Extreme Greed': '#01FF70'
}

# Load data
print("\n📊 Loading datasets...")
fg_df = pd.read_csv('csv_files/fear_greed_index.csv')
trades_df = pd.read_csv('csv_files/hyperliquid_trades.csv')
print(f"✓ Fear & Greed Index: {len(fg_df):,} records")
print(f"✓ Hyperliquid Trades: {len(trades_df):,} records")

# Clean Fear & Greed data
print("\n🧹 Cleaning data...")
fg_df['date'] = pd.to_datetime(fg_df['date'])
fg_df = fg_df.sort_values('date').reset_index(drop=True)

def simplify_sentiment(classification):
    if 'Fear' in str(classification):
        return 'Fear'
    elif 'Greed' in str(classification):
        return 'Greed'
    return 'Neutral'

fg_df['sentiment_simple'] = fg_df['classification'].apply(simplify_sentiment)

# Clean trades data
trades_df['Timestamp'] = pd.to_numeric(trades_df['Timestamp'], errors='coerce')
trades_df['datetime'] = pd.to_datetime(trades_df['Timestamp'], unit='ms')
trades_df['date'] = trades_df['datetime'].dt.date
trades_df['date'] = pd.to_datetime(trades_df['date'])

numeric_cols = ['Execution Price', 'Size Tokens', 'Size USD', 'Closed PnL', 'Fee']
for col in numeric_cols:
    if col in trades_df.columns:
        trades_df[col] = pd.to_numeric(trades_df[col], errors='coerce')

trades_df = trades_df.dropna(subset=['datetime'])
print(f"✓ Cleaned trades: {len(trades_df):,}")

# Merge datasets
merged_df = trades_df.merge(fg_df[['date', 'value', 'classification', 'sentiment_simple']], 
                            on='date', how='left')
merged_df = merged_df.dropna(subset=['classification'])
print(f"✓ Merged dataset: {len(merged_df):,} trades with sentiment")

merged_df.to_csv('csv_files/merged_trades_sentiment.csv', index=False)

# ============== GENERATE VISUALIZATIONS ==============
print("\n📈 Generating visualizations...")

# 1. Fear & Greed Timeline
fig, ax = plt.subplots(figsize=(16, 6))
colors = fg_df['classification'].map(SENTIMENT_COLORS)
ax.scatter(fg_df['date'], fg_df['value'], c=colors, alpha=0.6, s=10)
ax.axhline(y=50, color='gray', linestyle='--', alpha=0.5, label='Neutral')
ax.fill_between(fg_df['date'], 0, 25, alpha=0.1, color='red')
ax.fill_between(fg_df['date'], 75, 100, alpha=0.1, color='green')
ax.set_xlabel('Date')
ax.set_ylabel('Fear & Greed Index')
ax.set_title('Bitcoin Fear & Greed Index Over Time', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('outputs/01_fear_greed_timeline.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ 01_fear_greed_timeline.png")

# 2. Sentiment Distribution Pie
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
sentiment_counts = fg_df['classification'].value_counts()
colors_list = [SENTIMENT_COLORS.get(s, '#888888') for s in sentiment_counts.index]
axes[0].pie(sentiment_counts.values, labels=sentiment_counts.index, autopct='%1.1f%%', colors=colors_list)
axes[0].set_title('Detailed Sentiment Distribution', fontweight='bold')

simple_counts = fg_df['sentiment_simple'].value_counts()
axes[1].pie(simple_counts.values, labels=simple_counts.index, autopct='%1.1f%%',
            colors=['#FF6B6B', '#95E1A3', '#CCCCCC'])
axes[1].set_title('Simplified Sentiment', fontweight='bold')
plt.tight_layout()
plt.savefig('outputs/02_sentiment_distribution.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ 02_sentiment_distribution.png")

# 3. Volume by Sentiment
volume_by_sentiment = merged_df.groupby('classification')['Size USD'].agg(['sum', 'mean', 'count'])
volume_by_sentiment.columns = ['Total Volume USD', 'Avg Trade Size', 'Trade Count']
volume_by_sentiment.to_csv('csv_files/volume_by_sentiment.csv')

sentiment_order = ['Extreme Fear', 'Fear', 'Neutral', 'Greed', 'Extreme Greed']
sentiment_order = [s for s in sentiment_order if s in volume_by_sentiment.index]
colors_ordered = [SENTIMENT_COLORS.get(s, '#888') for s in sentiment_order]

fig, axes = plt.subplots(1, 3, figsize=(16, 5))
data = volume_by_sentiment.loc[sentiment_order, 'Total Volume USD']
axes[0].bar(range(len(data)), data.values / 1e6, color=colors_ordered)
axes[0].set_xticks(range(len(data)))
axes[0].set_xticklabels(sentiment_order, rotation=45, ha='right')
axes[0].set_ylabel('Volume (Millions USD)')
axes[0].set_title('Total Trading Volume', fontweight='bold')

data = volume_by_sentiment.loc[sentiment_order, 'Avg Trade Size']
axes[1].bar(range(len(data)), data.values, color=colors_ordered)
axes[1].set_xticks(range(len(data)))
axes[1].set_xticklabels(sentiment_order, rotation=45, ha='right')
axes[1].set_ylabel('Avg Trade Size (USD)')
axes[1].set_title('Average Trade Size', fontweight='bold')

data = volume_by_sentiment.loc[sentiment_order, 'Trade Count']
axes[2].bar(range(len(data)), data.values, color=colors_ordered)
axes[2].set_xticks(range(len(data)))
axes[2].set_xticklabels(sentiment_order, rotation=45, ha='right')
axes[2].set_ylabel('Number of Trades')
axes[2].set_title('Trade Count', fontweight='bold')

plt.tight_layout()
plt.savefig('outputs/03_volume_by_sentiment.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ 03_volume_by_sentiment.png")

# 4. PnL Analysis
def calc_win_rate(group):
    wins = (group > 0).sum()
    total = len(group)
    return (wins / total * 100) if total > 0 else 0

pnl_by_sentiment = merged_df.groupby('classification')['Closed PnL'].agg(['sum', 'mean', 'median', 'std'])
pnl_by_sentiment.columns = ['Total PnL', 'Mean PnL', 'Median PnL', 'Std PnL']
pnl_by_sentiment['Win Rate %'] = merged_df.groupby('classification')['Closed PnL'].apply(calc_win_rate)
pnl_by_sentiment.to_csv('csv_files/pnl_by_sentiment.csv')

fig, axes = plt.subplots(2, 2, figsize=(14, 10))
valid_sentiments = [s for s in sentiment_order if s in merged_df['classification'].unique()]

# Box plot
pnl_filtered = merged_df[merged_df['Closed PnL'].between(
    merged_df['Closed PnL'].quantile(0.01),
    merged_df['Closed PnL'].quantile(0.99)
)]
palette = {s: SENTIMENT_COLORS.get(s, '#888') for s in valid_sentiments}
sns.boxplot(data=pnl_filtered, x='classification', y='Closed PnL', 
            order=valid_sentiments, palette=palette, ax=axes[0, 0])
axes[0, 0].set_title('PnL Distribution by Sentiment', fontweight='bold')
axes[0, 0].tick_params(axis='x', rotation=45)

# Mean PnL
mean_pnl = pnl_by_sentiment.loc[valid_sentiments, 'Mean PnL']
colors_valid = [SENTIMENT_COLORS.get(s, '#888') for s in valid_sentiments]
axes[0, 1].bar(range(len(mean_pnl)), mean_pnl.values, color=colors_valid)
axes[0, 1].set_xticks(range(len(mean_pnl)))
axes[0, 1].set_xticklabels(valid_sentiments, rotation=45, ha='right')
axes[0, 1].axhline(y=0, color='black', linestyle='-', linewidth=0.5)
axes[0, 1].set_ylabel('Mean PnL (USD)')
axes[0, 1].set_title('Average PnL by Sentiment', fontweight='bold')

# Win Rate
win_rates = pnl_by_sentiment.loc[valid_sentiments, 'Win Rate %']
axes[1, 0].bar(range(len(win_rates)), win_rates.values, color=colors_valid)
axes[1, 0].set_xticks(range(len(win_rates)))
axes[1, 0].set_xticklabels(valid_sentiments, rotation=45, ha='right')
axes[1, 0].axhline(y=50, color='gray', linestyle='--', alpha=0.7)
axes[1, 0].set_ylabel('Win Rate (%)')
axes[1, 0].set_title('Win Rate by Sentiment', fontweight='bold')
axes[1, 0].set_ylim(0, 100)

# Total PnL
total_pnl = pnl_by_sentiment.loc[valid_sentiments, 'Total PnL']
axes[1, 1].bar(range(len(total_pnl)), total_pnl.values / 1000, color=colors_valid)
axes[1, 1].set_xticks(range(len(total_pnl)))
axes[1, 1].set_xticklabels(valid_sentiments, rotation=45, ha='right')
axes[1, 1].axhline(y=0, color='black', linestyle='-', linewidth=0.5)
axes[1, 1].set_ylabel('Total PnL (Thousands USD)')
axes[1, 1].set_title('Total PnL by Sentiment', fontweight='bold')

plt.tight_layout()
plt.savefig('outputs/04_pnl_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ 04_pnl_analysis.png")

# 5. Buy vs Sell by Sentiment
side_sentiment = pd.crosstab(merged_df['classification'], merged_df['Side'], normalize='index') * 100
fig, ax = plt.subplots(figsize=(12, 6))
valid_sentiments = [s for s in sentiment_order if s in side_sentiment.index]
side_data = side_sentiment.loc[valid_sentiments]
x = np.arange(len(valid_sentiments))
width = 0.35
if 'BUY' in side_data.columns:
    ax.bar(x - width/2, side_data['BUY'], width, label='BUY', color='#2ECC40', alpha=0.8)
if 'SELL' in side_data.columns:
    ax.bar(x + width/2, side_data['SELL'], width, label='SELL', color='#FF4136', alpha=0.8)
ax.set_ylabel('Percentage of Trades')
ax.set_title('Buy vs Sell Distribution by Market Sentiment', fontweight='bold', fontsize=14)
ax.set_xticks(x)
ax.set_xticklabels(valid_sentiments, rotation=45, ha='right')
ax.legend()
ax.axhline(y=50, color='gray', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.savefig('outputs/05_buy_sell_by_sentiment.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ 05_buy_sell_by_sentiment.png")

# 6. Top Coins Analysis
coin_analysis = merged_df.groupby('Coin').agg({
    'Size USD': ['sum', 'mean', 'count'],
    'Closed PnL': ['sum', 'mean']
}).round(2)
coin_analysis.columns = ['Total Volume', 'Avg Trade Size', 'Trade Count', 'Total PnL', 'Avg PnL']
coin_analysis = coin_analysis.sort_values('Total Volume', ascending=False)
coin_analysis.head(20).to_csv('csv_files/top_coins_analysis.csv')

fig, axes = plt.subplots(1, 2, figsize=(14, 6))
top_10 = coin_analysis.head(10)
axes[0].barh(range(len(top_10)), top_10['Total Volume'] / 1e6, color='steelblue', alpha=0.8)
axes[0].set_yticks(range(len(top_10)))
axes[0].set_yticklabels(top_10.index)
axes[0].set_xlabel('Total Volume (Millions USD)')
axes[0].set_title('Top 10 Coins by Trading Volume', fontweight='bold')
axes[0].invert_yaxis()

colors_pnl = ['green' if x > 0 else 'red' for x in top_10['Total PnL']]
axes[1].barh(range(len(top_10)), top_10['Total PnL'] / 1000, color=colors_pnl, alpha=0.8)
axes[1].set_yticks(range(len(top_10)))
axes[1].set_yticklabels(top_10.index)
axes[1].set_xlabel('Total PnL (Thousands USD)')
axes[1].set_title('Top 10 Coins by Total PnL', fontweight='bold')
axes[1].axvline(x=0, color='black', linestyle='-', linewidth=0.5)
axes[1].invert_yaxis()

plt.tight_layout()
plt.savefig('outputs/06_top_coins_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ 06_top_coins_analysis.png")

# 7. Contrarian Analysis
def is_contrarian_trade(row):
    if row['sentiment_simple'] == 'Fear' and row['Side'] == 'BUY':
        return True
    elif row['sentiment_simple'] == 'Greed' and row['Side'] == 'SELL':
        return True
    return False

merged_df['is_contrarian'] = merged_df.apply(is_contrarian_trade, axis=1)
contrarian_pnl = merged_df.groupby('is_contrarian')['Closed PnL'].agg(['mean', 'sum', 'count'])
contrarian_pnl.index = ['Following Crowd', 'Contrarian']
contrarian_pnl.columns = ['Avg PnL', 'Total PnL', 'Trade Count']
contrarian_pnl.to_csv('csv_files/contrarian_analysis.csv')

fig, axes = plt.subplots(1, 3, figsize=(15, 5))
colors_contra = ['#E74C3C', '#27AE60']
axes[0].bar(contrarian_pnl.index, contrarian_pnl['Trade Count'], color=colors_contra)
axes[0].set_ylabel('Number of Trades')
axes[0].set_title('Trade Count', fontweight='bold')

axes[1].bar(contrarian_pnl.index, contrarian_pnl['Avg PnL'], color=colors_contra)
axes[1].set_ylabel('Average PnL (USD)')
axes[1].set_title('Average PnL per Trade', fontweight='bold')
axes[1].axhline(y=0, color='black', linestyle='-', linewidth=0.5)

axes[2].bar(contrarian_pnl.index, contrarian_pnl['Total PnL'] / 1000, color=colors_contra)
axes[2].set_ylabel('Total PnL (Thousands USD)')
axes[2].set_title('Total PnL', fontweight='bold')
axes[2].axhline(y=0, color='black', linestyle='-', linewidth=0.5)

plt.tight_layout()
plt.savefig('outputs/07_contrarian_analysis.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ 07_contrarian_analysis.png")

# 8. Correlation Heatmap
corr_cols = ['value', 'Size USD', 'Closed PnL', 'Execution Price', 'Fee']
corr_cols = [c for c in corr_cols if c in merged_df.columns]
correlation_matrix = merged_df[corr_cols].corr()

fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(correlation_matrix, annot=True, cmap='RdYlGn', center=0,
            fmt='.3f', square=True, ax=ax, linewidths=0.5)
ax.set_title('Correlation Matrix: Sentiment vs Trading Metrics', fontweight='bold', fontsize=14)
plt.tight_layout()
plt.savefig('outputs/08_correlation_matrix.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ 08_correlation_matrix.png")

# 9. Trading Activity by Hour/Day
merged_df['hour'] = merged_df['datetime'].dt.hour
merged_df['day_of_week'] = merged_df['datetime'].dt.day_name()

fig, axes = plt.subplots(1, 2, figsize=(16, 5))

hourly = merged_df.groupby(['hour', 'sentiment_simple']).size().unstack(fill_value=0)
hourly.plot(kind='bar', ax=axes[0], color=['#FF6B6B', '#95E1A3', '#CCCCCC'], width=0.8)
axes[0].set_xlabel('Hour of Day (UTC)')
axes[0].set_ylabel('Number of Trades')
axes[0].set_title('Trading Activity by Hour', fontweight='bold')
axes[0].legend(title='Sentiment')
axes[0].tick_params(axis='x', rotation=0)

day_order = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
daily = merged_df.groupby(['day_of_week', 'sentiment_simple']).size().unstack(fill_value=0)
daily = daily.reindex([d for d in day_order if d in daily.index])
daily.plot(kind='bar', ax=axes[1], color=['#FF6B6B', '#95E1A3', '#CCCCCC'], width=0.8)
axes[1].set_xlabel('Day of Week')
axes[1].set_ylabel('Number of Trades')
axes[1].set_title('Trading Activity by Day', fontweight='bold')
axes[1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('outputs/09_trading_patterns.png', dpi=150, bbox_inches='tight')
plt.close()
print("✓ 09_trading_patterns.png")

# ============== FINAL SUMMARY ==============
print("\n" + "=" * 60)
print("📊 KEY FINDINGS SUMMARY")
print("=" * 60)

total_trades = len(merged_df)
total_volume = merged_df['Size USD'].sum()
total_pnl = merged_df['Closed PnL'].sum()
unique_traders = merged_df['Account'].nunique()

print(f"\n📈 OVERALL STATISTICS:")
print(f"   • Total Trades: {total_trades:,}")
print(f"   • Total Volume: ${total_volume/1e6:.2f}M")
print(f"   • Net P&L: ${total_pnl:,.2f}")
print(f"   • Unique Traders: {unique_traders:,}")

print(f"\n💡 SENTIMENT INSIGHTS:")
best_sentiment = pnl_by_sentiment['Mean PnL'].idxmax()
worst_sentiment = pnl_by_sentiment['Mean PnL'].idxmin()
print(f"   • Best performing: {best_sentiment}")
print(f"   • Worst performing: {worst_sentiment}")

print(f"\n🎯 CONTRARIAN TRADING:")
contrarian_adv = contrarian_pnl.loc['Contrarian', 'Avg PnL'] - contrarian_pnl.loc['Following Crowd', 'Avg PnL']
print(f"   • Contrarian PnL advantage: ${contrarian_adv:.2f}")

print("\n" + "=" * 60)
print("🎉 ANALYSIS COMPLETE!")
print("=" * 60)
print("\n✓ All charts saved to: outputs/")
print("✓ All data exports saved to: csv_files/")
print("\n- Shanttoosh V")
