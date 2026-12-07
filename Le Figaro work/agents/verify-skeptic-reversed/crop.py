"""Crop and upscale regions of the 19001002-ABM scan: python crop.py x0 y0 x1 y1 scale outname"""
import sys
from PIL import Image

IMG = r"C:\Users\daniel.navarro\Documents\Ciphers\Le Figaro Unsolved\images\19001002-ABM.jpg"
OUT = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-skeptic-reversed"

im = Image.open(IMG)
if len(sys.argv) == 1:
    print(im.size)
    sys.exit()
x0, y0, x1, y1, sc = map(int, sys.argv[1:6])
c = im.crop((x0, y0, x1, y1))
c = c.resize(((x1 - x0) * sc, (y1 - y0) * sc), Image.LANCZOS)
c.save(OUT + "\\" + sys.argv[6])
print("saved", sys.argv[6], c.size)
