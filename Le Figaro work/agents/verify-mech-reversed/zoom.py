import sys
from PIL import Image
src = r"C:\Users\daniel.navarro\Documents\Ciphers\Le Figaro Unsolved\images\19001002-ABM.jpg"
out = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-mech-reversed"
im = Image.open(src)
print(im.size)
boxes = {
    "line1_right": (700, 30, 1500, 110),   # etterol ed. d.n. 65.
    "line2_trofenarf": (300, 95, 760, 170),  # trofenarf
    "line2_tail": (700, 95, 1250, 170),     # t.t. c.a. oppe.
}
for name, b in boxes.items():
    c = im.crop(b)
    c = c.resize((c.width * 3, c.height * 3), Image.LANCZOS)
    c.save(out + "\\" + name + ".png")
    print(name, c.size)
