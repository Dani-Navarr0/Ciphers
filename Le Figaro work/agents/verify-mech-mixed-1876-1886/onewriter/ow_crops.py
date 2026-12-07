import sys
from PIL import Image

BASE = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1881-1887 one writer\images"
OUT = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-mech-mixed-1876-1886\onewriter"


def crop(ref, box, name, scale=3):
    im = Image.open(BASE + "\\" + ref + ".jpg")
    if box is None:
        print(ref, im.size)
        return
    c = im.crop(box)
    c = c.resize((c.width * scale, c.height * scale), Image.LANCZOS)
    c.save(OUT + "\\" + name + ".png")


if __name__ == '__main__':
    if len(sys.argv) == 1:
        for r in ('18810607-8', '18810517', '18860127-U'):
            crop(r, None, None)
    else:
        ref, x0, y0, x1, y1, name = sys.argv[1:7]
        scale = int(sys.argv[7]) if len(sys.argv) > 7 else 3
        crop(ref, (int(x0), int(y0), int(x1), int(y1)), name, scale)
