# Fixed, reviewed texts. No AI-generated medical claims, no disease names, no medicine names.
# Every abnormal result ends with "show this report to a doctor".

EXPLANATIONS = {
    "en": {
        "hemoglobin": {
            "what": "Hemoglobin is the part of your red blood cells that carries oxygen around your body.",
            "LOW": "Your value is below the usual range. This can happen for several reasons, so please show this report to a doctor.",
            "HIGH": "Your value is above the usual range. This can happen for several reasons, so please show this report to a doctor.",
            "NORMAL": "Your value is within the usual range.",
        },
        "wbc": {
            "what": "White blood cells (WBC) help your body fight infections.",
            "LOW": "Your value is below the usual range. This can happen for several reasons, so please show this report to a doctor.",
            "HIGH": "Your value is above the usual range. This can happen for several reasons, so please show this report to a doctor.",
            "NORMAL": "Your value is within the usual range.",
        },
        "platelets": {
            "what": "Platelets are tiny blood cells that help your blood clot when you get a cut.",
            "LOW": "Your value is below the usual range. This can happen for several reasons, so please show this report to a doctor.",
            "HIGH": "Your value is above the usual range. This can happen for several reasons, so please show this report to a doctor.",
            "NORMAL": "Your value is within the usual range.",
        },
        "creatinine": {
            "what": "Creatinine is a waste product that your kidneys filter out of your blood. This test helps show how your kidneys are working.",
            "LOW": "Your value is below the usual range. This is uncommon and can have several reasons, so please show this report to a doctor.",
            "HIGH": "Your value is above the usual range. This can happen for several reasons, so please show this report to a doctor soon.",
            "NORMAL": "Your value is within the usual range.",
        },
        "hba1c": {
            "what": "HbA1c shows your average blood sugar level over the last 2 to 3 months.",
            "LOW": "Your value is below the usual range. This is uncommon and can have several reasons, so please show this report to a doctor.",
            "HIGH": "Your value is above the usual range, which means your average blood sugar over the last few months may have been higher than usual. Please show this report to a doctor.",
            "NORMAL": "Your value is within the usual range.",
        },
    },
    "hi": {
        "hemoglobin": {
            "what": "Hemoglobin aapke red blood cells ka woh hissa hai jo poore sharir mein oxygen pahunchata hai.",
            "LOW": "Aapki value normal range se kam hai. Iske kai karan ho sakte hain, isliye please yeh report doctor ko dikhayein.",
            "HIGH": "Aapki value normal range se zyada hai. Iske kai karan ho sakte hain, isliye please yeh report doctor ko dikhayein.",
            "NORMAL": "Aapki value normal range ke andar hai.",
        },
        "wbc": {
            "what": "White blood cells (WBC) sharir ko infection se ladne mein madad karte hain.",
            "LOW": "Aapki value normal range se kam hai. Iske kai karan ho sakte hain, isliye please yeh report doctor ko dikhayein.",
            "HIGH": "Aapki value normal range se zyada hai. Iske kai karan ho sakte hain, isliye please yeh report doctor ko dikhayein.",
            "NORMAL": "Aapki value normal range ke andar hai.",
        },
        "platelets": {
            "what": "Platelets chhote blood cells hain jo chot lagne par khoon ko jamane (clot hone) mein madad karte hain.",
            "LOW": "Aapki value normal range se kam hai. Iske kai karan ho sakte hain, isliye please yeh report doctor ko dikhayein.",
            "HIGH": "Aapki value normal range se zyada hai. Iske kai karan ho sakte hain, isliye please yeh report doctor ko dikhayein.",
            "NORMAL": "Aapki value normal range ke andar hai.",
        },
        "creatinine": {
            "what": "Creatinine ek waste product hai jise kidneys khoon se filter karke bahar nikalti hain. Is test se pata chalta hai ki kidneys kaisa kaam kar rahi hain.",
            "LOW": "Aapki value normal range se kam hai. Yeh kam dekha jaata hai aur iske kai karan ho sakte hain, isliye please yeh report doctor ko dikhayein.",
            "HIGH": "Aapki value normal range se zyada hai. Iske kai karan ho sakte hain, isliye please yeh report jaldi doctor ko dikhayein.",
            "NORMAL": "Aapki value normal range ke andar hai.",
        },
        "hba1c": {
            "what": "HbA1c pichhle 2 se 3 mahine ka aapka average blood sugar level dikhata hai.",
            "LOW": "Aapki value normal range se kam hai. Yeh kam dekha jaata hai aur iske kai karan ho sakte hain, isliye please yeh report doctor ko dikhayein.",
            "HIGH": "Aapki value normal range se zyada hai, yaani pichhle kuch mahino mein aapka average blood sugar zyada raha ho sakta hai. Please yeh report doctor ko dikhayein.",
            "NORMAL": "Aapki value normal range ke andar hai.",
        },
    },
}

DISCLAIMER = {
    "en": "This is general information, not a medical diagnosis. Please talk to a doctor about your results.",
    "hi": "Yeh sirf general jaankari hai, medical diagnosis nahi. Apne results ke baare mein doctor se zaroor baat karein.",
}

def explain(test, status, lang="en"):
    info = EXPLANATIONS.get(lang, {}).get(test)
    if not info or status not in info:
        return "No explanation available for this result."
    return f"{info['what']} {info[status]}"
