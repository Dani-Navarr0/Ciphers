import sys
from PIL import Image

src, dst, x0, x1, scale = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5])
im = Image.open(src)
w, h = im.size
box = (int(w * x0), 0, int(w * x1), h)
c = im.crop(box)
c = c.resize((c.width * scale, c.height * scale), Image.LANCZOS)
c.save(dst)
print(im.size, box, c.size)
