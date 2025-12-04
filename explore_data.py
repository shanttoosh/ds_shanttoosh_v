"""Quick data exploration script"""
import pandas as pd

print("\n" + "="*60)
print("EXPLORING THE DATASETS")
print("="*60)

# Fear & Greed Index - smaller file first
print("\n📊 FEAR & GREED INDEX DATA")
print("-"*40)
fg = pd.read_csv('csv_files/fear_greed_index.csv')
print(f"Shape: {fg.shape}")
print(f"Columns: {list(fg.columns)}")
print(fg.head(10).to_string())

# See the unique classifications
if 'Classification' in fg.columns:
    print(f"\nClassification Distribution:\n{fg['Classification'].value_counts()}")

print("\n📊 HYPERLIQUID TRADES DATA")
print("-"*40)
# Just peek at the structure
hl = pd.read_csv('csv_files/hyperliquid_trades.csv', nrows=100)
print(f"Columns: {list(hl.columns)}")
print(f"\nData types:\n{hl.dtypes}")
print(f"\nFirst 5 rows:\n{hl.head(5).to_string()}")

# Get full row count
import subprocess
result = subprocess.run(['wc', '-l', 'csv_files/hyperliquid_trades.csv'], capture_output=True, text=True)
print(f"\nTotal lines in file: {result.stdout.strip() if result.returncode == 0 else 'Could not count'}")
