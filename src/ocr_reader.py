import numpy as np
from PIL import Image
from rapidocr_onnxruntime import RapidOCR

_engine = None

def get_engine():
    global _engine
    if _engine is None:
        _engine = RapidOCR()
    return _engine

def read_text(image_file):
    """image_file: a path or an uploaded file. Returns the text, one report line per row."""
    img = np.array(Image.open(image_file).convert("RGB"))
    result, _ = get_engine()(img)
    if not result:
        return ""
    items = []
    for box, text, score in result:
        xs = [p[0] for p in box]
        ys = [p[1] for p in box]
        items.append({"x": min(xs), "yc": sum(ys) / 4, "h": max(ys) - min(ys), "text": text})
    items.sort(key=lambda d: d["yc"])

    lines, current = [], [items[0]]
    for it in items[1:]:
        if abs(it["yc"] - current[-1]["yc"]) < 0.6 * max(it["h"], 1):
            current.append(it)
        else:
            lines.append(current)
            current = [it]
    lines.append(current)

    return "\n".join(
        " ".join(d["text"] for d in sorted(line, key=lambda d: d["x"])) for line in lines
    )
