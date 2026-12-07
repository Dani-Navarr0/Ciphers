"""Vertical extent (top/bottom dark rows) of glyph columns in a scan strip, to compare l with digits/capitals."""
import sys
from PIL import Image

BASE = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1881-1887 one writer\images"

ref = sys.argv[1]
x0, x1, y0, y1, thr = map(int, sys.argv[2:7])
im = Image.open(BASE + "\\" + ref + ".jpg").convert('L')
# segment columns into glyphs: a column is 'ink' if any pixel < thr in y0..y1
cols = []
for x in range(x0, x1):
    ink = [y for y in range(y0, y1) if im.getpixel((x, y)) < thr]
    cols.append((x, ink))
glyph = []
out = []
for x, ink in cols + [(x1, [])]:
    if ink:
        glyph.append((x, ink))
    elif glyph:
        xs = [g[0] for g in glyph]
        ys = [y for g in glyph for y in g[1]]
        out.append((min(xs), max(xs), min(ys), max(ys)))
        glyph = []
for g in out:
    if g[1] - g[0] >= 2:
        print(f'x {g[0]}-{g[1]}  top {g[2]}  bottom {g[3]}  height {g[3]-g[2]+1}')
