# medical-report-explainer
Reads medical reports and explains them in simple language.

## Pattern model results (NHANES 2021-2023)
- Data: 6,276 people, 13 features (age, sex, blood counts, biochemistry)
- Target: HbA1c group (Normal / Prediabetes / Diabetes)
- Logistic Regression, 5-fold CV macro F1: 0.513 +/- 0.016
- Diabetes group: recall 0.68, precision 0.32 (single test split)
- This is a risk hint, not a diagnosis.
