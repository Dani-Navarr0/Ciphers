"""Column-ink runs for the superscript band and the text band of 18820407-G (independent check of placement)."""
import numpy as np
from PIL import Image

IMG = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1882 Alice family\images\18820407-G.jpg"
a = np.array(Image.open(IMG).convert("L")).astype(int)


def runs(y0, y1, thr=110, mincol=2, gap=1):
    band = (a[y0:y1] < thr).sum(axis=0) >= mincol
    out, start = [], None
    for x, v in enumerate(band):
        if v and start is None:
            start = x
        if not v and start is not None:
            out.append((start, x - 1))
            start = None
    if start is not None:
        out.append((start, len(band) - 1))
    # merge runs separated by <= gap columns
    merged = []
    for r in out:
        if merged and r[0] - merged[-1][1] <= gap + 1:
            merged[-1] = (merged[-1][0], r[1])
        else:
            merged.append(r)
    return merged


sup = [r for r in runs(18, 62, mincol=3) if r[1] - r[0] >= 6]
txt = [r for r in runs(68, 113, mincol=3) if r[1] - r[0] >= 2]
print("superscript glyph runs (x0-x1):")
print("  ", sup)
print("text glyph runs (x0-x1):")
print("  ", txt)
