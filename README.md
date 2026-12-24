# Zomato Bangalore Restaurant Market Entry Analysis

[![Live Streamlit App](https://img.shields.io/badge/Live%20Demo-Streamlit-E23744?style=for-the-badge&logo=streamlit&logoColor=white)](https://zomato-bangalore-restaurant-analysis-mtj9yfm9pubf2bfmaqb5as.streamlit.app/)

**Live Interactive App:** [Open Zomato Bangalore Market Entry Explorer](https://zomato-bangalore-restaurant-analysis-mtj9yfm9pubf2bfmaqb5as.streamlit.app/)

An end-to-end Data Analytics project answering **where to open, what cuisine to serve, what price band to target, and whether online ordering matters** for a first-time restaurant owner entering Bangalore with a fixed budget.

## Dashboard Preview
![Zomato Bangalore Power BI Dashboard](dashboard/preview.png)

*(Download `dashboard/zomato_dashboard.pbix` to explore the interactive Power BI report locally.)*

## Executive Summary (Headline KPIs)
Across **12,499 unique restaurants** (`9,494` rated):
- **Average rating:** `3.63 / 5`
- **Online ordering adoption:** `52.6%` of all unique venues (`61.1%` among rated venues)
- **Median cost for two:** `₹400`
- **Primary market channel (51,717 listings):** `Delivery` accounts for **`50.2%`** (`25,942` listings), ahead of `Dine-out` (`34.4%`, `17,779`) and `Desserts` (`6.9%`, `3,593`)

## Key Findings

### 1. Online Ordering Drives Visibility More Than Ratings
Among the `9,494` rated unique restaurants:

| Online Ordering | Rated Venues | Avg Rating | Median Votes |
| :--- | ---: | ---: | ---: |
| **Yes** | 5,801 | 3.65 | **72** |
| **No** | 3,693 | 3.59 | 30 |

Enabling online ordering is associated with a modest **`+0.06` rating edge** (`3.65` vs. `3.59`), but **`2.4×` higher median votes** (`72` vs. `30`)—a strong proxy for customer reach and review activity. *(Correlation does not prove causation; established venues are also more likely to adopt delivery platforms.)*

### 2. Best Opportunity Areas Depend on Budget
Top areas ranked by composite `opportunity_score` (balancing strong ratings against lower venue counts):

**Overall Top 5**

| Location | Venues | Avg Rating | Weighted Rating | Median Cost (₹) | Online Order % | Score |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Lavelle Road** | 56 | 4.08 | 3.99 | ₹1,200 | 32.1% | 4.35 |
| **Koramangala 3rd Block** | 23 | 3.93 | 3.84 | ₹500 | 52.2% | 3.40 |
| **St. Marks Road** | 35 | 3.92 | 3.86 | ₹650 | 37.1% | 3.18 |
| **Race Course Road** | 30 | 3.87 | 3.82 | ₹1,000 | 23.3% | 2.84 |
| **Church Street** | 57 | 3.88 | 3.87 | ₹700 | 50.9% | 2.82 |

**Budget-Friendly Top 5 (`Median Cost ≤ ₹600`)**

| Location | Venues | Avg Rating | Weighted Rating | Median Cost (₹) | Online Order % | Score |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Koramangala 3rd Block** | 23 | 3.93 | 3.84 | ₹500 | 52.2% | 3.40 |
| **Sadashiv Nagar** | 32 | 3.79 | 3.79 | ₹575 | 31.3% | 2.47 |
| **Residency Road** | 83 | 3.84 | 3.81 | ₹600 | 39.8% | 1.74 |
| **Cunningham Road** | 49 | 3.74 | 3.75 | ₹600 | 57.1% | 1.55 |
| **Vasanth Nagar** | 54 | 3.74 | 3.75 | ₹400 | 44.4% | 1.36 |

### 3. Niche High-Rated Cuisines Carry Premium Price Tags
Among niche cuisines (`25–249` venues, `≥ 15` rated), top weighted ratings cluster at `₹1,000–₹1,500`—well above Bangalore's `₹400` city-wide median:

| Cuisine | Venues | Avg Rating | Weighted Rating | Median Cost (₹) | Median Votes | Existing in Koramangala 3rd Block |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Mediterranean** | 89 | 4.20 | 4.10 | ₹1,500 | 654 | 0 |
| **European** | 109 | 4.18 | 4.10 | ₹1,500 | 695 | 1 |
| **Japanese** | 47 | 4.21 | 4.04 | ₹1,500 | 361 | 0 |
| **Steak** | 78 | 4.05 | 3.98 | ₹1,000 | 614 | 0 |
| **Asian** | 216 | 4.07 | 3.97 | ₹1,200 | 279 | 4 |

### 4. Price Band Sweet Spot: Volume vs. Engagement (`12,433` Priced Venues)

| Price Band (₹) | Venues | Share | Rated % | Avg Rating | Weighted Rating | Median Votes | Online Order % |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **Under 300** | 3,192 | 25.7% | 62.7% | 3.55 | 3.65 | 8 | 42.1% |
| **300–600** | 5,974 | **48.0%** | 74.8% | 3.55 | 3.65 | 21 | 57.1% |
| **600–1000** | 2,224 | 17.9% | 89.5% | 3.67 | 3.71 | 95 | **66.1%** |
| **1000+** | 1,043 | 8.4% | **95.7%** | **4.03** | **3.96** | **391** | 34.1% |

- **`300–600`** holds nearly half the market (`48.0%`) but suffers heavy competition and low engagement (`21` median votes).
- **`600–1000`** hits the **highest online ordering adoption (`66.1%`)** and earns **`4.5×` more median votes** than `300–600` (`95` vs. `21`).
- **`1000+`** posts top ratings (`4.03` avg) and votes (`391`), but represents only `8.4%` of venues and relies heavily on dine-in rather than delivery (`34.1%` online ordering).

## Market-Entry Recommendation
**Avoid directly transplanting a `₹1,500` fine-dining niche into a `₹500` neighborhood.** Instead, choose one of two aligned strategies depending on capital:

1. **Mid-Budget / Delivery-First Entry (Recommended for a First-Time Owner)**
   - **Location:** **Koramangala 3rd Block** (top budget opportunity score `3.40`, `23` venues, `52.2%` online order adoption) — or **Residency Road** (`₹600` median) if stronger dine-in foot traffic is preferred.
   - **Price Band:** **`₹600–₹1,000` for two** (or top end of `₹300–₹600` for fast-casual formats) to escape `48.0%` mass-market crowding while capturing the highest delivery adoption (`66.1%`).
   - **Cuisine Angle:** Test an **accessible, delivery-friendly Mediterranean or Asian format** (bowls, wraps, combo meals priced below the category's `₹1,200–₹1,500` dine-in median)—`0` existing Mediterranean venues and only `4` Asian venues sit inside Koramangala 3rd Block.
   - **Channel:** Launch with **online ordering on Day 1** (`Delivery` represents `50.2%` of all listings and aligns with `2.4×` higher median votes). Consider a **Desserts add-on** (`₹350` median cost, `3.78` avg rating) to lift average order value.
2. **Higher-Capital / Dine-In Differentiation**
   - **Location:** **Lavelle Road** (overall #1 opportunity score `4.35`, `4.08` avg rating, `₹1,200` median cost), where diners already match the `₹1,000–₹1,500` willingness-to-pay for **Mediterranean, European, Japanese, or Steak**.

## Data Limitations & Caveats
Before committing lease capital, validate these gaps outside this dataset:
- **No financials or unit economics:** Zomato ratings and votes cannot measure **commercial rent, food/labor costs, commission fees, order volume, or profit margins**.
- **Neighborhood boundary spillover:** `Koramangala 3rd Block` is counted separately from adjacent Koramangala blocks, so real-world walking and delivery competition from neighboring blocks is higher than `23` venues.
- **Snapshot & selection bias:** This dataset represents a historical static snapshot (not current 2026 openings/closures), and lower-priced bands have far fewer rated venues (`62.7%` rated in `Under 300` vs. `95.7%` in `1000+`), reflecting higher churn or review sparsity among budget newcomers.

## Data Cleaning & Methodology
- **Raw dataset:** Zomato Bangalore Restaurants (Kaggle) — `51,717` rows, `17` columns (`552.1 MB` in memory).
- **Columns dropped:** `url`, `phone`, `menu_item`, `reviews_list` (reduced clean listings table to `14.6 MB`).
- **Ratings (`rate`):** Stripped `/5` (handling both `3.9/5` and `3.9 /5`), converted `NEW` (`2,208` rows) and `-` (`69` rows) to nulls, preserved an `is_new_rating` flag (`41,665` valid ratings ranging `1.8–4.9` and `10,052` nulls across the full listings table; `9,494` rated across unique venues).
- **Deduplication:** Separated `39,218` duplicate `(name, address)` listing rows (`75.8%`) into two clean analytical tables:
  - `data/processed/zomato_listings_clean.csv` — `51,717` rows, `15` columns (for listing-type analysis).
  - `data/processed/zomato_unique_restaurants.csv` — `12,499` rows, `16` columns (for unique venue metrics).
- **Cost (`cost_for_two`):** Removed commas across `6,917` rows and cast to numeric (`12,433` valid, `66` null; min `₹40`, median `₹400`, max `₹6,000`).
- **Bayesian-weighted rating:** Added `weighted_rate` (`C = 3.627`, `m = 188.0` votes) to prevent low-vote outliers from skewing area and cuisine rankings.

## Project Structure
```text
├── dashboard/
│   ├── zomato_dashboard.pbix # Interactive 1-page Power BI dashboard
│   └── preview.png           # Dashboard screenshot
├── data/
│   ├── raw/                  # Raw Kaggle CSV (gitignored) + download note
│   └── processed/            # Cleaned tables & summary CSV exports
├── notebooks/
│   └── 01_eda_story.ipynb    # Narrative EDA & charts
├── reports/figures/          # Saved matplotlib/seaborn charts
├── src/
│   ├── inspect_data.py       # Initial schema, null, string & duplicate audit
│   └── clean.py              # Reproducible cleaning & feature pipeline
├── tests/
│   └── test_data_quality.py  # 8 automated unittest data-quality checks
├── .streamlit/
│   └── config.toml           # Custom Zomato Red Streamlit theme
├── app.py                    # Interactive 3-tab Streamlit web app
├── requirements.txt
└── README.md
```

## Quality Verification & Local Setup
Run the automated data-quality suite (`8/8` passing):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
# Place zomato.csv inside data/raw/
python src/clean.py
python -m unittest discover -s tests -v
```
