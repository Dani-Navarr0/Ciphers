"""Print thresholded ASCII art of glyph regions in a scan, to compare c and e."""
import sys
from PIL import Image

BASE = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1881-1887 one writer\images"


def ascii_glyph(ref, x0, y0, x1, y1, thr):
    im = Image.open(BASE + "\\" + ref + ".jpg").convert('L')
    for y in range(y0, y1):
        row = ''
        for x in range(x0, x1):
            v = im.getpixel((x, y))
            row += '#' if v < thr else ('+' if v < thr + 50 else '.')
        print(f'{y:3d} {row}')


if __name__ == '__main__':
    ref = sys.argv[1]
    x0, y0, x1, y1, thr = map(int, sys.argv[2:7])
    ascii_glyph(ref, x0, y0, x1, y1, thr)
