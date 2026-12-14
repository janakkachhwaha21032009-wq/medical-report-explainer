import re

ALIASES = {
    "hemoglobin": ["hemoglobin", "haemoglobin", "hb", "hgb"],
    "wbc": ["wbc", "white blood cell", "total leucocyte count", "total leukocyte count", "tlc"],
    "platelets": ["platelet count", "platelets", "plt"],
    "creatinine": ["creatinine", "serum creatinine"],
    "hba1c": ["hba1c", "glycated hemoglobin", "glycosylated hemoglobin"],
}

def _pattern(alias):
    # spaces in the alias become optional, so "platelet count" also matches "plateletcount"
    body = r"\s*".join(re.escape(w) for w in alias.split())
    # short names (hb, plt, tlc) must stand alone as words, long names can be glued to other text
    return rf"\b{body}\b" if len(alias.replace(" ", "")) <= 4 else body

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
                n = re.search(r"[0-9]+\.?[0-9]*", rest)
                if n:
                    results[test] = float(n.group())
                break
    return results
