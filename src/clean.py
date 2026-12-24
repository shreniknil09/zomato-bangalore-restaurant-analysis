from pathlib import Path
import numpy as np
import pandas as pd

RAW_PATH = Path("data/raw/zomato.csv")
PROCESSED_DIR = Path("data/processed")

DROP_COLS = ["url", "phone", "menu_item", "reviews_list"]

TEXT_COLS = [
    "name",
    "address",
    "location",
    "online_order",
    "book_table",
    "rest_type",
    "dish_liked",
    "cuisines",
    "listed_in(type)",
    "listed_in(city)",
]


def clean_zomato(
    raw_path: Path = RAW_PATH, out_dir: Path = PROCESSED_DIR
) -> tuple[pd.DataFrame, pd.DataFrame]:
    if not raw_path.exists():
        raise FileNotFoundError(
            f"Raw file not found at {raw_path.resolve()}. Check data/raw/zomato.csv."
        )

    df = pd.read_csv(raw_path)
    raw_rows = len(df)
    raw_mem_mb = df.memory_usage(deep=True).sum() / (1024**2)

    # 1. Drop columns not needed for the market-entry analysis
    df = df.drop(columns=DROP_COLS, errors="ignore").copy()

    # 2. Trim extra spaces in text columns
    for col in TEXT_COLS:
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip()

    # 3. Clean 'rate' ("4.1/5", "3.9 /5", "NEW", "-") -> float
    # Save an 'is_new_rating' flag first so we can study NEW restaurants separately later
    rate_clean = df["rate"].astype("string").str.strip()
    df["is_new_rating"] = rate_clean.eq("NEW").fillna(False).astype(bool)

    df["rate"] = (
        rate_clean.replace({"NEW": pd.NA, "-": pd.NA, "": pd.NA})
        .str.replace(r"\s*/\s*5$", "", regex=True)
        .str.strip()
    )
    df["rate"] = pd.to_numeric(df["rate"], errors="coerce")

    # 4. Rename long columns to clean analyst-friendly names
    df = df.rename(
        columns={
            "approx_cost(for two people)": "cost_for_two",
            "listed_in(type)": "listing_type",
            "listed_in(city)": "listing_city",
        }
    )

    # 5. Clean 'cost_for_two' (strip commas like "1,200") -> numeric
    df["cost_for_two"] = pd.to_numeric(
        df["cost_for_two"]
        .astype("string")
        .str.replace(",", "", regex=False)
        .str.strip(),
        errors="coerce",
    )

    # 6. Create price bands: [0, 300), [300, 600), [600, 1000), [1000, inf)
    df["price_band"] = pd.cut(
        df["cost_for_two"],
        bins=[0, 300, 600, 1000, np.inf],
        labels=["Under 300", "300-600", "600-1000", "1000+"],
        right=False,
    )

    # 7. Build Table 2: Unique restaurants (1 row per name + address)
    # Sort by highest votes (and prefer rated over unrated if tied) before dropping duplicates
    df_unique = (
        df.sort_values(
            by=["votes", "rate"],
            ascending=[False, False],
            na_position="last",
        )
        .drop_duplicates(subset=["name", "address"], keep="first")
        .copy()
    )

    # 8. Standout upgrade: Bayesian-weighted rating on unique restaurants
    rated_mask = df_unique["rate"].notna()
    c_mean = df_unique.loc[rated_mask, "rate"].mean()
    m_votes = df_unique.loc[rated_mask, "votes"].quantile(0.75)

    df_unique["weighted_rate"] = (
        (df_unique["votes"] / (df_unique["votes"] + m_votes)) * df_unique["rate"]
        + (m_votes / (df_unique["votes"] + m_votes)) * c_mean
    ).round(3)

    # 9. Save both cleaned tables into data/processed/
    out_dir.mkdir(parents=True, exist_ok=True)
    listings_path = out_dir / "zomato_listings_clean.csv"
    unique_path = out_dir / "zomato_unique_restaurants.csv"

    df.to_csv(listings_path, index=False)
    df_unique.to_csv(unique_path, index=False)

    clean_mem_mb = df.memory_usage(deep=True).sum() / (1024**2)

    print("=== CLEANING COMPLETE ===")
    print(f"Raw memory usage:       {raw_mem_mb:.1f} MB")
    print(f"Clean listings memory:  {clean_mem_mb:.1f} MB")
    print(
        f"Listings table saved:   {listings_path} ({len(df):,} rows, {df.shape[1]} cols)"
    )
    print(
        f"Unique table saved:     {unique_path} ({len(df_unique):,} rows, {df_unique.shape[1]} cols)"
    )
    print(
        f"Rows dropped in dedup:  {raw_rows - len(df_unique):,} ({(raw_rows - len(df_unique)) / raw_rows * 100:.1f}%)"
    )

    print("\n=== 'rate' CHECK (FULL LISTINGS) ===")
    print(f"Valid numeric ratings:  {df['rate'].notna().sum():,}")
    print(f"Null ratings total:     {df['rate'].isna().sum():,}")
    print(f"Originally 'NEW':       {int(df['is_new_rating'].sum()):,}")
    print(f"Min / Max rating:       {df['rate'].min()} / {df['rate'].max()}")

    print("\n=== 'cost_for_two' CHECK (UNIQUE RESTAURANTS) ===")
    print(f"Valid numeric costs:    {df_unique['cost_for_two'].notna().sum():,}")
    print(f"Null costs:             {df_unique['cost_for_two'].isna().sum():,}")
    print(
        f"Min / Median / Max:     {df_unique['cost_for_two'].min()} / {df_unique['cost_for_two'].median()} / {df_unique['cost_for_two'].max()}"
    )
    print("\nPrice band counts (unique restaurants):")
    print(df_unique["price_band"].value_counts(dropna=False).sort_index())

    print("\n=== BAYESIAN WEIGHTED RATING PARAMS (UNIQUE) ===")
    print(f"City avg rating (C):    {c_mean:.3f}")
    print(f"75th pct votes (m):     {m_votes:.1f}")
    print(
        df_unique[["name", "location", "rate", "votes", "weighted_rate"]]
        .head(5)
        .to_string(index=False)
    )

    return df, df_unique


if __name__ == "__main__":
    clean_zomato()
