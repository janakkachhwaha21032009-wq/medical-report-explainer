# Fixed, reviewed texts. No AI-generated medical claims.
# Every text must be checked against a trusted source (WHO, NHS, Mayo Clinic) before release.

EXPLANATIONS = {
    "hemoglobin": {
        "what": "Hemoglobin is the part of your red blood cells that carries oxygen around your body.",
        "LOW": "Your value is below the usual range. This can happen for several reasons, so please show this report to a doctor to understand what it means for you.",
        "HIGH": "Your value is above the usual range. This can happen for several reasons, so please show this report to a doctor.",
        "NORMAL": "Your value is within the usual range.",
    },
}

DISCLAIMER = "This is general information, not a medical diagnosis. Please talk to a doctor about your results."

def explain(test, status):
    info = EXPLANATIONS.get(test)
    if not info or status not in info:
        return "No explanation available for this result."
    return f"{info['what']} {info[status]}"
