# medical-report-explainer
Reads medical reports and explains them in simple language.

## Pattern model results (NHANES 2021-2023)
- Data: 6,276 people, 13 features (age, sex, blood counts, biochemistry)
- Target: HbA1c group (Normal / Prediabetes / Diabetes)
- Logistic Regression, 5-fold CV macro F1: 0.513 +/- 0.016
- Diabetes group: recall 0.68, precision 0.32 (single test split)
- This is a risk hint, not a diagnosis.

## Report reader accuracy (synthetic test)
- 30 generated report images (random values, rotation, blur), 150 values
- Version 1 parser: 97/150 correct (64.7%)
- After fixing unit-suffix and short-name bugs: 148/150 (98.7%)
- Limitation: synthetic images are cleaner than real photos, so real-world accuracy will be lower.
  The app therefore asks the user to confirm every extracted value.

## How to run
git clone https://github.com/janakkachhwaha21032009-wq/medical-report-explainer.git
cd medical-report-explainer
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
streamlit run app/app.py

## Screenshots
![Upload](docs/app-upload.png)
![Result](docs/app-result.png)

## Limitations and future work
- Reference ranges are for adults; children and pregnancy need different ranges.
- Tested on synthetic report images (98.7% value accuracy), not on real photos.
- Users confirm every value before any explanation is shown.
- Range sources: [write here the source you checked for each range].
- Future: "borderline" status, unit conversion (mmol/mol), more tests, imaging reports.
