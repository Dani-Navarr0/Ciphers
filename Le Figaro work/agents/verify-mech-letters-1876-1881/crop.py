"""Crop and enlarge parts of the scans for symbol checks. Usage: crop.py ref x0 y0 x1 y1 scale out"""
import sys
from PIL import Image

ref, x0, y0, x1, y1, scale, out = sys.argv[1:8]
img = Image.open(r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1877-1880 R family\images\%s.jpg" % ref)
print(img.size)
c = img.crop((int(x0), int(y0), int(x1), int(y1)))
s = float(scale)
c = c.resize((int(c.width * s), int(c.height * s)), Image.LANCZOS)
c.save(out)
