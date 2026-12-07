"""Crop/enlarge parts of the Alice scans and print column profiles of the superscript row."""
import sys
from PIL import Image
import numpy as np

OUT = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-skeptic-letters-1882-1885"
IMG = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1882 Alice family\images"

im = Image.open(IMG + r"\18820407-G.jpg").convert("L")
print("0407 size", im.size)
W, H = im.size
# two halves enlarged
for i, (x0, x1) in enumerate([(0, 450), (420, 870), (840, W)]):
    c = im.crop((x0, 0, x1, H)).resize(((x1 - x0) * 3, H * 3), Image.LANCZOS)
    c.save(OUT + rf"\0407_part{i}.png")

a = np.array(im).astype(float)
# find rows: ink profile per row
rows = (a < 110).sum(axis=1)
print("row ink:", " ".join(f"{y}:{v}" for y, v in enumerate(rows) if v > 0))

im2 = Image.open(IMG + r"\18820402.jpg").convert("L")
print("0402 size", im2.size)
W2, H2 = im2.size
for i, (x0, x1, y0, y1) in enumerate([(0, 450, 0, 60), (0, 650, 40, 110), (600, W2, 40, 110), (0, 650, 90, H2)]):
    c = im2.crop((x0, y0, x1, y1)).resize(((x1 - x0) * 3, (y1 - y0) * 3), Image.LANCZOS)
    c.save(OUT + rf"\0402_part{i}.png")
