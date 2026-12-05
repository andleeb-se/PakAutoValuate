# Validation relative error quantiles (final model: RF without variant)

Relative error = |predicted - actual| / actual, on validation data only (test.csv not used).

| Percentile | Relative error |
|---|---|
| 10th | 1.07% |
| 50th (median) | 6.75% |
| 90th | 23.57% |

Note: the model was tuned on this validation set, so these errors may be slightly optimistic on new cars.
