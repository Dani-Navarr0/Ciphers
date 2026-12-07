"""Crop and enlarge parts of the ANONYME scan for close reading."""
from PIL import Image
src = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1877-1900 simple keys\images\18810701-ANONYME.jpg"
out = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-skeptic-letters-1876-1881"
im = Image.open(src)
print(im.size)
w, h = im.size
boxes = {"line1": (380, 0, w, 85), "line2a": (0, 60, 700, 140), "line2b": (650, 60, w, 140)}
for name, b in boxes.items():
    c = im.crop(b)
    c = c.resize((c.width * 2, c.height * 2), Image.LANCZOS)
    c.save(out + "\\" + name + ".png")
