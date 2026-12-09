# Week 14: K-Means segments and cluster-feature test (validation only)

test.csv was not used here. Price is NOT a clustering input; K-Means is fitted on train only.

## Setup
- Features: year, mileage_km, engine_cc. Median imputation and StandardScaler (train), then KMeans (n_init=10, random_state=42).
- k=3 chosen because silhouette is highest at k=3 (train 0.371, validation 0.369).

## Segments (price only describes them)
| Segment | Train cars | Median year | Median km | Median cc | Median price |
|---|---|---|---|---|---|
| High-Mileage Older Budget | 2,659 | 2008 | 150,000 | 1,300 | 2,150,000 |
| Large-Engine Premium | 579 | 2017 | 79,501 | 2,800 | 12,200,000 |
| Low-Mileage Newer Daily | 4,174 | 2021 | 60,000 | 1,300 | 4,300,000 |

The proposal names (Budget Economy, High-Mileage Daily, Low-Mileage Premium) did not match what K-Means found, so the segments are named from their profiles.

## Cluster as a feature (validation)
Random Forest, mean of 3 seeds (42, 1, 7): MAE without cluster 495,622, with cluster 492,811 (0.6% lower). Seed-to-seed spread alone is 490,481 to 501,023, so the gain is within noise. Linear regression: 769,617 to 758,925.

## Decision
The cluster label is not added to the final model. K-Means is kept to show the market segment in the app.
