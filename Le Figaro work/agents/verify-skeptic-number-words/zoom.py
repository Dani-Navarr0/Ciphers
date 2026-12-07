import os, sys
from PIL import Image
D = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1875 Souci family\images"
OUT = os.path.dirname(os.path.abspath(__file__))
ref, x0, y0, x1, y1, name = sys.argv[1], *map(int, sys.argv[2:6]), sys.argv[6]
im = Image.open(os.path.join(D, ref + ".jpg")).crop((x0, y0, x1, y1))
im.resize(((x1 - x0) * 6, (y1 - y0) * 6), Image.LANCZOS).save(os.path.join(OUT, name))
