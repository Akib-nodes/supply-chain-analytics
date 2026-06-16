<h1 align="center">
  <img src="https://img.shields.io/badge/📦_Supply_Chain-Analytics-6a5fc1?style=for-the-badge" alt="Supply Chain Analytics">
</h1>

<p align="center">
  <b>End-to-End Data Analytics Portfolio Project</b><br>
  From messy raw CSV files → clean unified dataset → interactive dashboard<br>
  <i>1M+ rows • 5 relational tables • 6-phase pipeline • 11 dashboard visualizations</i>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/HTML/CSS/JS-Dashboard-E34F26?logo=html5&logoColor=white" alt="Dashboard">
  <img src="https://img.shields.io/badge/1M+_Rows-Processed-66bb6a" alt="Scale">
  <img src="https://img.shields.io/badge/License-MIT-yellow" alt="MIT License">
</p>

---

## 🎯 Dashboard Preview

<p align="center">
  <img src="assets/dashboard_preview.png" alt="Supply Chain Dashboard" width="900">
</p>

<p align="center">
  <i>Interactive dark-theme dashboard built with pure HTML/CSS/JS — no frameworks, no dependencies</i>
</p>

> **Full page view:** See [`assets/dashboard_full.png`](assets/dashboard_full.png) for the complete dashboard

---

## 📊 What This Project Demonstrates

This is not just a codebase — it's a **complete data analytics workflow** showcasing:

| Skill | What I Did |
|-------|-----------|
| 🔍 **Data Auditing** | Profiled 5 CSV files (1M+ rows), identified 8 categories of quality issues |
| 🧹 **Data Cleaning** | Standardized casing, dates, currency; fixed typos; imputed missing values |
| 🔗 **Data Merging** | Joined 5 relational tables into a unified denormalized dataset |
| 📈 **Metrics Engineering** | Computed 50+ KPIs across locations, suppliers, categories, and time |
| 📊 **Data Visualization** | Built an interactive 11-section dashboard with pure HTML/CSS/JS |
| 🔧 **Pipeline Engineering** | Designed a reproducible 6-phase pipeline with error handling |

---

## 🗂️ Dataset Overview

A **star-schema** supply chain dataset with 5 relational tables:

```
orders (fact table) — 1,001,965 rows
  ├── customers (customer_id) — 120,000 unique customers
  ├── products (product_id) — 15,000 unique products
  ├── suppliers (supplier_id) — 600 active suppliers
  └── warehouses (location) — 10 warehouse regions
```

| File | Rows | Size | Role |
|------|------|------|------|
| `orders.csv` | 1,001,965 | ~149 MB | **Fact table** — all transactions |
| `customers.csv` | 120,000 | ~2.9 MB | Customer dimension |
| `products.csv` | 15,000 | ~543 KB | Product dimension |
| `suppliers.csv` | 600 | ~14 KB | Supplier dimension |
| `warehouses.csv` | 150 | ~3.4 KB | Warehouse dimension |

**Final output:** `unified_supply_chain_fixed.csv` — 1,001,967 rows × 17 columns

---

## 🔄 The 6-Phase Pipeline

### Phase 1: Data Auditing 🔍
Profiled every file to find quality issues:

| Issue | Columns Affected | Resolution |
|-------|-----------------|------------|
| Mixed casing | All text columns | Standardized to Title Case |
| Date format inconsistency | `order_date` | Parsed 6 formats → YYYY-MM-DD |
| Currency formatting | `unit_price`, `shipping_cost` | Stripped "BDT" prefix & commas |
| Negative values | `quantity` | Converted to absolute |
| Missing values | 5 columns | Imputed with median / "Unknown" |
| Status typos | `status` | Mapped to canonical set via dictionary |
| Warehouse name inconsistency | `warehouse` | Normalized to `Location_WH_NNN` |
| Orphan foreign keys | 3 ID columns | Flagged for review |

### Phase 2: Data Cleaning 🧹
Cleaned all 5 tables in memory using Pandas:
- Reference tables first (customers, products, suppliers, warehouses)
- Fact table last (orders — 1M rows)
- Currency parsing, date normalization, typo correction, missing value imputation

### Phase 3: Table Merging 🔗
Left-joined all dimension tables onto orders:
```python
orders ← customers ← products ← suppliers ← warehouses
```
**Output:** Unified denormalized dataset (1M rows × 17 columns)

### Phase 4: Post-Merge Fixes 🔧
- Stripped warehouse suffixes (`_WH_NNN` → location name)
- Renamed columns for clarity
- Full health check: nulls, duplicates, dtypes, value ranges

### Phase 5: Metrics Computation 📈
Computed 50+ KPIs from the unified dataset:
- **Location metrics:** deliveries, failures, shipping cost, revenue per warehouse
- **Supplier metrics:** deliveries, failures, quantity, revenue per supplier
- **Category metrics:** deliveries, revenue, shipping cost per product category
- **Time series:** Monthly delivered vs failed trend
- **Lead time:** Average days per location
- **Status distribution:** Count per status type

### Phase 6: Dashboard 📊
Interactive HTML/CSS/JS dashboard with 11 visualization sections:

