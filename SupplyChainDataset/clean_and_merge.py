"""
Supply Chain Dataset - Clean & Merge Script
Cleans all 5 CSV files and produces a unified denormalized output.
"""
import pandas as pd
import re
import os
from datetime import datetime

folder = r"E:\CSV FILES\SupplyChainDataset"
output_path = os.path.join(folder, "unified_supply_chain.csv")

# ============================================================
# 1. LOAD RAW DATA
# ============================================================
print("Loading raw data...")
orders = pd.read_csv(os.path.join(folder, "orders.csv"))
customers = pd.read_csv(os.path.join(folder, "customers.csv"))
products = pd.read_csv(os.path.join(folder, "products.csv"))
suppliers = pd.read_csv(os.path.join(folder, "suppliers.csv"))
warehouses = pd.read_csv(os.path.join(folder, "warehouses.csv"))

print(f"  orders: {orders.shape}")
print(f"  customers: {customers.shape}")
print(f"  products: {products.shape}")
print(f"  suppliers: {suppliers.shape}")
print(f"  warehouses: {warehouses.shape}")

# ============================================================
# 2. CLEAN REFERENCE TABLES FIRST
# ============================================================
print("\n--- Cleaning reference tables ---")

# --- customers.csv ---
# Strip whitespace from all string columns
customers["customer_name"] = customers["customer_name"].astype(str).str.strip().str.title()
# Validate customer_id format
customers["customer_id"] = customers["customer_id"].astype(str).str.strip()
print(f"  customers: names -> Title Case, stripped whitespace")

# --- products.csv ---
products["product_name"] = products["product_name"].astype(str).str.strip().str.title()
products["category"] = products["category"].astype(str).str.strip().str.title()
products["product_id"] = products["product_id"].astype(str).str.strip()
print(f"  products: names -> Title Case, categories -> Title Case")

# --- suppliers.csv ---
suppliers["supplier_name"] = suppliers["supplier_name"].astype(str).str.strip().str.title()
suppliers["supplier_id"] = suppliers["supplier_id"].astype(str).str.strip()
print(f"  suppliers: names -> Title Case")

# --- warehouses.csv ---
warehouses["warehouse"] = warehouses["warehouse"].astype(str).str.strip()
warehouses["warehouse_id"] = warehouses["warehouse_id"].astype(str).str.strip()
# Normalize warehouse format: Location_WH_NNN (Title Case location, uppercase WH)
def normalize_wh(name):
    name = name.strip()
    # Replace variations like "WH " or " WH" or "_WH_" with standardized format
    # Pattern: location + WH + number
    m = re.match(r"^(.+?)\s*[_\s]*WH\s*[_\s]*(\d+)", name, re.IGNORECASE)
    if m:
        location = m.group(1).strip().title()
        num = m.group(2).zfill(3)
        return f"{location}_WH_{num}"
    return name.title()
warehouses["warehouse"] = warehouses["warehouse"].apply(normalize_wh)
print(f"  warehouses: normalized to Location_WH_NNN format")

# Build warehouse lookup (name -> warehouse_id)
wh_name_to_id = dict(zip(warehouses["warehouse"], warehouses["warehouse_id"]))
print(f"  warehouse lookup: {len(wh_name_to_id)} entries")

# ============================================================
# 3. CLEAN ORDERS (the main table)
# ============================================================
print("\n--- Cleaning orders ---")

# --- Strip all string columns ---
str_cols = orders.select_dtypes(include=["object"]).columns
for col in str_cols:
    orders[col] = orders[col].astype(str).str.strip()

# --- Standardize customer names (Title Case) ---
orders["customer_name"] = orders["customer_name"].str.title()
print("  customer names -> Title Case")

# --- Standardize product names (Title Case) ---
orders["product_name"] = orders["product_name"].str.title()
print("  product names -> Title Case")

# --- Standardize categories (Title Case) ---
orders["category"] = orders["category"].str.title()
print("  categories -> Title Case")

