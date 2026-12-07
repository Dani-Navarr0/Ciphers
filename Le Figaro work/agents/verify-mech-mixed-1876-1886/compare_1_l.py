"""Side-by-side: digit 1 (start of 16eo2l), the disputed last symbol of 16eo2l, clear-text l (Oublierais), cipher l (line 2)."""
from PIL import Image

SRC = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1884 Louis family\images\18850115-LEON.jpg"
OUT = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-mech-mixed-1876-1886\compare_1_l.png"
im = Image.open(SRC).convert("L")
crops = [
    (1135, 15, 1161, 66),   # digit 1
    (1270, 15, 1294, 66),   # disputed symbol
    (866, 15, 887, 66),     # clear-text l in Oublierais
    (112, 68, 133, 119),    # cipher l in 6lodc (line 2)
    (563, 68, 599, 119),    # cipher ll in 76ll6k
]
k = 6
tiles = [im.crop(b).resize(((b[2] - b[0]) * k, (b[3] - b[1]) * k), Image.LANCZOS) for b in crops]
W = sum(t.width for t in tiles) + 20 * (len(tiles) + 1)
H = max(t.height for t in tiles) + 40
canvas = Image.new("L", (W, H), 255)
x = 20
for t in tiles:
    canvas.paste(t, (x, 20))
    x += t.width + 20
canvas.save(OUT)
print("saved", OUT)
