import re

ALIASES = {
    "hemoglobin": ["hemoglobin", "haemoglobin", "hb", "hgb"],
    "wbc": ["wbc", "white blood cell", "total leucocyte count", "total leukocyte count", "tlc"],
    "platelets": ["platelet count", "platelets", "plt"],
    "creatinine": ["creatinine", "serum creatinine"],
    "hba1c": ["hba1c", "glycated hemoglobin", "glycosylated hemoglobin"],
}

def _pattern(alias):
    body = r"\s*".join(re.escape(w) for w in alias.split())
    if len(alias.replace(" ", "")) <= 4:
        return rf"(?<![a-z]){body}(?![a-z])"
    return body

PAIRS = sorted(
    [(a, t) for t, names in ALIASES.items() for a in names],
    key=lambda p: -len(p[0]),
)
COMPILED = [(re.compile(_pattern(a)), t) for a, t in PAIRS]

def parse_report(text):
    results = {}
    for line in text.lower().splitlines():
        for pattern, test in COMPILED:
            m = pattern.search(line)
            if m:
                rest = re.sub(r"\(.*?\)", " ", line[m.end():])
                rest = re.sub(r"10\s*\^\s*\d+", " ", rest)   # remove units like 10^3
                n = re.search(r"[0-9]+\.?[0-9]*", rest)
                if n:
                    results[test] = float(n.group())
                break
    return results
