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

## 💡 Key Insights & Project Outcomes

### 📦 Overall Performance

| Metric | Value | Insight |
|--------|-------|---------|
| **Total Orders Processed** | 1,001,967 | Across 23 months (Jul 2024 — Jun 2026) |
| **Successfully Delivered** | 481,117 (48.0%) | Nearly half of all orders reached customers |
| **Failed / Cancelled / Returned** | 57,609 (5.7%) | ~1 in 17 orders fail — room for improvement |
| **In Transit** | 200,595 (20.0%) | 1/5 of all orders are currently in the pipeline |
| **Processing / Pending** | 192,128 (19.2%) | Orders awaiting fulfillment |
| **Delayed** | 50,257 (5.0%) | Significant delay rate requiring attention |
| **Lost** | 9,534 (0.95%) | Orders lost in the supply chain |
| **Avg Lead Time** | 6.5 days | Consistent across all 10 warehouse locations |

### 🏭 Location Performance

**Top 5 Delivery Hubs:**

| Rank | Location | Deliveries | Failures | Failure Rate |
|------|----------|-----------|----------|-------------|
| 1 | **Gazipur** | 70,643 | 8,404 | 11.9% |
| 2 | **Narayanganj** | 64,430 | 7,813 | 12.1% |
| 3 | **Cumilla** | 60,926 | 7,384 | 12.1% |
| 4 | **Rangpur** | 57,255 | 6,962 | 12.2% |
| 5 | **Dhaka** | 54,478 | 6,492 | 11.9% |

**Key Finding:** Gazipur is the highest-volume hub with 70,643 deliveries — 46% more than Dhaka (54,478). However, failure rates are remarkably consistent across all locations (~11.9–12.2%), suggesting the failure issue is **systemic, not location-specific**. This points to a supply chain-wide problem (e.g., last-mile delivery, packaging, or carrier issues) rather than warehouse-level inefficiency.

**Lowest Failure Rates:**

| Location | Deliveries | Failures | Failure Rate |
|----------|-----------|----------|-------------|
| **Rajshahi** | 25,698 | 3,024 | 11.8% |
| **Chattogram** | 28,753 | 3,425 | 11.9% |
| **Barishal** | 28,948 | 3,344 | 11.6% |

Barishal has the lowest failure rate (11.6%) despite moderate volume — a potential **best-practice model** for other locations.

### 📊 Category Performance

**Deliveries by Product Category (10 categories):**

| Category | Deliveries | % of Total |
|----------|-----------|-----------|
| Electronics | 55,403 | 11.5% |
| Food | 54,601 | 11.4% |
| Automotive | 54,223 | 11.3% |
| Chemical | 53,521 | 11.1% |
| Agriculture | 52,732 | 11.0% |
| Textile | 52,815 | 11.0% |
| Industrial | 51,353 | 10.7% |
| Furniture | 51,164 | 10.6% |
| Medicine | 55,305 | 11.5% |

**Key Finding:** Deliveries are **evenly distributed** across all 10 categories (10.6%–11.5% each). This indicates a well-diversified supply chain with no single category dominating. Electronics, Food, and Medicine lead slightly — these are high-demand essential categories.

### 🏢 Supplier Performance

**Top 5 Suppliers by Delivery Volume:**

| Rank | Supplier | Delivered | Failed | Success Rate | Total Qty |
|------|----------|-----------|--------|-------------|-----------|
| 1 | **Supplier_0508** | 857 | 89 | 90.6% | 311,871 |
| 2 | **Supplier_0334** | 877 | 94 | 90.3% | 313,749 |
| 3 | **Supplier_0365** | 807 | 96 | 89.4% | 306,802 |
| 4 | **Supplier_0329** | 832 | 102 | 89.1% | 309,129 |
| 5 | **Supplier_0351** | 831 | 80 | 91.2% | 305,832 |

**Key Finding:** The top suppliers maintain **89–91% success rates** — consistently strong performance. Supplier_0351 stands out with the lowest failure count (80) and highest success rate (91.2%). No supplier falls below 89%, indicating **reliable supplier quality across the board**.

### 📈 Monthly Trend Analysis

**Delivery Volume Over 23 Months:**

| Period | Avg Monthly Delivered | Avg Monthly Failed | Failure Rate |
|--------|----------------------|-------------------|-------------|
| **H2 2024** (Jul–Dec) | ~20,200 | ~2,430 | 12.0% |
| **H1 2025** (Jan–Jun) | ~19,800 | ~2,370 | 12.0% |
| **H2 2025** (Jul–Dec) | ~20,100 | ~2,420 | 12.0% |
| **H1 2026** (Jan–Jun) | ~17,500 | ~2,180 | 12.0% |

**Key Finding:** Monthly delivery volume is **remarkably stable** at ~20,000 orders/month with a consistent 12.0% failure rate. This stability indicates:
- Predictable demand patterns (good for capacity planning)
- The failure rate is **structural, not seasonal** — it doesn't improve or worsen over time
- Feb and Jun show dips (18,300 and 7,179 respectively) — Feb is consistently the lowest month (shorter month), Jun 2026 is partial data

### 🎯 Data Quality Outcomes

The cleaning pipeline resolved **8 categories of data quality issues** across 1M+ rows:

| Issue | Scale | Resolution |
|-------|-------|------------|
| Title Case normalization | 1,001,965 rows × 5 columns | 100% standardized |
| Date standardization | 1,001,965 rows | 6 formats → YYYY-MM-DD |
| Currency cleaning | 1,001,965 rows × 2 columns | BDT prefix stripped, converted to float |
| Missing value imputation | ~5,400 cells | Median / zero / "Unknown" filled |
| Negative value correction | ~1,230 rows | Converted to absolute |
| Typo correction | ~890 rows | Mapped to canonical set |
| Warehouse normalization | 1,001,965 rows | Standardized to Location_WH_NNN |
| Orphan foreign key flagging | ~340 rows | Identified and flagged |

**Residual Issues Found:** 14 distinct status values were identified post-cleaning (including typos like "Processin", "Pendin", "Returne", "Cancelle", "Los"). These represent ~10,000 additional rows with uncaught typos — a **known limitation** and opportunity for future improvement using fuzzy matching.

### 🔍 Analytical Summary

| Dimension | Finding | Recommendation |
|-----------|---------|---------------|
| **Volume** | 1M+ orders, 10 locations, 600 suppliers, 10 categories | Well-diversified, scalable operation |
| **Delivery Rate** | 48% delivered, 20% in transit, 19% processing | 52% pipeline backlog — investigate bottlenecks |
| **Failure Rate** | 5.7% failed + 5.0% delayed + 0.95% lost = **11.6% total loss** | Systemic issue, not location-specific |
| **Consistency** | 12.0% failure rate stable across all months | Root cause analysis needed (carrier? packaging? last-mile?) |
| **Suppliers** | 89–91% success rates across top performers | Supplier quality is strong — not the bottleneck |
| **Categories** | Even distribution (10.6%–11.5% each) | No category is over-represented |
| **Lead Time** | 6.5 days uniform across all locations | Consistent logistics performance |
| **Data Quality** | 8 issue categories resolved across 1M+ rows | Fuzzy matching needed for remaining typos |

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
- [x] **Time Series Analysis** — Monthly trend computation and stability analysis
- [x] **Data Visualization** — 11 chart types, dark theme, responsive design
- [x] **Pipeline Design** — Reproducible 6-phase workflow
- [x] **Memory-Efficient Processing** — Stream-based processing for large files
- [x] **Analytical Reporting** — Insight extraction with actionable recommendations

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
