"""Crop and enlarge part of a scan: crop.py REF x0 y0 x1 y1 scale out_name"""
import os
import sys
from PIL import Image

d = r"C:\Users\daniel.navarro\Documents\Ciphers\Le Figaro Unsolved\images"
out = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\reversed"
ref, x0, y0, x1, y1, sc, name = sys.argv[1:8]
im = Image.open(os.path.join(d, ref + ".jpg")).convert("L")
c = im.crop((int(x0), int(y0), int(x1), int(y1)))
s = float(sc)
c = c.resize((int(c.width * s), int(c.height * s)), Image.LANCZOS)
c.save(os.path.join(out, name))
print(c.size)