# --- Standardize warehouse names ---
orders["warehouse"] = orders["warehouse"].apply(lambda x: normalize_wh(str(x)))
print("  warehouses -> normalized")

# --- Standardize status values ---
status_map = {
    "delivered": "Delivered",
    "delivere": "Delivered",
    "delivred": "Delivered",
    "in transit": "In Transit",
    "in transi": "In Transit",
    "in trans": "In Transit",
    "processing": "Processing",
    "pending": "Pending",
    "returned": "Returned",
    "cancelled": "Cancelled",
    "delaye": "Delayed",
    "delayed": "Delayed",
}
orders["status"] = orders["status"].str.strip().str.lower().map(status_map).fillna(orders["status"].str.strip().str.title())
print("  statuses -> standardized")

# --- Clean currency values (remove $, commas) ---
def clean_currency(val):
    if pd.isna(val) or str(val).strip() in ["", "nan", "unknown", "null"]:
        return None
    val = str(val).replace("$", "").replace(",", "").strip()
    try:
        return float(val)
    except ValueError:
        return None

orders["unit_price"] = orders["unit_price"].apply(clean_currency)
print("  unit_price -> cleaned currency, numeric")

# --- Clean numeric columns ---
orders["quantity"] = pd.to_numeric(orders["quantity"], errors="coerce")
orders["shipping_cost"] = pd.to_numeric(orders["shipping_cost"], errors="coerce")
orders["lead_time_days"] = pd.to_numeric(orders["lead_time_days"], errors="coerce")
print("  quantity, shipping_cost, lead_time_days -> numeric")

# --- Parse dates (mixed formats) ---
def parse_date(date_str):
    if pd.isna(date_str) or str(date_str).strip() == "":
        return None
    date_str = str(date_str).strip()
    
    # Try various formats
    formats = [
        "%Y-%m-%d",       # 2025-01-07
        "%m-%d-%Y",       # 07-01-2025 (MM-DD-YYYY)
        "%d/%m/%Y",       # 25/01/2025 (DD/MM/YYYY)
        "%m/%d/%Y",       # 01/25/2025 (MM/DD/YYYY)
        "%Y/%m/%d",       # 2025/01/25
        "%d-%m-%Y",       # 25-01-2025
    ]
    
    for fmt in formats:
        try:
            parsed = datetime.strptime(date_str, fmt)
            return parsed.strftime("%Y-%m-%d")
        except ValueError:
            continue
    
    # Try pandas as fallback
    try:
        parsed = pd.to_datetime(date_str, dayfirst=False)
        return parsed.strftime("%Y-%m-%d")
    except:
        try:
            parsed = pd.to_datetime(date_str, dayfirst=True)
            return parsed.strftime("%Y-%m-%d")
        except:
            return None

orders["order_date"] = orders["order_date"].apply(parse_date)
null_dates = orders["order_date"].isna().sum()
print(f"  order_date -> standardized to YYYY-MM-DD ({null_dates} unparseable dates set to NaN)")

# --- Handle negative quantities: convert to absolute value ---
neg_qty = (orders["quantity"] < 0).sum()
orders["quantity"] = orders["quantity"].abs()
print(f"  negative quantities: {neg_qty} values converted to absolute")

# --- Handle missing values ---
# For unit_price: fill with median per category
median_price_by_cat = orders.groupby("category")["unit_price"].transform("median")
orders["unit_price"] = orders["unit_price"].fillna(median_price_by_cat)

# For shipping_cost: fill with 0 if missing
orders["shipping_cost"] = orders["shipping_cost"].fillna(0)

# For lead_time_days: fill with median
orders["lead_time_days"] = orders["lead_time_days"].fillna(orders["lead_time_days"].median())

# For quantity: fill with median if missing
orders["quantity"] = orders["quantity"].fillna(orders["quantity"].median())

# For tracking IDs: mark as "Unknown" if missing
orders["tracking"] = orders["tracking"].fillna("Unknown")

print("  missing values -> imputed")

