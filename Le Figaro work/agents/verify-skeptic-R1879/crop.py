"""crop.py REF x0 x1 [y0 y1] [scale] -> crops/REF_x0_x1_y0_y1.png enlarged (fractions 0-1 of width/height)."""
import sys, os
from PIL import Image
ref = sys.argv[1]
x0, x1 = float(sys.argv[2]), float(sys.argv[3])
y0 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
y1 = float(sys.argv[5]) if len(sys.argv) > 5 else 1.0
scale = float(sys.argv[6]) if len(sys.argv) > 6 else 3.0
src = os.path.join(r"C:\Users\daniel.navarro\Documents\Ciphers\Le Figaro Unsolved\images", ref + ".jpg")
im = Image.open(src).convert("L")
w, h = im.size
c = im.crop((int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h)))
c = c.resize((int(c.width * scale), int(c.height * scale)), Image.LANCZOS)
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "crops")
os.makedirs(out, exist_ok=True)
p = os.path.join(out, f"{ref}_{x0}_{x1}_{y0}_{y1}.png")
c.save(p)
print(p, im.size)
