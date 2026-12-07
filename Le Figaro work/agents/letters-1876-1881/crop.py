"""Crop and enlarge part of a scan: python crop.py REF x0 y0 x1 y1 scale out.png"""
import sys
from PIL import Image
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

ref, x0, y0, x1, y1, scale, out = sys.argv[1], *map(int, sys.argv[2:7]), sys.argv[7]
im = Image.open(F.image_path(ref))
print(im.size)
c = im.crop((x0, y0, x1, y1))
c = c.resize((c.width * scale, c.height * scale), Image.LANCZOS)
c.save(out)
