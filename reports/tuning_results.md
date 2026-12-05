# Tuning results: Random Forest and Gradient Boosting (validation, Week 13)

Setup: 70/15/15 split, seed 42, `random_state=42`. Trained on log(price) and converted back with exp(). Same preprocessing as the baseline (train only). Tuned on validation only; `test.csv` not used.

Library versions: sklearn 1.9.1, pandas 2.2.3, numpy 2.4.6, joblib 1.6.0.

Tuning guide: validation MAE below 500,002 PKR (20% below baseline validation MAE). The official comparison is on the test set in Week 14.

## Comparison (best models)

| Model | Set | MAE | RMSE | R2_log | Median_%_err |
|---|---|---|---|---|---|
| Linear baseline | train | 613,781 | 2,540,746 | 0.9463 | 6.99 |
| Linear baseline | val | 625,002 | 2,064,001 | 0.9419 | 7.48 |
| Best RF | train | 205,014 | 956,501 | 0.9933 | 2.36 |
| Best RF | val | 472,454 | 1,507,562 | 0.9634 | 6.28 |
| Best GB | train | 242,421 | 614,466 | 0.9904 | 3.92 |
| Best GB | val | 505,424 | 1,720,978 | 0.9624 | 6.54 |
| Best RF (no variant) | train | 213,344 | 973,386 | 0.9931 | 2.5 |
| Best RF (no variant) | val | 501,023 | 1,542,470 | 0.9608 | 6.75 |

## Random Forest grid (sorted by validation MAE)

| n_estimators | max_depth | min_samples_leaf | train_MAE | val_MAE | gap_MAE | train_R2_log | val_R2_log | val_RMSE | val_median_pct |
|---|---|---|---|---|---|---|---|---|---|
| 100.0 | nan | 1.0 | 205014.0 | 472454.0 | 267440.0 | 0.9933 | 0.9634 | 1507562.0 | 6.28 |
| 200.0 | nan | 1.0 | 204046.0 | 472901.0 | 268855.0 | 0.9933 | 0.9637 | 1501292.0 | 6.34 |
| 200.0 | 30.0 | 1.0 | 205029.0 | 473885.0 | 268856.0 | 0.9933 | 0.9635 | 1505433.0 | 6.39 |
| 100.0 | 30.0 | 1.0 | 206592.0 | 474463.0 | 267871.0 | 0.9933 | 0.9631 | 1525694.0 | 6.3 |
| 200.0 | 20.0 | 1.0 | 221296.0 | 474960.0 | 253664.0 | 0.9928 | 0.9637 | 1491904.0 | 6.26 |
| 100.0 | 20.0 | 1.0 | 223250.0 | 477302.0 | 254052.0 | 0.9928 | 0.9633 | 1510335.0 | 6.26 |
| 200.0 | 30.0 | 2.0 | 302529.0 | 485445.0 | 182916.0 | 0.9848 | 0.962 | 1520788.0 | 6.34 |
| 200.0 | nan | 2.0 | 302624.0 | 486184.0 | 183560.0 | 0.9848 | 0.962 | 1524490.0 | 6.35 |
| 200.0 | 20.0 | 2.0 | 309230.0 | 486215.0 | 176985.0 | 0.9846 | 0.962 | 1524853.0 | 6.28 |
| 100.0 | 30.0 | 2.0 | 304114.0 | 488264.0 | 184150.0 | 0.9849 | 0.962 | 1530488.0 | 6.31 |
| 100.0 | nan | 2.0 | 304160.0 | 489207.0 | 185047.0 | 0.9849 | 0.962 | 1537165.0 | 6.31 |
| 100.0 | 20.0 | 2.0 | 311437.0 | 489668.0 | 178231.0 | 0.9846 | 0.9621 | 1550049.0 | 6.24 |
| 200.0 | 15.0 | 1.0 | 283131.0 | 492866.0 | 209735.0 | 0.99 | 0.9629 | 1500706.0 | 6.64 |
| 100.0 | 15.0 | 1.0 | 284945.0 | 494688.0 | 209743.0 | 0.9899 | 0.9626 | 1514641.0 | 6.64 |
| 200.0 | 15.0 | 2.0 | 347283.0 | 500829.0 | 153546.0 | 0.9829 | 0.9614 | 1525279.0 | 6.67 |
| 100.0 | 15.0 | 2.0 | 349588.0 | 505494.0 | 155906.0 | 0.9828 | 0.9613 | 1552399.0 | 6.64 |
| 200.0 | nan | 5.0 | 476225.0 | 548096.0 | 71871.0 | 0.9679 | 0.9556 | 1625611.0 | 6.82 |
| 200.0 | 30.0 | 5.0 | 476225.0 | 548096.0 | 71871.0 | 0.9679 | 0.9556 | 1625611.0 | 6.82 |
| 200.0 | 20.0 | 5.0 | 477329.0 | 548889.0 | 71560.0 | 0.9679 | 0.9556 | 1629372.0 | 6.84 |
| 100.0 | 30.0 | 5.0 | 477875.0 | 552081.0 | 74206.0 | 0.9678 | 0.9548 | 1655580.0 | 7.02 |
| 100.0 | nan | 5.0 | 477875.0 | 552081.0 | 74206.0 | 0.9678 | 0.9548 | 1655580.0 | 7.02 |
| 100.0 | 20.0 | 5.0 | 479026.0 | 552998.0 | 73972.0 | 0.9677 | 0.9548 | 1657206.0 | 7.02 |
| 200.0 | 15.0 | 5.0 | 489304.0 | 555068.0 | 65764.0 | 0.9673 | 0.9553 | 1631577.0 | 6.94 |
| 100.0 | 15.0 | 5.0 | 491828.0 | 559465.0 | 67637.0 | 0.9671 | 0.9544 | 1661023.0 | 7.19 |

