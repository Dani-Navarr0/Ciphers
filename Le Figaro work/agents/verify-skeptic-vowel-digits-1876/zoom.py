"""Crop and enlarge parts of a scan: zoom.py <ref> <x0> <y0> <x1> <y1> <scale> <out>"""
import glob
import sys
from PIL import Image

ref, x0, y0, x1, y1, scale, out = sys.argv[1:8]
paths = glob.glob(rf"C:\Users\daniel.navarro\Documents\Ciphers\**\{ref}.jpg", recursive=True)
img = Image.open(paths[0])
print(paths[0], img.size)
c = img.crop((int(x0), int(y0), int(x1), int(y1)))
s = float(scale)
c = c.resize((int(c.width * s), int(c.height * s)), Image.LANCZOS)
c.save(out)
