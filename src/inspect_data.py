from pathlib import Path
import pandas as pd

RAW_PATH = Path("data/raw/zomato.csv")

# Columns not needed to answer the restaurant owner's business questions
DROP_COLS = ["url", "phone", "menu_item", "reviews_list"]


def main() -> None:
    if not RAW_PATH.exists():
        raise FileNotFoundError(
            f"Could not find {RAW_PATH.resolve()}. Make sure zomato.csv is inside data/raw/."
        )

    df = pd.read_csv(RAW_PATH)

    print("=== 1. SHAPE (ROWS & COLUMNS) ===")
    print(f"Rows: {df.shape[0]:,} | Columns: {df.shape[1]}")

    print("\n=== 2. COLUMN NAMES ===")
    print(df.columns.tolist())

    print("\n=== 3. INFO (DATA TYPES & NON-NULL COUNTS) ===")
    df.info()

    print("\n=== 4. MISSING VALUES ===")
    nulls = df.isnull().sum()
    null_pct = (nulls / len(df) * 100).round(2)
    print(pd.DataFrame({"missing_count": nulls, "missing_pct": null_pct}))

    print("\n=== 5. DROP vs KEEP PLAN ===")
    drop_present = [c for c in DROP_COLS if c in df.columns]
    keep_cols = [c for c in df.columns if c not in DROP_COLS]
    print("Plan to DROP:", drop_present)
    print("Plan to KEEP:", keep_cols)

    print("\n=== 6. RAW 'rate' VALUES CHECK ===")
    if "rate" in df.columns:
        rate_str = df["rate"].astype("string").str.strip()
        print("Top 10 values:")
        print(rate_str.value_counts(dropna=False).head(10))

        special = rate_str[rate_str.isin(["NEW", "-", ""]).fillna(False)].value_counts()
        print("\nSpecial non-numeric counts ('NEW', '-', empty):")
        print(special)

        non_na = rate_str.dropna()
        weird = non_na[~non_na.str.match(r"^\d(\.\d+)?\s*/\s*5$", na=False)]
        print("\nAny other unexpected 'rate' values (up to 20):")
        print(weird.unique()[:20].tolist())

    print("\n=== 7. RAW COST COLUMN CHECK ===")
    cost_col = "approx_cost(for two people)"
    if cost_col in df.columns:
        cost_str = df[cost_col].astype("string").str.strip()
        print("Sample values:", cost_str.dropna().unique()[:15].tolist())
        print(
            "Rows containing commas:", int(cost_str.str.contains(",", na=False).sum())
        )

    print("\n=== 8. DUPLICATES CHECK ===")
    print("Exact duplicate rows:", int(df.duplicated().sum()))
    if {"name", "address"}.issubset(df.columns):
        pair_df = pd.DataFrame(
            {
                "name": df["name"].astype("string").str.strip(),
                "address": df["address"].astype("string").str.strip(),
            }
        )
        dup_venues = int(pair_df.duplicated().sum())
        print(f"Duplicate (name + address) rows: {dup_venues:,}")
        print(f"Unique restaurants (name + address): {len(df) - dup_venues:,}")

    print("\n=== 9. KEY CATEGORY COUNTS ===")
    for col in ["online_order", "book_table", "listed_in(type)"]:
        if col in df.columns:
            print(f"\n{col}:")
            print(df[col].value_counts(dropna=False))

    print("\n=== 10. LOCATION & CUISINES PREVIEW ===")
    if "location" in df.columns:
        print(f"Unique locations: {df['location'].nunique(dropna=True)}")
        print("Top 5 locations:")
        print(df["location"].value_counts(dropna=False).head(5))
    if "cuisines" in df.columns:
        print("Sample cuisines:", df["cuisines"].dropna().head(5).tolist())


if __name__ == "__main__":
    main()
