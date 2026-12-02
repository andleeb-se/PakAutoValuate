"""Data cleaning rules for the PakWheels used cars dataset."""

import numpy as np
import pandas as pd

MAX_PLAUSIBLE_MILEAGE_KM = 500_000
DROP_COLUMNS = [
    "listing_id", "title", "link", "scraped_at",
    "mileage_flag", "engine_cc_flag",
]


def fix_model_names(df):
    """Repair model names that were cut wrongly from the ad title."""
    df = df.copy()

    # Hyundai Santa Fe: model "Santa", variant "Fe Signature"
    is_santa = df["model"] == "Santa"
    df.loc[is_santa, "model"] = "Santa Fe"
    variant = df.loc[is_santa, "variant"].str.replace(r"^Fe\s*", "", regex=True)
    df.loc[is_santa, "variant"] = variant.replace("", np.nan)

    # Honda N Box / N Wgn: model "N", variant "Box Custom GL"
    is_n = df["model"] == "N"
    first_word = df.loc[is_n, "variant"].str.split().str[0]
    rest = df.loc[is_n, "variant"].str.split(n=1).str[1]
    df.loc[is_n, "model"] = ("N " + first_word).where(first_word.notna(), "N")
    df.loc[is_n, "variant"] = rest
    return df


def clean_data(df):
    """Apply all cleaning rules. No rows are removed; bad values become NaN."""
    df = fix_model_names(df)

    # Electric cars have no engine size
    df.loc[df["fuel_type"] == "Electric", "engine_cc"] = 0

    # Implausibly high mileage is treated as missing
    too_high = df["mileage_km"] > MAX_PLAUSIBLE_MILEAGE_KM
    df.loc[too_high, "mileage_km"] = np.nan

    # Missing categories get their own label
    df["variant"] = df["variant"].fillna("Unknown")
    df["fuel_type"] = df["fuel_type"].fillna("Unknown")

    return df.drop(columns=DROP_COLUMNS)