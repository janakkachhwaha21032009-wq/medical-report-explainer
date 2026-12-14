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
