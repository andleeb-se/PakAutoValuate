# Linear Regression Baseline (validation, Week 12)

Setup: 70/15/15 split, seed 42. Trained on log(price). Median imputation and
StandardScaler on numeric columns (fit on train only). Rare categories
(fewer than 10) grouped as Other. OneHotEncoder uses sparse_output=False.

| Set | MAE (PKR) | RMSE (PKR) | R2 (PKR) | R2 (log) | Median % error |
|---|---|---|---|---|---|
| Train | 613,781 | 2,540,746 | 0.8421 | 0.9463 | 6.99 |
| Validation | 625,002 | 2,064,001 | 0.8916 | 0.9419 | 7.48 |

Guide target while tuning: validation MAE below 500,002 PKR.
The final comparison is on the test set (baseline and final model both scored once).

## Baseline without variant (same features as the app and the final model)

| Set | MAE (PKR) | RMSE (PKR) | R2 (PKR) | R2 (log) | Median % error |
|---|---|---|---|---|---|
| Train | 748,061 | 2,831,750 | 0.8038 | 0.9372 | 8.51 |
| Validation | 769,617 | 2,469,566 | 0.8449 | 0.9341 | 9.44 |
