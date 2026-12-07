"""crop.py REF x0 y0 x1 y1 scale out.png  -- crop a scan region (from 'to be reported' one writer folder) and enlarge it."""
import sys
from PIL import Image
ref, x0, y0, x1, y1, scale, out = sys.argv[1:8]
im = Image.open(r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1881-1887 one writer\images\%s.jpg" % ref)
x0, y0, x1, y1 = map(int, (x0, y0, x1, y1))
if x1 <= 0:
    x1 = im.size[0]
if y1 <= 0:
    y1 = im.size[1]
c = im.crop((x0, y0, x1, y1))
s = float(scale)
c = c.resize((int(c.size[0] * s), int(c.size[1] * s)), Image.LANCZOS)
c.save(out)
print(c.size)
