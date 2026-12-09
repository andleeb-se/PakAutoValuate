"""Save the "likely range" factors from the validation errors.

Run from the project folder:  python -m src.make_range
For each validation car the ratio actual price / estimated price is computed.
The 10th and 90th percentiles of that ratio give an 80% range: about 80% of
validation cars sold-listed inside [estimate x low, estimate x high].
"""

import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
FEATURES = ["year", "mileage_km", "engine_cc", "brand", "model", "city",
            "fuel_type", "transmission"]


def build_range(model_path, val_path):
    """Return the low and high ratio from validation errors."""
    model = joblib.load(model_path)
    val = pd.read_csv(val_path)
    estimate = np.exp(model.predict(val[FEATURES]))
    ratio = val["price_pkr"].to_numpy() / estimate
    low, high = np.percentile(ratio, [10, 90])
    return {"low": round(float(low), 4), "high": round(float(high), 4),
            "coverage": "80%", "n_validation": int(len(val))}


if __name__ == "__main__":
    result = build_range(ROOT / "models" / "best_model_rf_no_variant.joblib",
                         ROOT / "data" / "val.csv")
    path = ROOT / "models" / "range.json"
    path.write_text(json.dumps(result, indent=1), encoding="utf-8")
    print("Saved", path, result)
