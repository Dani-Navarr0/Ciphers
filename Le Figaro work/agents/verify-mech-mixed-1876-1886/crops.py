import sys
from PIL import Image
D = r"C:\Users\daniel.navarro\Documents\Ciphers\Solved\Le Figaro\to be reported\1877-1900 simple keys\images"
O = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-mech-mixed-1876-1886"
for r in ['18841009-K4', '18840407-K2K', '18810818', '18810618-83']:
    im = Image.open(D + '\\' + r + '.jpg')
    print(r, im.size)
    w, h = im.size
    # split into left/right halves, enlarge 2x
    for k, (x0, x1) in enumerate([(0, w // 2 + 40), (w // 2 - 40, w)]):
        c = im.crop((x0, 0, x1, h)).resize(((x1 - x0) * 2, h * 2), Image.LANCZOS)
        c.save(f'{O}\\crop_{r}_{k}.png')
