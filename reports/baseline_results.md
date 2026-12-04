# Linear Regression Baseline (validation, Week 12, rerun with dense encoder)

Setup: 70/15/15 split, seed 42. Trained on log(price). Median imputation
from train only. Rare categories (fewer than 10) grouped as Other.
OneHotEncoder uses sparse_output=False so LinearRegression solves exactly.

| Set | MAE (PKR) | RMSE (PKR) | R2 (PKR) | R2 (log) | Median % error |
|---|---|---|---|---|---|
| Train | 613,781 | 2,540,746 | 0.8421 | 0.9463 | 6.99 |
| Validation | 625,002 | 2,064,001 | 0.8916 | 0.9419 | 7.48 |

Guide target while tuning: validation MAE at most 500,002 PKR
(20% below baseline validation MAE). The official comparison is on the
test set at the end, with the baseline also scored on test once.
