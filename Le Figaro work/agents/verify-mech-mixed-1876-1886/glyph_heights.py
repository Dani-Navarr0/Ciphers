"""Measure glyph bounding boxes on line 1 of the LEON scan: compare digit 1 with letter l (ascender height)."""
import numpy as np
from PIL import Image

SRC = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1884 Louis family\images\18850115-LEON.jpg"
im = np.array(Image.open(SRC).convert("L")).astype(int)
h, w = im.shape
print("size", w, h)
ink = im < 110

# find line 1 band: rows between the top rule and the middle
rows = ink[:, int(w * 0.05):int(w * 0.98)].sum(1)
for y in range(h):
    print(y, rows[y], end=" | ")
print()


def boxes(y0, y1, x0, x1):
    sub = ink[y0:y1, x0:x1]
    cols = sub.sum(0)
    out = []
    inrun = False
    for x, c in enumerate(cols):
        if c > 0 and not inrun:
            start = x
            inrun = True
        elif c == 0 and inrun:
            inrun = False
            seg = sub[:, start:x]
            ys = np.where(seg.any(1))[0]
            out.append((x0 + start, x0 + x - 1, y0 + ys.min(), y0 + ys.max()))
    if inrun:
        seg = sub[:, start:]
        ys = np.where(seg.any(1))[0]
        out.append((x0 + start, x1 - 1, y0 + ys.min(), y0 + ys.max()))
    return out


import sys
y0, y1 = int(sys.argv[1]), int(sys.argv[2])
x0, x1 = int(sys.argv[3]), int(sys.argv[4])
for b in boxes(y0, y1, x0, x1):
    print("x %4d-%4d  top %3d  bottom %3d  height %2d  width %2d" % (b[0], b[1], b[2], b[3], b[3] - b[2] + 1, b[1] - b[0] + 1))
