"""K-Means market segments (Week 14). Price is NOT used; fitted on train only."""

import json
from pathlib import Path

import joblib
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
SEED = 42
SEG_FEATURES = ["year", "mileage_km", "engine_cc"]   # price jaan kar shamil nahi
SEGMENT_PATH = ROOT / "models" / "kmeans_segments.joblib"
NAMES_PATH = ROOT / "models" / "segment_names.json"


def make_segmenter(k=3, seed=SEED):
    return Pipeline([
        ("impute", SimpleImputer(strategy="median")),
        ("scale", StandardScaler()),
        ("kmeans", KMeans(n_clusters=k, n_init=10, random_state=seed)),
    ])


def name_segments(train_df, labels):
    prof = train_df.assign(c=labels).groupby("c")[SEG_FEATURES].median()
    big = prof["engine_cc"].idxmax()
    rest = prof.drop(index=big)
    return {int(big): "Large-Engine Premium",
            int(rest["mileage_km"].idxmax()): "High-Mileage Older Budget",
            int(rest["mileage_km"].idxmin()): "Low-Mileage Newer Daily"}


def segment_of(segmenter, names, car):
    """Segment name for one car (used by the app)."""
    row = pd.DataFrame([car])[SEG_FEATURES]
    return names[int(segmenter.predict(row)[0])]


if __name__ == "__main__":
    train = pd.read_csv(ROOT / "data" / "train.csv")
    seg = make_segmenter().fit(train[SEG_FEATURES])          # sirf train
    names = name_segments(train, seg.predict(train[SEG_FEATURES]))
    joblib.dump(seg, SEGMENT_PATH, compress=3)
    NAMES_PATH.write_text(json.dumps({str(k): v for k, v in names.items()}, indent=1))
    print("Saved", SEGMENT_PATH, names)
