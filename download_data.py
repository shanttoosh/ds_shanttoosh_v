"""
Quick script to grab the datasets from Google Drive
Nothing fancy, just need to get these files downloaded so we can start the real analysis
"""

import subprocess
import sys
import os

def install_gdown():
    """Install gdown if not already available"""
    try:
        import gdown
        print("✓ gdown already installed")
    except ImportError:
        print("Installing gdown...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "gdown", "-q"])
        print("✓ gdown installed successfully")

def download_datasets():
    """
    Download the two main datasets:
    1. Historical trader data from Hyperliquid
    2. Bitcoin Fear & Greed Index
    """
    import gdown
    
    # Make sure we're in the right folder
    csv_folder = os.path.join(os.path.dirname(__file__), "csv_files")
    os.makedirs(csv_folder, exist_ok=True)
    
    datasets = {
        "hyperliquid_trades.csv": "1IAfLZwu6rJzyWKgBToqwSmmVYU6VbjVs",
        "fear_greed_index.csv": "1PgQC0tO8XN-wqkNyghWc_-mnrYv_nhSf"
    }
    
    print("\n📊 Downloading datasets for Web3 Trading Analysis...")
    print("=" * 50)
    
    for filename, file_id in datasets.items():
        output_path = os.path.join(csv_folder, filename)
        url = f"https://drive.google.com/uc?id={file_id}"
        
        print(f"\n→ Downloading {filename}...")
        try:
            gdown.download(url, output_path, quiet=False)
            
            # Quick sanity check
            if os.path.exists(output_path):
                size_mb = os.path.getsize(output_path) / (1024 * 1024)
                print(f"  ✓ Saved to {output_path} ({size_mb:.2f} MB)")
            else:
                print(f"  ✗ Something went wrong, file not found")
        except Exception as e:
            print(f"  ✗ Failed to download: {e}")
    
    print("\n" + "=" * 50)
    print("Done! Now you can run the analysis notebook.")

if __name__ == "__main__":
    install_gdown()
    download_datasets()