# ============================================================
# 4. VALIDATE FOREIGN KEYS
# ============================================================
print("\n--- Validating foreign keys ---")

valid_customers = set(customers["customer_id"])
valid_products = set(products["product_id"])
valid_suppliers = set(suppliers["supplier_id"])

orphan_customers = (~orders["customer_id"].isin(valid_customers)).sum()
orphan_products = (~orders["product_id"].isin(valid_products)).sum()
orphan_suppliers = (~orders["supplier_id"].isin(valid_suppliers))

print(f"  orphan customer_ids: {orphan_customers}")
print(f"  orphan product_ids: {orphan_products}")
print(f"  orphan supplier_ids: {orphan_suppliers}")

# For warehouse matching - normalize warehouse names in orders to match warehouses table
orders["warehouse"] = orders["warehouse"].apply(lambda x: normalize_wh(str(x)))
wh_names_in_warehouses = set(warehouses["warehouse"])
orphan_wh = (~orders["warehouse"].isin(wh_names_in_warehouses)).sum()
print(f"  orphan warehouses: {orphan_wh}")

# ============================================================
# 5. MERGE ALL TABLES INTO ONE UNIFIED CSV
# ============================================================
print("\n--- Merging tables ---")

# Merge orders with customers
merged = orders.merge(
    customers.rename(columns={"customer_name": "customer_name_ref"}),
    on="customer_id",
    how="left"
)

# Merge with products
merged = merged.merge(
    products.rename(columns={"product_name": "product_name_ref", "category": "category_ref"}),
    on="product_id",
    how="left"
)

# Use the reference table values for product_name and category (authoritative source)
merged["product_name"] = merged["product_name_ref"].fillna(merged["product_name"])
merged["category"] = merged["category_ref"].fillna(merged["category"])
merged.drop(columns=["product_name_ref", "category_ref"], inplace=True)

# Merge with suppliers (supplier_name not in orders, so just validate)
merged = merged.merge(
    suppliers.rename(columns={"supplier_name": "supplier_name"}),
    on="supplier_id",
    how="left"
)

# Merge with warehouses
merged = merged.merge(
    warehouses.rename(columns={"warehouse": "warehouse_name_ref", "warehouse_id": "warehouse_id"}),
    left_on="warehouse",
    right_on="warehouse_name_ref",
    how="left"
)

# Use warehouse_id from reference
# Keep the normalized warehouse name from orders

print(f"  Final merged shape: {merged.shape}")
print(f"  Final columns: {list(merged.columns)}")

# Reorder columns for clarity
final_cols = [
    "order_id", "order_date",
    "customer_id", "customer_name",
    "product_id", "product_name", "category",
    "supplier_id", "supplier_name",
    "warehouse", "warehouse_id",
    "status", "quantity", "unit_price", "shipping_cost",
    "lead_time_days", "tracking"
]

# Only include columns that exist
final_cols = [c for c in final_cols if c in merged.columns]
merged = merged[final_cols]

# Save
merged.to_csv(output_path, index=False)
print(f"\n=== OUTPUT ===")
print(f"  File: {output_path}")
print(f"  Rows: {len(merged)}")
print(f"  Columns: {len(merged.columns)}")
print(f"  Size: {os.path.getsize(output_path) / 1024 / 1024:.1f} MB")

# Final quality check
print(f"\n=== FINAL QUALITY CHECK ===")
print(f"  Null counts:\n{merged.isnull().sum().to_string()}")
print(f"  Duplicate rows: {merged.duplicated().sum()}")
print(f"  Status distribution:\n{merged['status'].value_counts().to_string()}")
print(f"  Category distribution:\n{merged['category'].value_counts().to_string()}")
print(f"  Date range: {merged['order_date'].min()} to {merged['order_date'].max()}")
print(f"  Quantity: min={merged['quantity'].min()}, max={merged['quantity'].max()}")
print(f"  Unit price: min={merged['unit_price'].min()}, max={merged['unit_price'].max()}")

print("\nDone!")
