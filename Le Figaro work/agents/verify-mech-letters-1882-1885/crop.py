import sys
from PIL import Image
src, out, x0, x1, scale = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
im = Image.open(src)
w, h = im.size
print("size", w, h)
c = im.crop((int(w * x0), 0, int(w * x1), h))
c = c.resize((c.width * scale, c.height * scale), Image.LANCZOS)
c.save(out)
