#!/usr/bin/env python3
"""Test script to verify file loading works correctly"""

import pandas as pd
import os

# Test the same logic as the notebook
possible_paths = [
    "../../artifacts/data/processed/regime_input.csv",  # From notebook/notebooks/
    "../artifacts/data/processed/regime_input.csv",  # From notebook/
    "artifacts/data/processed/regime_input.csv",  # From project root
    "./artifacts/data/processed/regime_input.csv",  # From project root
]

print("🔍 Testing file path resolution...")

for path in possible_paths:
    if os.path.exists(path):
        print(f"✅ Found data file at: {path}")
        df = pd.read_csv(path)
        print(f"📊 Loaded dataset with shape: {df.shape}")
        print(f"📅 Date range: {df['Date'].min()} to {df['Date'].max()}")
        print(f"📈 Columns: {len(df.columns)}")
        break
else:
    print(
        "❌ Could not find the processed data file. Please run the ingestion pipeline first:"
    )
    print(
        "   python launch_host.py ingest --signal-input-path examples/EUR_USD_processed_signals.csv"
    )
