# Dataset: Pakistan Used Car Prices 2026 (PakWheels)

## Source
- **Dataset:** Pakistan Used Cars Dataset: Prices & Specs 2026
- **Author (Kaggle):** danishjmeo
- **Link:** https://www.kaggle.com/datasets/danishjmeo/pakistan-used-cars-dataset-prices-and-specs-2026
- **Original source:** public listings on pakwheels.com, collected by the Kaggle author on 28 September 2026.
- **File used:** `pakwheels_used_cars_2026_clean.csv` (we did not scrape the data ourselves).

## Licence and permitted use
- Kaggle licence field: *Other (specified in description)*.
- Terms stated in the dataset description: collected from publicly visible PakWheels listings; the original content belongs to PakWheels and its users; shared for research and educational use only.
- Our use: non-commercial university coursework only (CS-451 Artificial Intelligence, IIUI). Credit is given to the Kaggle author and PakWheels in this file and in the report.
- If the rights holder asks for removal, the data will be removed.

## Size
10,589 rows, 17 columns, 60 brands, 193 cities, model years 1961 to 2026.

## Columns
| Column | Meaning |
|---|---|
| listing_id | Unique row ID |
| title | Original ad title |
| brand, model, variant | Taken from the title |
| year | Model year |
| price_pkr | Asking price in PKR (target) |
| price_outlier_flag | True if the price is a statistical outlier (rows kept) |
| mileage_km | Distance driven in km |
| mileage_flag | Marks mileage values that looked implausible (value left blank) |
| fuel_type | Petrol, Hybrid, Diesel, PHEV, Electric, CNG or LPG |
| transmission | Automatic or Manual |
| engine_cc | Engine size in cc (blank for most electric cars) |
| engine_cc_flag | Marks impossible engine sizes (value left blank) |
| city | City of the listing |
| link | URL of the original ad |
| scraped_at | Collection date |

## Privacy
The data has no seller names, phone numbers or photos. We do not store any user input in the app.

## Known limits
- Prices are asking prices, not final sale prices.
- The data is a single snapshot (28 September 2026).
- There is no information on car condition, colour or accident history.
- Missing values: variant (548), mileage_km (95), engine_cc (102), fuel_type (10).
- 92 of the 102 missing engine_cc values are electric cars, where engine size does not apply.
- Some model names are cut wrongly when taken from the title (for example Hyundai Santa Fe appears as model "Santa").
- Some very high mileage values are not flagged (50 rows above 500,000 km).
- 186 of 297 models and 147 of 193 cities appear fewer than 10 times.
- About 77% of listings come from the five biggest cities.

## How to get the data
The CSV is not committed to this repository (see `.gitignore`).
1. Open the Kaggle link above and download the dataset.
2. Put `pakwheels_used_cars_2026_clean.csv` inside the `data/` folder.

## Citation (IEEE)
danishjmeo, "Pakistan Used Cars Dataset: Prices & Specs 2026," Kaggle, 2026. [Online]. Available: https://www.kaggle.com/datasets/danishjmeo/pakistan-used-cars-dataset-prices-and-specs-2026. [Accessed: Nov. 24, 2026].