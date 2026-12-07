"""crop.py REF x0 x1 [scale] -> crops/REF_x0_x1.png (fractions of width), enlarged."""
import sys, os
from PIL import Image
ref = sys.argv[1]
x0, x1 = float(sys.argv[2]), float(sys.argv[3])
scale = float(sys.argv[4]) if len(sys.argv) > 4 else 2.0
src = os.path.join(r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1879-1883 N. D. J. family\images", ref + ".jpg")
im = Image.open(src)
w, h = im.size
c = im.crop((int(x0 * w), 0, int(x1 * w), h))
c = c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "crops")
os.makedirs(out, exist_ok=True)
p = os.path.join(out, f"{ref}_{x0}_{x1}.png")
c.save(p)
print(p)
