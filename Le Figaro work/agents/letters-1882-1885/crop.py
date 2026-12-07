"""crop.py REF x0 y0 x1 y1 scale out.png : crop and enlarge part of a scan."""
import sys
from PIL import Image
ref, x0, y0, x1, y1, sc, out = sys.argv[1], *map(int, sys.argv[2:7]), sys.argv[7]
im = Image.open(rf"C:\Users\daniel.navarro\Documents\Ciphers\Le Figaro Unsolved\images\{ref}.jpg")
c = im.crop((x0, y0, x1, y1))
c = c.resize((c.width * sc, c.height * sc), Image.LANCZOS)
c.save(out)
print(c.size)
