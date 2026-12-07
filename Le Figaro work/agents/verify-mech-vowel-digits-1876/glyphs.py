"""Put the candidate '1' / 'l' glyphs of the two Bonjour scans side by side (same scale) for comparison."""
import os
from PIL import Image

IMG = os.path.join("C:\\", "Users", "daniel.navarro", "Documents", "Ciphers", "Solved", "Le Figaro",
                   "to be reported", "1876 Bonjour family", "images")
OUT = os.path.dirname(os.path.abspath(__file__))
S = 6

# (ref, label, x0, y0, x1, y1) in original pixels
BOXES = [
    ("18760206-bonjour", "M1a83", 690, 15, 745, 75),
    ("18760206-bonjour", "13a2", 815, 15, 870, 75),
    ("18760206-bonjour", "m1", 1165, 15, 1215, 75),
    ("18760206-bonjour", "613b2", 1375, 15, 1420, 75),
    ("18760206-bonjour", "7h1am", 290, 70, 350, 130),
    ("18760213-bonjour", "613b2ab", 920, 15, 965, 75),
    ("18760213-bonjour", "e1ac", 1110, 15, 1165, 75),
    ("18760213-bonjour", "c454", 1225, 15, 1275, 75),
]

tiles = []
for ref, label, x0, y0, x1, y1 in BOXES:
    im = Image.open(os.path.join(IMG, ref + ".jpg")).convert("L")
    c = im.crop((x0, y0, x1, y1)).resize(((x1 - x0) * S, (y1 - y0) * S), Image.LANCZOS)
    tiles.append(c)
    print(label, ref, (x0, y0, x1, y1))
W = sum(t.size[0] for t in tiles) + 20 * len(tiles)
H = max(t.size[1] for t in tiles)
canvas = Image.new("L", (W, H), 255)
x = 0
for t in tiles:
    canvas.paste(t, (x, 0))
    x += t.size[0] + 20
canvas.save(os.path.join(OUT, "ones.png"))
print("saved ones.png", canvas.size)
