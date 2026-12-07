"""Crop and upscale scan regions for digit-level checking."""
from PIL import Image

IMG = r"C:\Users\daniel.navarro\Documents\Ciphers\Le Figaro Unsolved\images\{}.jpg"
OUT = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-mech-Jane\{}"

jobs = [
    ("18860908-Jane", (0, 0, 650, 200), "c08_tl.png"),
    ("18860908-Jane", (620, 0, 1301, 200), "c08_tr.png"),
    ("18860908-Jane", (0, 190, 650, 391), "c08_bl.png"),
    ("18860908-Jane", (620, 190, 1301, 391), "c08_br.png"),
    ("18860906-Jane", (0, 0, 660, 230), "c06_tl.png"),
    ("18860906-Jane", (640, 0, 1317, 230), "c06_tr.png"),
    ("18860906-Jane", (0, 220, 660, 441), "c06_bl.png"),
    ("18860906-Jane", (640, 220, 1317, 441), "c06_br.png"),
]
for ref, box, name in jobs:
    im = Image.open(IMG.format(ref)).crop(box)
    im = im.resize((im.width * 2, im.height * 2), Image.LANCZOS)
    im.save(OUT.format(name))
    print(name, im.size)
