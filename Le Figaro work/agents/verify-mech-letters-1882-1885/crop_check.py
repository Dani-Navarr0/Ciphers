"""Crops/enlargements of the two Alice scans and column-ink profiles for superscript placement."""
import sys
import numpy as np
from PIL import Image

IMG = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1882 Alice family\images"
OUT = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-mech-letters-1882-1885"

im = Image.open(IMG + r"\18820407-G.jpg").convert("L")
a = np.array(im).astype(int)
print("0407-G size", a.shape)

# row profile to find the superscript band and the text band
dark = a < 110
rows = dark.sum(axis=1)
for y in range(a.shape[0]):
    print(y, rows[y], end=" | ")
print()

# crops of the whole line at 3x, in two halves
for i, (x0, x1) in enumerate([(0, 480), (440, 960), (880, 1289)]):
    c = im.crop((x0, 0, x1, 137)).resize(((x1 - x0) * 3, 137 * 3), Image.LANCZOS)
    c.save(OUT + rf"\0407G_part{i}.png")

im2 = Image.open(IMG + r"\18820402.jpg").convert("L")
for i, (x0, y0, x1, y1) in enumerate([(0, 0, 420, 65), (380, 0, 860, 65), (820, 0, 1296, 65),
                                       (0, 55, 650, 125), (600, 55, 1296, 125), (0, 110, 800, 181)]):
    c = im2.crop((x0, y0, x1, y1)).resize(((x1 - x0) * 3, (y1 - y0) * 3), Image.LANCZOS)
    c.save(OUT + rf"\0402_part{i}.png")
