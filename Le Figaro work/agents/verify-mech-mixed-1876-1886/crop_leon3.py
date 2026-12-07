"""Crop the end of line 2 and the f symbol of the LEON scan."""
from PIL import Image

SRC = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1884 Louis family\images\18850115-LEON.jpg"
OUT = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-mech-mixed-1876-1886"
im = Image.open(SRC).convert("L")
w, h = im.size


def save(box, name, k=4):
    im.crop(box).resize(((box[2] - box[0]) * k, (box[3] - box[1]) * k), Image.LANCZOS).save(OUT + "\\" + name)


save((int(w * 0.70), int(h * 0.45), int(w * 0.90), h), "leon_l2_end.png")
save((int(w * 0.17), int(h * 0.45), int(w * 0.27), h), "leon_f_close.png", 8)