| # | Section | Chart Type |
|---|---------|-----------|
| 1 | KPI Cards | Metric cards (orders, delivered, failed, suppliers, lead time) |
| 2 | Top 10 Locations by Deliveries | Horizontal bar chart |
| 3 | Top 10 Locations by Failures | Horizontal bar chart |
| 4 | Shipping Cost by Region | Horizontal bar chart (BDT) |
| 5 | Order Status Distribution | Donut chart with legend |
| 6 | Top 10 Suppliers | Ranked table with success rate |
| 7 | Deliveries by Category | Progress bar chart (10 categories) |
| 8 | Monthly Delivery Trend | Dual bar chart (delivered vs failed) |
| 9 | Lead Time by Region | Progress bar chart (days) |
| 10 | Failure Rate by Region | Progress bar chart (percentage) |
| 11 | Delivery Density Score | Composite metric visualization |

---

## 📈 Key Findings

| Metric | Value |
|--------|-------|
| **Total Orders** | 1,001,967 |
| **Delivered** | 481,117 (48.0%) |
| **Failed/Cancelled** | 57,609 (5.7%) |
| **Active Suppliers** | 600 |
| **Product Categories** | 10 |
| **Warehouse Locations** | 10 |
| **Avg Lead Time** | 6.5 days |
| **Date Range** | Jul 2024 — Jun 2026 |

---

## 🚀 How to Run

### Prerequisites
```bash
pip install pandas
```

### Run the Full Pipeline
```bash
# Phase 2+3: Clean & Merge
cd SupplyChainDataset
python clean_and_merge.py

# Phase 4: Post-merge fixes
python fix_warehouse.py

# Phase 5: Compute metrics
cd ../SupplyChainDashboard
python compute_metrics_v2.py

# Phase 6: View dashboard
# Open supply_chain_dashboard.html in any browser
```

### Output Files
| File | Description |
|------|-------------|
| `SupplyChainDataset/unified_supply_chain_fixed.csv` | Clean unified dataset (~162 MB) |
| `SupplyChainDashboard/dashboard_data.json` | Computed metrics (JSON) |
| `SupplyChainDashboard/supply_chain_dashboard.html` | Interactive dashboard |

---

## 📁 Project Structure

```
supply-chain-analytics/
│
├── README.md                          # This file
├── .gitignore                         # Excludes large CSVs
├── assets/                            # Dashboard screenshots
│   ├── dashboard_preview.png          # Dashboard preview image
│   └── dashboard_full.png             # Full dashboard screenshot
│
├── SupplyChainDataset/                # Data pipeline
│   ├── orders.csv                     # Raw orders (fact table)
│   ├── customers.csv                  # Customer dimension
│   ├── products.csv                   # Product dimension
│   ├── suppliers.csv                  # Supplier dimension
│   ├── warehouses.csv                 # Warehouse dimension
│   ├── clean_and_merge.py             # Phase 2+3: Cleaning + merging
│   ├── fix_unified.py                 # Phase 4: Pandas-based fixes
│   └── fix_warehouse.py               # Phase 4: Stream-based fixes
│
├── SupplyChainDashboard/              # Analytics & visualization
│   ├── compute_metrics.py             # Phase 5: Metrics v1
│   ├── compute_metrics_v2.py          # Phase 5: Metrics v2 (final)
│   ├── dashboard_data.json            # Computed metrics
│   └── supply_chain_dashboard.html    # Phase 6: Interactive dashboard
│
└── supplychain_audit_report.md        # Phase 1: Full audit report
```

---

## 🛠️ Technical Stack

| Layer | Technology |
|-------|-----------|
| **Language** | Python 3.13 |
| **Data Processing** | Pandas, CSV module |
| **Visualization** | Pure HTML/CSS/JS (no frameworks) |
| **Theme** | Sentry Dark (deep purple-black, lime-green accent) |
| **Dependencies** | None (stdlib only for pipeline) |

---

## 🧠 Skills Demonstrated

This project showcases the following **data analytics competencies**:

- [x] **Relational Data Modeling** — Star schema design, foreign key validation
- [x] **Data Quality Assessment** — Systematic auditing of 5 tables, 8 issue categories
- [x] **Data Cleaning** — Title Case, date parsing, currency normalization, typo correction
- [x] **Missing Value Imputation** — Median fill, zero fill, categorical fill
- [x] **Table Merging** — Multi-table left joins with reference priority
- [x] **Metrics Engineering** — 50+ KPIs across 4 dimensions
- [x] **Time Series Analysis** — Monthly trend computation
- [x] **Data Visualization** — 11 chart types, dark theme, responsive design
- [x] **Pipeline Design** — Reproducible 6-phase workflow
- [x] **Memory-Efficient Processing** — Stream-based processing for large files

---

## 📝 Notes

- All currency values are in **BDT** (Bangladeshi Taka)
- The unified CSV (~162 MB) is excluded from git via `.gitignore`
- Dashboard is a **single HTML file** — no server required, just open in browser
- Pipeline uses **streaming processing** for large files to minimize memory usage
- All scripts use only Python standard library + Pandas (no paid tools or APIs)

---

<p align="center">
  <b>Built with ❤️ as a Data Analytics Portfolio Project</b><br>
  <a href="https://github.com/Akib-nodes">Akib-nodes</a> | June 2026
</p>
