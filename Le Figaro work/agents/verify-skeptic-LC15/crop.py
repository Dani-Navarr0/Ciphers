import sys
from PIL import Image
src, x0, x1, out, scale = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5])
im = Image.open(src)
w, h = im.size
c = im.crop((x0, 0, min(x1, w), h))
c = c.resize((c.size[0] * scale, c.size[1] * scale), Image.LANCZOS)
c.save(out)
print(out, c.size)
