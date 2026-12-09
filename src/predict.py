"""Helpers for the app: loading, input checks, estimate, range and notes."""

import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "models" / "best_model_rf_no_variant.joblib"
OPTIONS_PATH = ROOT / "models" / "options.json"
RANGE_PATH = ROOT / "models" / "range.json"
SEGMENT_PATH = ROOT / "models" / "kmeans_segments.joblib"
SEGMENT_NAMES_PATH = ROOT / "models" / "segment_names.json"
SEGMENT_FEATURES = ["year", "mileage_km", "engine_cc"]   # price is not used
FEATURES = ["year", "mileage_km", "engine_cc", "brand", "model", "city",
            "fuel_type", "transmission"]
OTHER = "Other"
HIGH_PRICE_PKR = 10_500_000   # start of the price-outlier range in the data
MIN_MODEL_LISTINGS = 10


def load_assets():
    """Load the saved model, dropdown options and range factors."""
    model = joblib.load(MODEL_PATH)
    options = json.loads(OPTIONS_PATH.read_text(encoding="utf-8"))
    price_range = json.loads(RANGE_PATH.read_text(encoding="utf-8"))
    return model, options, price_range


def validate_inputs(model_name, year, mileage, engine, fuel, asking_text):
    """Return (list of (title, message) errors, asking price or None)."""
    errors = []
    if not model_name:
        errors.append(("Invalid input", "Please choose the car model."))

    problems = []
    if not 1980 <= year <= 2026:
        problems.append("Year must be between 1980 and 2026.")
    if not 0 <= mileage <= 500_000:
        problems.append("Mileage must be between 0 and 500,000 km.")
    if fuel != "Electric" and not 600 <= engine <= 6000:
        problems.append("Engine size must be between 600 and 6,000 cc.")
    if problems:
        errors.append(("Value out of range", " ".join(problems)))

    asking = None
    text = asking_text.strip().replace(",", "")
    if text:
        if text.isdigit() and int(text) >= 100_000:
            asking = int(text)
        else:
            errors.append(("Invalid asking price",
                           "Enter a valid price in PKR, from 100,000 up."))
    return errors, asking


def estimate_price(model, car):
    """Estimated price in PKR, rounded to the nearest 10,000."""
    row = pd.DataFrame([car])[FEATURES]
    return round(float(np.exp(model.predict(row))[0]), -4)


def likely_range(estimate, price_range):
    """Low and high price from the validation-error factors."""
    return (round(estimate * price_range["low"], -4),
            round(estimate * price_range["high"], -4))


def reliability_notes(options, brand, model_name, fuel, estimate):
    """Warnings for electric, expensive and rare cars."""
    notes = []
    if fuel == "Electric" or estimate >= HIGH_PRICE_PKR:
        notes.append("Estimate may be less reliable for electric and rare luxury cars.")
    count = options["model_counts"].get(brand, {}).get(model_name, 0)
    if count < MIN_MODEL_LISTINGS:
        notes.append("We have very few listings for this model, so the estimate is less reliable.")
    return notes


def load_segmenter():
    """Load the saved K-Means pipeline and the segment names."""
    segmenter = joblib.load(SEGMENT_PATH)
    raw = json.loads(SEGMENT_NAMES_PATH.read_text(encoding="utf-8"))
    return segmenter, {int(k): v for k, v in raw.items()}


def car_segment(segmenter, names, car):
    """Market segment name for one car (year, mileage and engine only)."""
    row = pd.DataFrame([car])[SEGMENT_FEATURES]
    return names[int(segmenter.predict(row)[0])]
