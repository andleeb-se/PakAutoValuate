"""Build small market statistics for the Market insights page.

Run from the project folder:  python -m src.make_market_stats
Writes models/market_stats.json (aggregates only, no single listings).
"""

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def build_stats(train_path=ROOT / "data" / "train.csv"):
    """Return counts and median prices (PKR million) from the training data."""
    train = pd.read_csv(train_path)
    recent = train[train["year"] >= 2000]
    by_year = recent.groupby("year")["price_pkr"].agg(["median", "size"])
    by_year = by_year[by_year["size"] >= 10]
    top_brands = train["brand"].value_counts().head(10)
    return {
        "n_listings": int(len(train)),
        "n_brands": int(train["brand"].nunique()),
        "n_cities": int(train["city"].nunique()),
        "median_price_million": round(float(train["price_pkr"].median()) / 1e6, 2),
        "median_by_year": {str(y): round(float(v) / 1e6, 2)
                           for y, v in by_year["median"].items()},
        "listings_by_fuel": {k: int(v) for k, v in
                             train.loc[train["fuel_type"] != "Unknown", "fuel_type"]
                             .value_counts().items()},
        "top_brands": {k: int(v) for k, v in top_brands.items()},
        "median_by_brand_million": {
            b: round(float(train.loc[train["brand"] == b, "price_pkr"].median()) / 1e6, 2)
            for b in top_brands.index},
        "top_cities": {k: int(v) for k, v in
                       train["city"].value_counts().head(10).items()},
    }


if __name__ == "__main__":
    path = ROOT / "models" / "market_stats.json"
    path.write_text(json.dumps(build_stats(), indent=1), encoding="utf-8")
    print("Saved", path)