## Gradient Boosting grid (sorted by validation MAE)

| n_estimators | learning_rate | max_depth | train_MAE | val_MAE | gap_MAE | train_R2_log | val_R2_log | val_RMSE | val_median_pct |
|---|---|---|---|---|---|---|---|---|---|
| 400.0 | 0.1 | 7.0 | 242421.0 | 505424.0 | 263003.0 | 0.9904 | 0.9624 | 1720978.0 | 6.54 |
| 400.0 | 0.05 | 7.0 | 321925.0 | 512227.0 | 190302.0 | 0.9857 | 0.9628 | 1648549.0 | 6.45 |
| 400.0 | 0.1 | 5.0 | 370357.0 | 518009.0 | 147652.0 | 0.9789 | 0.9617 | 1667653.0 | 6.91 |
| 200.0 | 0.1 | 7.0 | 315983.0 | 521122.0 | 205139.0 | 0.9856 | 0.9615 | 1764199.0 | 6.53 |
| 200.0 | 0.05 | 7.0 | 374446.0 | 530412.0 | 155966.0 | 0.9829 | 0.9619 | 1667028.0 | 6.97 |
| 400.0 | 0.05 | 5.0 | 464809.0 | 569515.0 | 104706.0 | 0.9717 | 0.9571 | 1768123.0 | 7.59 |
| 200.0 | 0.1 | 5.0 | 466556.0 | 570227.0 | 103671.0 | 0.9714 | 0.9579 | 1816069.0 | 7.67 |
| 400.0 | 0.1 | 3.0 | 540826.0 | 580838.0 | 40012.0 | 0.9604 | 0.9547 | 1763572.0 | 8.2 |
| 200.0 | 0.05 | 5.0 | 554726.0 | 626169.0 | 71443.0 | 0.9651 | 0.9535 | 1866497.0 | 8.35 |
| 400.0 | 0.05 | 3.0 | 649660.0 | 662596.0 | 12936.0 | 0.95 | 0.9484 | 1883537.0 | 9.35 |
| 200.0 | 0.1 | 3.0 | 650801.0 | 663805.0 | 13004.0 | 0.9498 | 0.9482 | 1907226.0 | 9.41 |
| 200.0 | 0.05 | 3.0 | 774530.0 | 776905.0 | 2375.0 | 0.9399 | 0.9394 | 2146089.0 | 11.26 |

## Saved models

- `models/best_model_rf.joblib`: uses variant, reloaded val MAE 472,454
- `models/best_model_rf_no_variant.joblib`: no variant (matches the app form), reloaded val MAE 501,023
- Input columns (DataFrame): year, mileage_km, engine_cc, brand, model, variant, city, fuel_type, transmission (the no_variant model has no variant).
- The model predicts log(price): apply np.exp().

## Feature decision (made BEFORE opening test.csv)

The app form has no variant input. The final model is therefore the Random Forest without variant, and the official baseline is the Linear Regression on the same features (no variant). Both comparisons are reported.

## Variant check

| model | MAE_PKR | RMSE_PKR | R2_PKR | R2_log | median_pct_error |
|---|---|---|---|---|---|
| RF with variant, app sends Unknown | 551,074 | 1,608,482 | 0.9342 | 0.955 | 7.61 |
| Linear baseline (no variant) val | 769,617 | 2,469,566 | 0.8449 | 0.9341 | 9.44 |

## Comparison with both baselines (validation)

| Comparison | Baseline_val_MAE | RF_no_variant_val_MAE | Reduction_% | Guide_val_MAE |
|---|---|---|---|---|
| Baseline WITH variant | 625,002 | 501,023 | 19.8 | 500,002 |
| Baseline WITHOUT variant (official) | 769,617 | 501,023 | 34.9 | 615,694 |

## Overfitting check (RF without variant)

| max_depth | min_samples_leaf | train_MAE | val_MAE | gap_MAE | train_median_pct | val_median_pct |
|---|---|---|---|---|---|---|
| None | 1 | 213,344 | 501,023 | 287,679 | 2.5 | 6.75 |
| None | 2 | 318,834 | 505,972 | 187,138 | 3.74 | 6.64 |
| None | 5 | 494,067 | 569,317 | 75,250 | 5.57 | 7.09 |
| 20 | 2 | 325,243 | 506,506 | 181,263 | 3.89 | 6.57 |
## Conclusion (Rafia, own words)

The best Random Forest with the variant column reached a validation MAE of 472,454 PKR, which is 24.4% below the baseline (625,002), while the best Gradient Boosting (505,424) did not get below the 500,002 guide. Because the app form has no variant input, the final model is the Random Forest without variant (validation MAE 501,023, median error 6.75%). It is 34.9% below the no-variant baseline (769,617) but 1,021 PKR above the 500,002 guide, so I report both comparisons. The tree models overfit (train MAE 213,344 against validation MAE 501,023), and the official comparison will be made on the test set in Week 14.
