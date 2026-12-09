"""Week 14: score three models ONCE on test.csv. Refuses to run twice."""

import sys
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression
from sklearn.pipeline import Pipeline, make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.evaluate import evaluate

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "reports" / "test_results.md"
NUM = ["year", "mileage_km", "engine_cc"]
CAT_NOVAR = ["brand", "model", "city", "fuel_type", "transmission"]
CAT_FULL = ["brand", "model", "variant", "city", "fuel_type", "transmission"]
TARGET = "price_pkr"


def linear(cats):
    pre = ColumnTransformer([
        ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), NUM),
        ("cat", OneHotEncoder(min_frequency=10, handle_unknown="infrequent_if_exist",
                              sparse_output=False), cats)])
    return Pipeline([("pre", pre), ("lr", LinearRegression())])


def main():
    if OUT.exists():
        sys.exit("test_results.md already exists: test set is used only once.")
    train = pd.read_csv(ROOT / "data" / "train.csv")
    y = np.log(train[TARGET])
    base_var = linear(CAT_FULL).fit(train[NUM + CAT_FULL], y)
    base_nov = linear(CAT_NOVAR).fit(train[NUM + CAT_NOVAR], y)
    final = joblib.load(ROOT / "models" / "best_model_rf_no_variant.joblib")

    test = pd.read_csv(ROOT / "data" / "test.csv")        # opened here, once
    res = [
        evaluate(test[TARGET], np.exp(base_var.predict(test[NUM + CAT_FULL])), "Linear baseline (with variant)"),
        evaluate(test[TARGET], np.exp(base_nov.predict(test[NUM + CAT_NOVAR])), "Linear baseline (no variant, official)"),
        evaluate(test[TARGET], np.exp(final.predict(test[NUM + CAT_NOVAR])), "Final RF (no variant)"),
    ]
    f, nov, var = res[2], res[1], res[0]
    red_nov = (1 - f["MAE_PKR"] / nov["MAE_PKR"]) * 100
    red_var = (1 - f["MAE_PKR"] / var["MAE_PKR"]) * 100

    lines = ["# Test results (Week 14, test.csv used once)", "",
             "| Model | MAE (PKR) | RMSE (PKR) | R2 (PKR) | R2 (log) | Median % error |",
             "|---|---|---|---|---|---|"]
    for r in res:
        lines.append(f"| {r['model']} | {r['MAE_PKR']:,} | {r['RMSE_PKR']:,} | "
                     f"{r['R2_PKR']} | {r['R2_log']} | {r['median_pct_error']} |")
    lines += ["", f"- R2 (log) at least 0.90: {f['R2_log']} -> {'met' if f['R2_log'] >= 0.90 else 'NOT met'}",
              f"- MAE reduction vs official baseline (no variant): {red_nov:.1f}% -> {'met' if red_nov >= 20 else 'NOT met'}",
              f"- MAE reduction vs baseline with variant: {red_var:.1f}% -> {'met' if red_var >= 20 else 'NOT met'}", ""]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
