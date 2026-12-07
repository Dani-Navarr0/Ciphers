"""Crop and enlarge regions of the two Bonjour scans for glyph checks (verifier, independent of the solver)."""
import os
import sys
from PIL import Image

# The scans were moved (by the orchestrator) from 'Le Figaro Unsolved\images' to the family folder below.
IMG = os.path.join("C:\\", "Users", "daniel.navarro", "Documents", "Ciphers", "Solved", "Le Figaro",
                   "to be reported", "1876 Bonjour family", "images")
OUT = os.path.dirname(os.path.abspath(__file__))

ref = sys.argv[1]
im = Image.open(os.path.join(IMG, ref + ".jpg"))
print(ref, im.size)
if len(sys.argv) > 2:
    x0, y0, x1, y1, scale = (int(v) for v in sys.argv[2:7])
    name = sys.argv[7]
    c = im.crop((x0, y0, x1, y1))
    c = c.resize(((x1 - x0) * scale, (y1 - y0) * scale), Image.LANCZOS)
    c.save(os.path.join(OUT, name))
    print("saved", name)
