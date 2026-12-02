"""Create the train / validation / test split (70 / 15 / 15)."""

import pandas as pd
from sklearn.model_selection import train_test_split

from src.preprocess import clean_data

SEED = 42
RAW_PATH = "data/pakwheels_used_cars_2026_clean.csv"


def make_splits(raw_path=RAW_PATH, seed=SEED):
    """Load, clean and split the data. Missing values are NOT filled here."""
    clean = clean_data(pd.read_csv(raw_path))
    train, temp = train_test_split(clean, test_size=0.30, random_state=seed)
    val, test = train_test_split(temp, test_size=0.50, random_state=seed)
    return train, val, test


if __name__ == "__main__":
    train, val, test = make_splits()
    train.to_csv("data/train.csv", index=False)
    val.to_csv("data/val.csv", index=False)
    test.to_csv("data/test.csv", index=False)
    print("Seed:", SEED)
    print("Train:", train.shape, "Validation:", val.shape, "Test:", test.shape)