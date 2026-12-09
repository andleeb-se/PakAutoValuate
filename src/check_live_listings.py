"""Check the model on 20 current PakWheels listings (Week 14).

Reads the listings CSV, estimates each car with the saved model, and writes a
copy with model_estimate_pkr and pct_error filled in.
pct_error = (estimate - asking) / asking * 100.

Run from the project folder:
    python src/check_live_listings.py reports/pakwheels_live_20_FINAL_2026-12-09.csv
"""

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.predict import OTHER, estimate_price, likely_range, load_assets  # noqa: E402

WITHIN = 20          # success criterion: estimate within 20% of the listing
TARGET_SHARE = 0.80  # at least 80% of the cars


def match(value, choices):
    """Return the dropdown spelling of value, or Other if it is not listed."""
    lookup = {str(c).lower(): c for c in choices}
    return lookup.get(str(value).lower(), OTHER)


def to_car(row, options):
    """Turn one listing row into the same input the app sends to the model."""
    brand = match(row["brand"], options["brands"])
    return {"year": int(row["year"]), "mileage_km": row["mileage_km"],
            "engine_cc": row["engine_cc"], "brand": brand,
            "model": match(row["model"], options["models"].get(brand, [])),
            "city": match(row["city"], options["cities"]),
            "fuel_type": row["fuel_type"], "transmission": row["transmission"]}


def main(path):
    model, options, price_range = load_assets()
    listings = pd.read_csv(path)
    estimates = [estimate_price(model, to_car(row, options))
                 for _, row in listings.iterrows()]
    listings["model_estimate_pkr"] = estimates
    asking = listings["asking_price_pkr"]
    listings["pct_error"] = ((listings["model_estimate_pkr"] - asking) / asking * 100).round(1)
    ranges = [likely_range(e, price_range) for e in estimates]
    listings["inside_range"] = [lo <= a <= hi for (lo, hi), a in zip(ranges, asking)]

    out = Path(path).with_name(Path(path).stem + "_checked.csv")
    listings.to_csv(out, index=False)
    ok = (listings["pct_error"].abs() <= WITHIN).sum()
    print(listings[["id", "brand", "model", "year", "asking_price_pkr",
                    "model_estimate_pkr", "pct_error", "inside_range"]].to_string(index=False))
    print(f"\nWithin {WITHIN}%: {ok} of {len(listings)} ({ok / len(listings):.0%}); "
          f"goal is {TARGET_SHARE:.0%}")
    print(f"Asking price inside likely range: {listings['inside_range'].sum()} of {len(listings)}")
    print(f"Median absolute error: {listings['pct_error'].abs().median():.1f}%")
    print("Saved", out)


if __name__ == "__main__":
    main(sys.argv[1])
