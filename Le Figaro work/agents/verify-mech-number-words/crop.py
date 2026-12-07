import sys
from PIL import Image
src, x0, x1, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
im = Image.open(src)
c = im.crop((x0, 0, x1, im.size[1]))
c = c.resize((c.size[0] * 4, c.size[1] * 4), Image.LANCZOS)
c.save(out)
print(c.size)
