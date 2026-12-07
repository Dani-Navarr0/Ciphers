"""Crop a region of a scan and upscale it. Usage: crop.py ref x0 y0 x1 y1 scale out_name"""
import sys
from PIL import Image

ref, x0, y0, x1, y1, scale, out = sys.argv[1], *map(int, sys.argv[2:7]), sys.argv[7]
im = Image.open(rf"C:\Users\daniel.navarro\Documents\Ciphers\Le Figaro Unsolved\images\{ref}.jpg")
c = im.crop((x0, y0, x1, y1))
c = c.resize((c.width * scale, c.height * scale), Image.LANCZOS)
c.save(rf"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-mech-NDJ\{out}.png")
print(c.size)
