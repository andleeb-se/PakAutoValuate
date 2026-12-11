# PakAutoValuate

**Used Car Price Estimator and Market Deal Analyzer for Pakistan**

CS-451 Artificial Intelligence, Final Semester Project (Fall 2026)
Department of Software Engineering, International Islamic University Islamabad (IIUI)
Instructor: Dr. Ahmad Mustafa

- **Track:** B (Product Development)
- **Team:** Andleeb (4694-FOC/BSSE/F 23, team lead), Rafia Abrar (4703-FOC/BSSE/F 23)
- **Live demo:** https://pakautovaluate-xialworcios7d5brzm3grq.streamlit.app
- **Demo video:** [add link here in Week 16]

## 1. Problem

Ordinary people in Pakistan who want to buy or sell a used car often cannot tell what it should cost. Sellers may overprice and buyers cannot judge whether a deal is fair.

PakAutoValuate lets a user enter a car's details (brand, model, city, year, mileage, engine size, fuel type, transmission) and an optional asking price. The app then shows:

1. an **estimated fair price in PKR**,
2. a **likely price range**,
3. a **deal verdict**: Great Deal, Fair Price or Overpriced,
4. a **market segment** (K-Means clustering on year, mileage and engine size; price is not used).

## 2. Techniques used

| Technique | Where |
| --- | --- |
| Data preprocessing and EDA | `notebooks/01_eda_cleaning.ipynb`, `src/preprocess.py` |
| Supervised regression with tuning (Linear Regression baseline, Random Forest, Gradient Boosting) | `notebooks/02_baseline.ipynb`, `notebooks/03_tuning.ipynb` |
| Unsupervised clustering (K-Means market segments) | `notebooks/04_segments_final_test.ipynb`, `src/segment.py` |

Models are trained on `log(price_pkr)` and converted back to PKR with `exp()`.

## 3. Project structure

```
PakAutoValuate/
├── app/                  Streamlit app (app.py, common.py, views/, assets/)
├── data/                 README only (the CSV is not committed, see data/README.md)
├── models/               Saved model and small JSON files used by the app
├── notebooks/            01 EDA and cleaning, 02 baseline, 03 tuning, 04 segments and final test
├── reports/              Result tables, figures and the 20-listing check
├── src/                  Reusable code (preprocess, split, evaluate, predict, ...)
├── .streamlit/           App theme settings
├── requirements.txt      Libraries needed to run the app
└── requirements-dev.txt  Extra libraries for the notebooks
```

## 4. How to run the app

Python 3.11 or newer is recommended.

```bash
git clone https://github.com/andleeb-se/PakAutoValuate.git
cd PakAutoValuate
python -m venv .venv

# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Mac/Linux:
source .venv/bin/activate

python -m pip install -r requirements.txt
python -m streamlit run app/app.py
```

The app opens at <http://localhost:8501>. The saved model in `models/` is loaded at start-up; nothing is retrained.

## 5. How to re-run the notebooks

1. Download the dataset (steps in [data/README.md](data/README.md)) and place `pakwheels_used_cars_2026_clean.csv` in `data/`.
2. Install the extra libraries: `python -m pip install -r requirements-dev.txt`
3. Run `notebooks/01_eda_cleaning.ipynb`, then `02_baseline.ipynb`, `03_tuning.ipynb` and `04_segments_final_test.ipynb` from top to bottom.

The data split is 70/15/15 (train/validation/test) with `random_state=42`. The tuning notebook was run on Google Colab.

To re-check the model on the 20 current PakWheels listings:

```bash
python src/check_live_listings.py reports/pakwheels_live_20_FINAL_2026-12-09.csv
```

## 6. Data

- **Source:** "Pakistan Used Cars Dataset: Prices & Specs 2026" by danishjmeo on Kaggle, built from public PakWheels listings collected on 28 September 2026.
- **Size:** 10,589 rows, 17 columns.
- **Licence:** "Other (specified in description)": research and educational use only. We use it for non-commercial coursework only.
- **Privacy:** no seller names, phone numbers or photos. The app does not store user input.

Full details and the citation are in [data/README.md](data/README.md).

## 7. Results (validation set)

