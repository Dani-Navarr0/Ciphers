"""More crops of the LEON scan: rest of line 2 and close-ups of 1 vs l."""
from PIL import Image

SRC = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1884 Louis family\images\18850115-LEON.jpg"
OUT = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-mech-mixed-1876-1886"
im = Image.open(SRC).convert("L")
w, h = im.size


def save(box, name, k=4):
    im.crop(box).resize(((box[2] - box[0]) * k, (box[3] - box[1]) * k), Image.LANCZOS).save(OUT + "\\" + name)


save((int(w * 0.50), int(h * 0.45), int(w * 0.75), h), "leon_l2_c.png")
save((int(w * 0.20), int(h * 0.45), int(w * 0.40), h), "leon_l2_mid.png")
# close-up of "16eo2l": first 1 and last symbol
save((int(w * 0.88), 0, w, int(h * 0.55)), "leon_16eo2l_close.png", 8)
# close-up of "76ll6k" in line 2 (approx 37%-47%)
save((int(w * 0.36), int(h * 0.45), int(w * 0.46), h), "leon_ll_close.png", 8)
