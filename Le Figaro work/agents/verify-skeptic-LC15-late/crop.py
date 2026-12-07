import sys
from PIL import Image
IMG = r"C:\Users\daniel.navarro\Documents\Ciphers\Le Figaro Unsolved\images\{}.jpg"
OUT = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-skeptic-LC15-late\{}_{}.png"
ref = sys.argv[1]
im = Image.open(IMG.format(ref)).convert("L")
w, h = im.size
print(w, h)
parts = int(sys.argv[2]) if len(sys.argv) > 2 else 2
for k in range(parts):
    x0 = int(w * k / parts) - (20 if k else 0)
    x1 = min(w, int(w * (k + 1) / parts) + 20)
    c = im.crop((max(0, x0), 0, x1, h))
    c = c.resize((c.size[0] * 3, c.size[1] * 3), Image.LANCZOS)
    c.save(OUT.format(ref, k))
