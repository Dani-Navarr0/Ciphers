"""Crop and enlarge part of a scan: python crop.py IMAGEPATH x0 y0 x1 y1 scale out.png
(x/y as fractions 0-1000 of width/height)."""
import sys
from PIL import Image

path, x0, y0, x1, y1, scale, out = sys.argv[1], *map(int, sys.argv[2:7]), sys.argv[7]
im = Image.open(path)
W, H = im.size
print(im.size)
c = im.crop((x0 * W // 1000, y0 * H // 1000, x1 * W // 1000, y1 * H // 1000))
c = c.resize((c.width * scale, c.height * scale), Image.LANCZOS)
c.save(out)
