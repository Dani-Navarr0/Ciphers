"""cols.py REF y0 y1 [thr] : print ink runs (x ranges) in a horizontal band of a scan."""
import sys
import numpy as np
from PIL import Image
ref = sys.argv[1]
y0, y1 = int(sys.argv[2]), int(sys.argv[3])
thr = int(sys.argv[4]) if len(sys.argv) > 4 else 110
im = np.array(Image.open(rf"C:\Users\daniel.navarro\Documents\Ciphers\Le Figaro Unsolved\images\{ref}.jpg").convert("L"))
band = im[y0:y1]
ink = (band < thr).sum(axis=0)
runs, start = [], None
for x, v in enumerate(ink):
    if v > 0 and start is None:
        start = x
    if v == 0 and start is not None:
        runs.append((start, x - 1)); start = None
if start is not None:
    runs.append((start, len(ink) - 1))
print(runs)
