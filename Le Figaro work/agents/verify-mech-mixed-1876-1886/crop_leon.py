"""Crop and enlarge parts of the LEON scan for symbol-by-symbol checking."""
from PIL import Image

SRC = r"C:\Users\daniel.navarro\Documents\Ciphers\Le Figaro Unsolved\images\18850115-LEON.jpg"
OUT = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-mech-mixed-1876-1886"
im = Image.open(SRC)
print("size", im.size)
w, h = im.size
# line 1 end: "16eo2l"
box1 = (int(w * 0.80), 0, w, int(h * 0.55))
im.crop(box1).resize(((box1[2] - box1[0]) * 4, (box1[3] - box1[1]) * 4), Image.LANCZOS).save(OUT + r"\leon_l1_end.png")
# line 2 first half and second half
box2 = (int(w * 0.03), int(h * 0.45), int(w * 0.30), h)
im.crop(box2).resize(((box2[2] - box2[0]) * 4, (box2[3] - box2[1]) * 4), Image.LANCZOS).save(OUT + r"\leon_l2_a.png")
box3 = (int(w * 0.28), int(h * 0.45), int(w * 0.52), h)
im.crop(box3).resize(((box3[2] - box3[0]) * 4, (box3[3] - box3[1]) * 4), Image.LANCZOS).save(OUT + r"\leon_l2_b.png")
# a reference "l" in clear text: "silence" / "Oublierais"
box4 = (int(w * 0.40), 0, int(w * 0.80), int(h * 0.55))
im.crop(box4).resize(((box4[2] - box4[0]) * 3, (box4[3] - box4[1]) * 3), Image.LANCZOS).save(OUT + r"\leon_l1_mid.png")
