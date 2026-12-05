# Evaluation Checklist: PakAutoValuate

Author: Rafia Abrar (modelling and evaluation)

## 1. Data split
- [ ] Random 70/15/15 train/validation/test split, seed 42
- [ ] Split done before any fitting
- [ ] Models fitted on train only, tuned on validation only
- [ ] Test set opened once, at the end; each reported model is scored on it once

## 2. Target
- [ ] Models trained on log(price_pkr)
- [ ] Predictions converted back to PKR with exp()

## 3. Preprocessing (train data only)
- [ ] Missing numbers filled with train medians
- [ ] Categories encoded
- [ ] Categories seen fewer than 10 times grouped as "Other"

## 4. Metrics
- [ ] MAE (PKR)
- [ ] RMSE (PKR)
- [ ] R2 (on PKR and on log price)
- [ ] Median percentage error

## 5. Success targets
- [ ] R2 on log(price) at least 0.90 on the test set
- [ ] Tuning guide: validation MAE below 500,002 PKR
- [ ] Decision (made before opening test.csv): the final model uses the app's features (no variant, because the app form has no variant input), and the official baseline is Linear Regression on the same features (no variant)
- [ ] MAE at least 20% below the baseline MAE on the test set. Report both comparisons: baseline with variant (val 625,002, guide 500,002) and baseline without variant (val 769,617, guide 615,694)
- [ ] Week 14: score three models once each on test: baseline (with variant), baseline (no variant), final RF (no variant)
- [ ] Estimate, segment and verdict shown in under 5 seconds
- [ ] At least 80% of 20 test cars within 20% of a current listing
- [ ] At least 3 outside testers finish the task without help

## 6. Deal verdict rule
- [ ] Great Deal: asking price more than 10% below the estimate
- [ ] Fair Price: within 10% either way
- [ ] Overpriced: more than 10% above the estimate
- [ ] The 10% limit checked against validation error
- [ ] Likely price range taken from validation errors

## 7. Analysis to complete
- [ ] Overfitting check (train vs validation)
- [ ] Feature importance
- [ ] Results with and without the cluster feature
- [ ] Error analysis of at least 10 badly predicted cars
- [ ] Behaviour on invalid input and on rare cars (electric, luxury)
