#!/usr/bin/env python3
"""Verify the data file is accessible"""

import pandas as pd
import os

# Test file loading from current directory
file_path = "artifacts/data/processed/regime_input.csv"
print(f"Testing file path: {file_path}")
print(f"Current working directory: {os.getcwd()}")

if os.path.exists(file_path):
    print("✅ File exists!")
    df = pd.read_csv(file_path)
    print(f"📊 Dataset shape: {df.shape}")
    print(f"📅 Date range: {df['Date'].min()} to {df['Date'].max()}")
    print(f"📈 Columns: {len(df.columns)}")
else:
    print("❌ File not found!")
    print("Files in artifacts/data/processed/:")
    if os.path.exists("artifacts/data/processed"):
        print(os.listdir("artifacts/data/processed"))
