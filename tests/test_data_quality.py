import unittest
from pathlib import Path
import pandas as pd

LISTINGS_PATH = Path("data/processed/zomato_listings_clean.csv")
UNIQUE_PATH = Path("data/processed/zomato_unique_restaurants.csv")


class TestZomatoDataQuality(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.listings = pd.read_csv(LISTINGS_PATH)
        cls.unique = pd.read_csv(UNIQUE_PATH)

    def test_files_exist_and_row_counts(self) -> None:
        self.assertTrue(LISTINGS_PATH.exists(), "Cleaned listings CSV is missing.")
        self.assertTrue(
            UNIQUE_PATH.exists(), "Cleaned unique restaurants CSV is missing."
        )
        self.assertEqual(len(self.listings), 51717)
        self.assertEqual(len(self.unique), 12499)
        self.assertLess(len(self.unique), len(self.listings))

    def test_dropped_columns_removed(self) -> None:
        dropped = {"url", "phone", "menu_item", "reviews_list"}
        self.assertTrue(dropped.isdisjoint(set(self.listings.columns)))
        self.assertTrue(dropped.isdisjoint(set(self.unique.columns)))

    def test_no_duplicate_restaurants_in_unique_table(self) -> None:
        dupes = int(self.unique.duplicated(subset=["name", "address"]).sum())
        self.assertEqual(dupes, 0, f"Found {dupes} duplicate (name, address) rows.")

    def test_ratings_within_valid_range(self) -> None:
        for label, df in [("listings", self.listings), ("unique", self.unique)]:
            valid = df["rate"].dropna()
            self.assertTrue(
                ((valid >= 1.0) & (valid <= 5.0)).all(),
                f"Out-of-range rating in {label}",
            )

    def test_new_rating_rows_are_null_not_zero(self) -> None:
        self.assertEqual(int(self.listings["is_new_rating"].sum()), 2208)
        new_rows = self.listings.loc[self.listings["is_new_rating"], "rate"]
        self.assertTrue(
            new_rows.isna().all(), "'NEW' ratings should be null, not numeric."
        )

    def test_weighted_rate_integrity(self) -> None:
        self.assertIn("weighted_rate", self.unique.columns)
        # Missing rate must stay missing in weighted_rate
        self.assertTrue(
            self.unique["rate"].isna().equals(self.unique["weighted_rate"].isna())
        )
        valid_w = self.unique["weighted_rate"].dropna()
        self.assertTrue(((valid_w >= 1.0) & (valid_w <= 5.0)).all())

    def test_costs_and_votes_valid(self) -> None:
        for label, df in [("listings", self.listings), ("unique", self.unique)]:
            valid_cost = df["cost_for_two"].dropna()
            self.assertTrue((valid_cost > 0).all(), f"Non-positive cost in {label}")
            self.assertFalse(df["votes"].isna().any(), f"Null votes found in {label}")
            self.assertTrue(
                (df["votes"] >= 0).all(), f"Negative votes found in {label}"
            )

    def test_expected_categories(self) -> None:
        allowed_yn = {"Yes", "No"}
        allowed_bands = {"Under 300", "300-600", "600-1000", "1000+"}
        self.assertTrue(set(self.unique["online_order"].dropna()).issubset(allowed_yn))
        self.assertTrue(set(self.unique["book_table"].dropna()).issubset(allowed_yn))
        self.assertTrue(set(self.unique["price_band"].dropna()).issubset(allowed_bands))


if __name__ == "__main__":
    unittest.main()
