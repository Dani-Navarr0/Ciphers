import os
from PIL import Image

D = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1875 Souci family\images"
OUT = os.path.dirname(os.path.abspath(__file__))
for ref in ["18750923-5", "18750826-Souci"]:
    im = Image.open(os.path.join(D, ref + ".jpg"))
    w, h = im.size
    print(ref, im.size)
    im.crop((0, 0, w // 2, h)).resize((w // 2 * 3, h * 3), Image.LANCZOS).save(os.path.join(OUT, ref + "_L.png"))
    im.crop((w // 2, 0, w, h)).resize(((w - w // 2) * 3, h * 3), Image.LANCZOS).save(os.path.join(OUT, ref + "_R.png"))
