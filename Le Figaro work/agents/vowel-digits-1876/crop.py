"""Crop and enlarge part of an ad scan: python crop.py <ref> x0 y0 x1 y1 [scale] -> crops/<ref>_<x0>_<y0>.png
Coordinates are fractions (0-1) of the image width/height."""
import os
import sys
from PIL import Image

ref = sys.argv[1]
x0, y0, x1, y1 = map(float, sys.argv[2:6])
scale = float(sys.argv[6]) if len(sys.argv) > 6 else 3
img = Image.open(os.path.join(r"C:\Users\daniel.navarro\Documents\Ciphers\Le Figaro Unsolved\images", ref + ".jpg"))
w, h = img.size
box = (int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))
c = img.crop(box)
c = c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS)
os.makedirs("crops", exist_ok=True)
out = os.path.join("crops", f"{ref}_{int(x0*100)}_{int(y0*100)}.png")
c.save(out)
print(os.path.abspath(out), img.size)
