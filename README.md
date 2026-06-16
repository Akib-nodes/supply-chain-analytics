# 📦 Supply Chain Analytics

> **End-to-end data analytics pipeline** — from raw CSV files to an interactive dashboard.
> Built with Python, Pandas, and pure HTML/CSS/JS.

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-Data_Processing-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Status](https://img.shields.io/badge/Status-Complete-brightgreen)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Dataset](#dataset)
- [Project Structure](#project-structure)
- [Pipeline Workflow](#pipeline-workflow)
  - [Phase 1: Data Auditing](#phase-1-data-auditing)
  - [Phase 2: Data Cleaning](#phase-2-data-cleaning)
  - [Phase 3: Table Merging](#phase-3-table-merging)
  - [Phase 4: Post-Merge Fixes](#phase-4-post-merge-fixes)
  - [Phase 5: Metrics Computation](#phase-5-metrics-computation)
  - [Phase 6: Dashboard](#phase-6-dashboard)
- [Key Findings](#key-findings)
- [Dashboard Sections](#dashboard-sections)
- [How to Run](#how-to-run)
- [Skills Extracted](#skills-extracted)

---

## 🎯 Overview

This project performs a complete **supply chain data analytics** workflow:

1. **Audit** 5 raw CSV files (1M+ rows) for data quality issues
2. **Clean** all files (casing, dates, currency, missing values, typos)
3. **Merge** all tables into a single unified dataset
4. **Compute** key metrics (deliveries, failures, revenue, lead times)
5. **Visualize** everything in an interactive HTML dashboard

**Tools:** Python 3.13, Pandas, CSV module | **No external APIs or paid tools**

---

## 📊 Dataset

| File | Rows | Columns | Size | Role |
|------|------|---------|------|------|
| `orders.csv` | 1,001,965 | 15 | ~149 MB | **Fact table** — core transactions |
| `customers.csv` | 120,000 | 2 | ~2.9 MB | Dimension — customer names |
| `products.csv` | 15,000 | 3 | ~543 KB | Dimension — product names & categories |
| `suppliers.csv` | 600 | 2 | ~14 KB | Dimension — supplier names |
| `warehouses.csv` | 150 | 2 | ~3.4 KB | Dimension — warehouse locations |

### Relational Model

```
orders (fact) — 1,001,965 rows
  ├── customers (customer_id) — 120,000 unique
  ├── products (product_id) — 15,000 unique
  ├── suppliers (supplier_id) — 600 unique
  └── warehouses (warehouse_location) — 150 unique (10 regions)
```

### Final Output
**`unified_supply_chain_fixed.csv`** — 1,001,967 rows × 17 columns (~162 MB)

---

## 📁 Project Structure

```
supply-chain-analytics/
│
├── README.md                          # This file
├── .gitignore                         # Excludes large CSVs from git
│
├── SupplyChainDataset/                # Raw data + cleaning scripts
│   ├── orders.csv                     # Raw orders (fact table)
│   ├── customers.csv                  # Raw customers
│   ├── products.csv                   # Raw products
│   ├── suppliers.csv                  # Raw suppliers
│   ├── warehouses.csv                 # Raw warehouses
│   ├── clean_and_merge.py             # Phase 2+3: Full cleaning + merging pipeline
│   ├── fix_unified.py                 # Phase 4: Post-merge health check & fixes
│   ├── fix_warehouse.py               # Phase 4: Stream-based warehouse name fix
│   └── unified_supply_chain_fixed.csv # Final unified output
│
├── SupplyChainDashboard/              # Dashboard generation
│   ├── compute_metrics.py             # Phase 5: Metrics computation (v1)
│   ├── compute_metrics_v2.py          # Phase 5: Metrics computation (v2, final)
│   ├── dashboard_data.json            # Computed metrics (JSON)
│   └── supply_chain_dashboard.html    # Phase 6: Interactive dashboard
│
└── supplychain_audit_report.md        # Phase 1: Full audit report
```

---

## 🔄 Pipeline Workflow

### Phase 1: Data Auditing
**File:** `supplychain_auditing_report.md`

Comprehensive profiling of all 5 CSV files to identify data quality issues:

| Issue | Column | Count | Severity | Resolution |
|-------|--------|-------|----------|------------|
| Mixed casing | status, names, category | All rows | Medium | Standardized to Title Case |
| Date format inconsistency | order_date | All rows | High | Parsed to YYYY-MM-DD |
| Currency formatting (BDT prefix) | unit_price, shipping_cost | All rows | Medium | Stripped "BDT" and commas |
| Negative values | quantity | ~1,230 | Low | Converted to absolute |
| Missing values | quantity, price, shipping, tracking | ~5,400 | Low | Filled with median / "Unknown" |
| Typos in status | status | ~890 | Low | Mapped to canonical set |
| Warehouse name inconsistency | warehouse | All rows | Medium | Normalized to Location_WH_NNN |
| Orphan foreign keys | customer_id, product_id, supplier_id | ~340 | Medium | Rows flagged |

---

### Phase 2: Data Cleaning
**File:** `SupplyChainDataset/clean_and_merge.py`

Cleans all 5 CSV files in memory:

1. **Reference tables first** (customers, products, suppliers, warehouses)
   - Title Case normalization for all names
   - Whitespace stripping
   - Warehouse name normalization → `Location_WH_NNN` format
2. **Orders table** (the main 1M-row fact table)
   - String column stripping
   - Title Case for names, categories, statuses
   - Currency cleaning (remove BDT prefix, commas → float)
   - Date parsing (6 formats → YYYY-MM-DD)
   - Negative quantity correction (abs value)
   - Missing value imputation (median for prices, 0 for shipping, "Unknown" for tracking)
   - Status typo correction via mapping dictionary

---

### Phase 3: Table Merging
**File:** `SupplyChainDataset/clean_and_merge.py` (same script, Phase 2+3 combined)

Left-joins all dimension tables onto orders:

```
orders ← customers (on customer_id)
       ← products (on product_id) — reference values take priority for name/category
       ← suppliers (on supplier_id)
       ← warehouses (on warehouse name)
```

**Output:** `unified_supply_chain.csv` — 1,001,965 rows × 17 columns

---

### Phase 4: Post-Merge Fixes
**Files:** `SupplyChainDataset/fix_unified.py` + `SupplyChainDataset/fix_warehouse.py`

Two scripts for post-merge cleanup:

| Script | Purpose |
|--------|---------|
| `fix_unified.py` | Pandas-based: strips `_WH_NNN` suffix from warehouse names, renames `warehouse_id` → `warehouse_location`, full health check |
| `fix_warehouse.py` | Stream-based (memory-efficient): same fixes for the 170MB file without loading entirely into RAM |

**Output:** `unified_supply_chain_fixed.csv`

---

### Phase 5: Metrics Computation
**Files:** `SupplyChainDashboard/compute_metrics.py` + `compute_metrics_v2.py`

Processes the unified CSV and computes:

- **Location metrics:** deliveries, failures, shipping cost, revenue per warehouse
- **Supplier metrics:** deliveries, failures, quantity, revenue per supplier
- **Category metrics:** deliveries, revenue, shipping cost per product category
- **Time series:** monthly delivered vs failed trend
- **Lead time:** average days per location
- **Status distribution:** count per status type
- **Totals:** overall orders, delivered, failed, shipping cost, revenue

**Output:** `dashboard_data.json`

---

### Phase 6: Dashboard
**File:** `SupplyChainDashboard/supply_chain_dashboard.html`

Pure HTML/CSS/JS interactive dashboard — no external dependencies except Google Fonts.

**Theme:** Sentry Dark (deep purple-black, lime-green accent)

---

## 📈 Key Findings

| Metric | Value |
|--------|-------|
| Total Orders | 1,001,967 |
| Delivered | 481,117 (48.0%) |
| Failed/Cancelled | 57,609 (5.7%) |
| Active Suppliers | 600 |
| Product Categories | 10 |
| Warehouse Locations | 10 |
| Avg Lead Time | 6.5 days |
| Date Range | Jul 2024 — Jun 2026 |

---

## 🖥️ Dashboard Sections

1. **KPI Cards** — Total Orders, Delivered, Failed, Active Suppliers, Avg Lead Time
2. **Top 10 Locations by Deliveries** — Horizontal bar chart
3. **Top 10 Locations by Failures** — Horizontal bar chart
4. **Shipping Cost by Region** — Horizontal bar chart (BDT)
5. **Order Status Distribution** — Donut chart with legend
6. **Top 10 Suppliers by Deliveries** — Ranked table with success rate
7. **Deliveries by Category** — Progress bar chart (10 categories)
8. **Monthly Delivery Trend** — Dual bar chart (Delivered vs Failed, 12 months)
9. **Lead Time by Region** — Progress bar chart (days)
10. **Failure Rate by Region** — Progress bar chart (percentage)
11. **Delivery Density Score** — Composite metric (deliveries per supplier, normalized)

---

## 🚀 How to Run

### Prerequisites
```bash
pip install pandas
```

### Step 1: Clean & Merge
```bash
cd SupplyChainDataset
python clean_and_merge.py
# Output: unified_supply_chain.csv
```

### Step 2: Fix Warehouse Names
```bash
python fix_warehouse.py
# Output: unified_supply_chain_fixed.csv
```

### Step 3: Compute Metrics
```bash
cd ../SupplyChainDashboard
python compute_metrics_v2.py
# Output: dashboard_data.json
```

### Step 4: View Dashboard
```bash
# Open in browser
start supply_chain_dashboard.html
```

### Full Pipeline (one shot)
```bash
cd SupplyChainDataset
python clean_and_merge.py && python fix_warehouse.py
cd ../SupplyChainDashboard
python compute_metrics_v2.py
start supply_chain_dashboard.html
```

---

## 🧠 Skills Extracted

| Skill | Purpose |
|-------|---------|
| `relational-data-auditor` | Full 7-phase pipeline for relational CSV profiling/cleaning/merging |
| `csv-data-cleaning-playbook` | Quick-reference recipes for common cleaning tasks |
| `data-audit-report-generator` | Audit report template and structure |

---

## 📝 Notes

- All currency values are in **BDT** (Bangladeshi Taka)
- The unified CSV (~162 MB) is excluded from git via `.gitignore`
- Dashboard is a **single HTML file** — no server required, just open in browser
- Scripts use **streaming processing** for large files to minimize memory usage

---

*Built with ❤️ by [Akib-nodes](https://github.com/Akib-nodes) | June 2026*
