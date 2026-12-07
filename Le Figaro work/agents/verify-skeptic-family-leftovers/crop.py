import sys
from PIL import Image
src = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1877-1880 R letters family\images\18771108-R.jpg"
out = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-skeptic-family-leftovers"
im = Image.open(src)
print(im.size)
W, H = im.size
# top line, left half and right half
boxes = {"top_left": (0, 0, W // 2, H // 2 + 5), "top_right": (W // 2 - 40, 0, W, H // 2 + 5),
         "bottom": (0, H // 2 - 5, W // 2, H)}
for name, b in boxes.items():
    c = im.crop(b)
    c = c.resize((c.size[0] * 3, c.size[1] * 3), Image.LANCZOS)
    c.save(out + "\\" + name + ".png")
