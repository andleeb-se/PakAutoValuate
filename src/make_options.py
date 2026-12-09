"""Build the dropdown options for the app from the training data.

Run from the project folder:  python -m src.make_options
Writes models/options.json (small file, committed to the repository).
"""

import json
from pathlib import Path

import pandas as pd

MIN_COUNT = 10  # same rare-category rule as the model
ROOT = Path(__file__).resolve().parents[1]


def build_options(train_path=ROOT / "data" / "train.csv"):
    """Return brands, models per brand, cities, fuel types and transmissions."""
    train = pd.read_csv(train_path)

    brand_counts = train["brand"].value_counts()
    model_counts = {}
    models = {}
    for brand, group in train.groupby("brand"):
        counts = group["model"].value_counts()
        model_counts[brand] = {m: int(n) for m, n in counts.items()}
        models[brand] = [m for m, n in counts.items() if n >= MIN_COUNT]

    city_counts = train["city"].value_counts()
    known_fuels = train.loc[train["fuel_type"] != "Unknown", "fuel_type"]
    return {
        "brands": [b for b, n in brand_counts.items() if n >= MIN_COUNT],
        "models": models,
        "model_counts": model_counts,
        "cities": [c for c, n in city_counts.items() if n >= MIN_COUNT],
        "fuels": list(known_fuels.value_counts().index),
        "transmissions": list(train["transmission"].value_counts().index),
    }


if __name__ == "__main__":
    options = build_options()
    path = ROOT / "models" / "options.json"
    path.write_text(json.dumps(options, indent=1), encoding="utf-8")
    print("Saved", path)
    print("Brands:", len(options["brands"]), "| Cities:", len(options["cities"]),
          "| Fuels:", options["fuels"])
