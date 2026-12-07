from PIL import Image
OUT = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-skeptic-letters-1882-1885"
IMG = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1882 Alice family\images"
im2 = Image.open(IMG + r"\18820402.jpg").convert("L")
W2, H2 = im2.size
for i, (x0, x1, y0, y1) in enumerate([(550, 1000, 110, 165), (350, 1296, 0, 60)]):
    c = im2.crop((x0, y0, x1, y1)).resize(((x1 - x0) * 3, (y1 - y0) * 3), Image.LANCZOS)
    c.save(OUT + rf"\0402_end{i}.png")
