# STARTER VALUES for adults. Verify every range against a trusted source
# (WHO, Mayo Clinic, or lab reference tables) and write the source in your README.
REFERENCE = {
    "hemoglobin": {"unit": "g/dL",     "Male": (13.0, 17.0),  "Female": (12.0, 15.5)},
    "wbc":        {"unit": "10^3/uL",  "Male": (4.0, 11.0),   "Female": (4.0, 11.0)},
    "platelets":  {"unit": "10^3/uL",  "Male": (150, 450),    "Female": (150, 450)},
    "creatinine": {"unit": "mg/dL",    "Male": (0.74, 1.35),  "Female": (0.59, 1.04)},
    "hba1c":      {"unit": "%",        "Male": (4.0, 5.6),    "Female": (4.0, 5.6)},
}

def check_value(test, value, sex):
    if test not in REFERENCE:
        return "unknown test"
    low, high = REFERENCE[test][sex]
    if value < low:
        return "LOW"
    if value > high:
        return "HIGH"
    return "NORMAL"

# Values outside these ranges are almost certainly reading errors (OCR), not real results.
PLAUSIBLE = {
    "hemoglobin": (3.0, 25.0),
    "wbc": (0.5, 100.0),
    "platelets": (5.0, 2000.0),
    "creatinine": (0.1, 20.0),
    "hba1c": (3.0, 20.0),
}

def is_plausible(test, value):
    if test not in PLAUSIBLE:
        return True
    low, high = PLAUSIBLE[test]
    return low <= value <= high
