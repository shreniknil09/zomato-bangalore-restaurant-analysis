<<<<<<< HEAD
﻿# Zomato Bangalore Restaurant Market Entry Analysis

An end-to-end Data Analytics project answering where to open, what cuisine to serve, what price band to target, and whether online ordering matters for a first-time restaurant owner entering Bangalore with a fixed budget.

## Dashboard Preview
![Zomato Bangalore Power BI Dashboard](dashboard/preview.png)

*(Download `dashboard/zomato_dashboard.pbix` to explore the interactive Power BI report locally.)*

## Business Questions
1. Do restaurants accepting online orders receive higher ratings and more votes?
2. Which Bangalore areas are crowded vs. under-served (fewer venues, strong ratings)?
3. Which cuisines are oversupplied vs. niche and highly rated?
4. Which price band for two people achieves the strongest ratings?

## Data Cleaning & Verified Metrics
- **Raw dataset:** Zomato Bangalore Restaurants (Kaggle) — `51,717` rows, `17` columns (`552.1 MB` in memory).
- **Columns dropped:** `url`, `phone`, `menu_item`, `reviews_list` (reduced clean listings table to `14.6 MB`).
- **Ratings (`rate`):** Stripped `/5` (handling both `3.9/5` and `3.9 /5`), converted `NEW` (`2,208` rows) and `-` (`69` rows) to nulls, preserved an `is_new_rating` flag. Result: `41,665` valid ratings (`1.8` to `4.9`), `10,052` null.
- **Deduplication:** Separated `39,218` duplicate `(name, address)` listing rows (`75.8%`) to produce two clean tables:
  - `data/processed/zomato_listings_clean.csv` — `51,717` rows, `15` columns (for listing-type analysis).
  - `data/processed/zomato_unique_restaurants.csv` — `12,499` rows, `16` columns (for unique venue counts).
- **Cost (`cost_for_two`):** Removed commas across `6,917` rows and cast to numeric (`12,433` valid, `66` null; min `₹40`, median `₹400`, max `₹6,000`).
- **Price bands (unique venues):** `Under 300` (`3,192`), `300-600` (`5,974`), `600-1000` (`2,224`), `1000+` (`1,043`).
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
=======
# zomato-bangalore-restaurant-analysis
>>>>>>> origin/main
