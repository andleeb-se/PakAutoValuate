# Linear Regression Baseline (validation, Week 12)

Setup: 70/15/15 split, seed 42. Trained on log(price). Median imputation
from train only. Rare categories (fewer than 10) grouped as Other.

| Set | MAE (PKR) | RMSE (PKR) | R2 (PKR) | R2 (log) | Median % error |
|---|---|---|---|---|---|
| Train | 1,073,556 | 3,713,218 | 0.6627 | 0.8993 | 12.61 |
| Validation | 1,058,117 | 3,261,771 | 0.7294 | 0.8993 | 12.43 |

Target for final model: MAE at least 20% below baseline (about 846,500 PKR).
