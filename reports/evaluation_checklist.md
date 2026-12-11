# Evaluation Checklist: PakAutoValuate

Author: Rafia Abrar (modelling and evaluation)

## 1. Data split
- [x] Random 70/15/15 train/validation/test split, seed 42
- [x] Split done before any fitting
- [x] Models fitted on train only, tuned on validation only
- [x] Test set opened once, at the end; each reported model is scored on it once

## 2. Target
- [x] Models trained on log(price_pkr)
- [x] Predictions converted back to PKR with exp()

## 3. Preprocessing (train data only)
- [x] Missing numbers filled with train medians
- [x] Categories encoded
- [x] Categories seen fewer than 10 times grouped as "Other"

## 4. Metrics
- [x] MAE (PKR)
- [x] RMSE (PKR)
- [x] R2 (on PKR and on log price)
- [x] Median percentage error

## 5. Success targets
- [x] R2 on log(price) at least 0.90 on the test set (test: 0.9502, met)
- [x] Tuning guide: validation MAE below 500,002 PKR (best RF with variant: 472,454; final RF without variant: 501,023, which is below its own guide of 615,694)
- [x] Decision (made before opening test.csv): the final model uses the app's features (no variant, because the app form has no variant input), and the official baseline is Linear Regression on the same features (no variant)
- [x] MAE at least 20% below the baseline MAE on the test set. Report both comparisons: baseline with variant (val 625,002, guide 500,002) and baseline without variant (val 769,617, guide 615,694)
  - Test: final RF 488,901 vs baseline without variant 734,157 = 33.4% lower (met)
  - Test: final RF 488,901 vs baseline with variant 576,107 = 15.1% lower (not met)
- [x] Week 14: score three models once each on test: baseline (with variant), baseline (no variant), final RF (no variant)
- [x] Estimate, segment and verdict shown in under 5 seconds (deployed app: under 3 seconds in the team's 5 stopwatch tries, and about 2 seconds for all three testers on laptop and mobile, met; the first load after the app has been idle is slower because Streamlit Cloud puts the app to sleep)
- [x] At least 80% of 20 test cars within 20% of a current listing (9 December 2026: 17 of 20 = 85%, met; median difference 3.1%; asking price inside the likely range for 16 of 20; see `reports/pakwheels_live_20_FINAL_2026-12-09_checked.csv`)
- [x] At least 3 outside testers finish the task without help (3 of 3 finished all tasks without help on 11 December 2026, met; two university students and one non-technical user; tested on laptop and mobile; details in `reports/user_testing.md`)

## 6. Deal verdict rule
- [x] Great Deal: asking price more than 10% below the estimate
- [x] Fair Price: within 10% either way
- [x] Overpriced: more than 10% above the estimate
- [x] The 10% limit checked against validation error (median validation error 6.75%; 65.5% of validation cars within 10%, 87.0% within 20%; the limit is wider than the typical error, but verdicts close to the 10% edge are uncertain, so the likely range is also shown)
- [x] Likely price range taken from validation errors

## 7. Analysis to complete
- [x] Overfitting check (train vs validation): train MAE 213,344 vs validation MAE 501,023 (2.3x); test MAE 488,901 is close to validation, so the model still generalises (`notebooks/05_analysis.ipynb`)
- [x] Feature importance (permutation importance on validation): year 0.620 and engine_cc 0.517 matter most, then transmission 0.186; mileage 0.008 and city 0.003 matter least (`reports/figures/fig6_feature_importance.png`)
- [x] Results with and without the cluster feature (not added to the final model, gain within seed noise)
- [x] Error analysis of at least 10 badly predicted cars (15 worst validation cars in `reports/error_analysis_worst15_val.csv`): 9 of 15 are rare models (fewer than 10 training listings), 14 of 15 are over-estimated; median error is 14.0% for rare models vs 6.4% for common models, 26.5% for electric cars and 12.7% for cars under PKR 2 million; one likely data error found (Toyota Hilux 2026 listed as Electric, 0 cc)
- [x] Behaviour on invalid input and on rare cars (electric, luxury): every invalid input shows a clear message, no crash; unseen model and city names do not crash the model; warnings appear for electric and rare models, but not for an old luxury car (Mercedes Benz E Class 2008), which was off by +29.5% in the 20-listing check
