import re

ALIASES = {
    "hemoglobin": ["hemoglobin", "haemoglobin", "hb", "hgb"],
    "wbc": ["wbc", "white blood cell", "total leucocyte count", "tlc"],
    "platelets": ["platelet count", "platelets", "plt"],
    "creatinine": ["creatinine", "serum creatinine"],
    "hba1c": ["hba1c", "glycated hemoglobin", "glycosylated hemoglobin"],
}

PAIRS = sorted([(a, t) for t, names in ALIASES.items() for a in names],
               key=lambda p: -len(p[0]))

def parse_report(text):
    results = {}
    for line in text.lower().splitlines():
        for alias, test in PAIRS:
            m = re.search(rf"\b{re.escape(alias)}\b", line)
            if m:
                rest = re.sub(r"\(.*?\)", " ", line[m.end():])
                n = re.search(r"[0-9]+\.?[0-9]*", rest)
                if n:
                    results[test] = float(n.group())
                break
    return results
