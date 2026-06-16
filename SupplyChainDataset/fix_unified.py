"""
Supply Chain Unified CSV - Health Check & Fix Script
Fixes:
  1. Warehouse column: strip _WH_NNN suffix, keep only location name
  2. Rename column 'warehouse_id' to 'warehouse_location'
"""
import pandas as pd
import os

path = r"E:\CSV FILES\SupplyChainDataset\unified_supply_chain.csv"

print("Loading unified CSV...")
df = pd.read_csv(path)
print(f"Shape: {df.shape}")
print(f"Columns: {list(df.columns)}")

# ============================================================
# HEALTH CHECK
# ============================================================
print("\n" + "=" * 60)
print("HEALTH CHECK")
print("=" * 60)

print(f"\nNull counts:\n{df.isnull().sum().to_string()}")
print(f"\nDuplicate rows: {df.duplicated().sum()}")
print(f"\nDtypes:\n{df.dtypes.to_string()}")
print(f"\nStatus distribution:\n{df['status'].value_counts().to_string()}")
print(f"\nCategory distribution:\n{df['category'].value_counts().to_string()}")
print(f"\nDate range: {df['order_date'].min()} to {df['order_date'].max()}")
print(f"Quantity: min={df['quantity'].min()}, max={df['quantity'].max()}, mean={df['quantity'].mean():.1f}")
print(f"Unit price: min={df['unit_price'].min()}, max={df['unit_price'].max()}, mean={df['unit_price'].mean():.1f}")
print(f"Shipping cost: min={df['shipping_cost'].min()}, max={df['shipping_cost'].max()}")
print(f"Lead time: min={df['lead_time_days'].min()}, max={df['lead_time_days'].max()}")

# Remaining issues
print(f"\n--- Remaining Issues ---")
print(f"Empty warehouse_id: {(df['warehouse_id'].isna() | (df['warehouse_id'] == '')).sum()}")
print(f"Empty supplier_name: {(df['supplier_name'].isna() | (df['supplier_name'] == '')).sum()}")
print(f"Empty customer_name: {(df['customer_name'].isna() | (df['customer_name'] == '')).sum()}")
print(f"Empty product_name: {(df['product_name'].isna() | (df['product_name'] == '')).sum()}")
print(f"Empty category: {(df['category'].isna() | (df['category'] == '')).sum()}")
print(f"Empty unit_price: {df['unit_price'].isna().sum()}")
print(f"Empty quantity: {df['quantity'].isna().sum()}")
print(f"Zero quantity: {(df['quantity'] == 0).sum()}")
print(f"Negative unit_price: {(df['unit_price'] < 0).sum()}")
print(f"Negative shipping_cost: {(df['shipping_cost'] < 0).sum()}")

# Warehouse format check
print(f"\nWarehouse values containing '_WH_': {df['warehouse'].str.contains('_WH_', na=False).sum()} out of {len(df)}")
print(f"Sample warehouse values BEFORE fix: {sorted(df['warehouse'].unique())[:15].tolist()}")

# ============================================================
# FIX 1: Strip _WH_NNN from warehouse names
# ============================================================
print("\n" + "=" * 60)
print("FIX 1: Cleaning warehouse names (removing _WH_NNN suffix)")
print("=" * 60)

df["warehouse"] = df["warehouse"].str.replace(r"_WH_\d+", "", regex=True).str.strip()
print(f"Sample warehouse values AFTER fix: {sorted(df['warehouse'].unique()).tolist()}")

# ============================================================
# FIX 2: Rename warehouse_id to warehouse_location
# ============================================================
print("\n" + "=" * 60)
print("FIX 2: Renaming 'warehouse_id' -> 'warehouse_location'")
print("=" * 60)

df.rename(columns={"warehouse_id": "warehouse_location"}, inplace=True)
print(f"Columns after rename: {list(df.columns)}")

# ============================================================
# SAVE
# ============================================================
print("\n" + "=" * 60)
print("SAVING FIXED FILE")
print("=" * 60)

df.to_csv(path, index=False)
size_mb = os.path.getsize(path) / 1024 / 1024
print(f"Saved to: {path}")
print(f"Rows: {len(df)}")
print(f"Columns: {len(df.columns)}")
print(f"Size: {size_mb:.1f} MB")

# Final verification
print(f"\n--- Final Verification ---")
print(f"Null counts:\n{df.isnull().sum().to_string()}")
print(f"Duplicate rows: {df.duplicated().sum()}")
print(f"\nFirst 3 rows:")
print(df.head(3).to_string())

print("\nDone!")