| Model | Val MAE (PKR) | Val R² (log price) | Val median % error |
| --- | --- | --- | --- |
| Linear Regression baseline (with variant) | 625,002 | 0.9419 | 7.48 |
| Linear Regression baseline (no variant, same features as the app) | 769,617 | 0.9341 | 9.44 |
| **Random Forest (no variant), final model** | **501,023** | **0.9608** | **6.75** |
| Gradient Boosting (best) | 505,424 | 0.9624 | 6.54 |

The app form has no variant input, so the final model is the Random Forest without variant. The tree models overfit (train MAE 213,344 vs validation MAE 501,023). Full tables are in `reports/tuning_results.md`.

### Test set (used once, Week 14)

| Model | MAE (PKR) | RMSE (PKR) | R² (PKR) | R² (log) | Median % error |
| --- | --- | --- | --- | --- | --- |
| Linear Regression baseline (with variant) | 576,107 | 1,804,856 | 0.8977 | 0.9395 | 6.94 |
| Linear Regression baseline (no variant, official) | 734,157 | 2,466,747 | 0.8089 | 0.9307 | 8.86 |
| **Final Random Forest (no variant)** | **488,901** | **1,582,856** | **0.9213** | **0.9502** | **6.39** |

- R² on log price is at least 0.90: **met** (0.9502).
- MAE is 33.4% lower than the official baseline (no variant): **met**.
- MAE is only 15.1% lower than the baseline with variant, so the 20% goal is **not met** against that stronger baseline. The app has no variant input, so the no-variant baseline uses the same features as the final model.

### Market segments (K-Means, k = 3)

K-Means uses year, mileage and engine size only (price is not used) and is fitted on the training set. Price only describes the segments afterwards.

| Segment | Train cars | Median year | Median km | Median cc | Median price (PKR) |
| --- | --- | --- | --- | --- | --- |
| High-Mileage Older Budget | 2,659 | 2008 | 150,000 | 1,300 | 2,150,000 |
| Large-Engine Premium | 579 | 2017 | 79,501 | 2,800 | 12,200,000 |
| Low-Mileage Newer Daily | 4,174 | 2021 | 60,000 | 1,300 | 4,300,000 |

The cluster label was also tested as a model feature. It lowered validation MAE by only 0.6%, which is within the seed-to-seed noise, so it is not part of the final model. K-Means is used to show the market segment in the app. The segment names differ from the proposal because they were named from what K-Means found.

### Check on 20 current listings (9 December 2026)

We collected 20 current PakWheels listings (separate from the training data) and compared the model estimate with each asking price. Data: `reports/pakwheels_live_20_FINAL_2026-12-09_checked.csv`.

- **17 of 20 (85%)** estimates are within 20% of the listing price (goal: at least 80%).
- Median absolute difference: 3.1%. The asking price was inside the likely range for 16 of 20 cars.
- Three cars were more than 20% off: Daihatsu Hijet 2021 (+46.9%), Toyota Mark X 2008 (+30.5%) and Mercedes Benz E Class 2008 (+29.5%). These are import or luxury cars with little training data.
- Listing prices are asking prices, not sale prices.

## 8. Deal verdict rule

- **Great Deal:** asking price is more than 10% below the estimate.
- **Fair Price:** asking price is within 10% of the estimate.
- **Overpriced:** asking price is more than 10% above the estimate.

The "likely range" comes from the validation errors of the final model (about 80% of validation cars fell inside it).

## 9. Model summary

- **Intended use:** give an ordinary buyer or seller a rough fair price before negotiating.
- **Training data:** PakWheels asking prices from one snapshot (28 September 2026).
- **Known limits:**
  - Asking prices are not final sale prices.
  - The data has no information about condition, colour or accident history.
  - Estimates for electric cars, rare luxury cars and models with few listings are less reliable (the app shows a warning).
  - About 77% of listings come from the five biggest cities, so small cities have less data.
  - Imported and old luxury cars (for example Daihatsu Hijet, Toyota Mark X, old Mercedes) were the largest errors in the 20-listing check.
- **Not for:** the only basis of a financial decision. The app shows this notice on every result.

## 10. AI-use statement

**Tool:** Claude (Anthropic).

**Used for:** understanding errors, code suggestions, Python guidance, and improving documentation.

**What we did with the output:** reviewed, modified, and tested the suggestions according to our project requirements.
