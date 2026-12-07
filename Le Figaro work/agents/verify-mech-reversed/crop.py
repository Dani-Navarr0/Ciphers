"""Crop and upscale parts of the SALAM scans for symbol checks. Usage: crop.py"""
import sys
from PIL import Image

IMG = r"C:\Users\daniel.navarro\Documents\Ciphers\Le Figaro Unsolved\images\%s.jpg"
OUT = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-mech-reversed\%s"

for ref in ["18780525-SALAM", "18780611-SALAM", "18780628-SALAM"]:
    im = Image.open(IMG % ref)
    w, h = im.size
    print(ref, w, h)
    # split into left and right halves, upscale x2
    for k, (a, b) in enumerate([(0, w // 2 + 40), (w // 2 - 40, w)]):
        c = im.crop((a, 0, b, h))
        c = c.resize((c.size[0] * 2, c.size[1] * 2), Image.LANCZOS)
        c.save(OUT % ("%s_part%d.png" % (ref, k)))
