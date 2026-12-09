# Test results (Week 14, test.csv used once)

| Model | MAE (PKR) | RMSE (PKR) | R2 (PKR) | R2 (log) | Median % error |
|---|---|---|---|---|---|
| Linear baseline (with variant) | 576,107 | 1,804,856 | 0.8977 | 0.9395 | 6.94 |
| Linear baseline (no variant, official) | 734,157 | 2,466,747 | 0.8089 | 0.9307 | 8.86 |
| Final RF (no variant) | 488,901 | 1,582,856 | 0.9213 | 0.9502 | 6.39 |

- R2 (log) at least 0.90: 0.9502 -> met
- MAE reduction vs official baseline (no variant): 33.4% -> met
- MAE reduction vs baseline with variant: 15.1% -> NOT met
