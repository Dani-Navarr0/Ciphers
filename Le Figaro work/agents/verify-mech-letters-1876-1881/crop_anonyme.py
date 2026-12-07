from PIL import Image
import glob
src = glob.glob(r"C:\Users\daniel.navarro\Documents\Ciphers\**\images\18810701-ANONYME.jpg", recursive=True)[0]
print(src)
out = r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-mech-letters-1876-1881"
im = Image.open(src)
print(im.size)
w, h = im.size
l2a = im.crop((0, int(h*0.38), w//2, int(h*0.70)))
l2a = l2a.resize((l2a.size[0]*3, l2a.size[1]*3), Image.LANCZOS)
l2a.save(out + r"\anonyme_line2a.png")
l2b = im.crop((w//2-50, int(h*0.38), w, int(h*0.70)))
l2b = l2b.resize((l2b.size[0]*3, l2b.size[1]*3), Image.LANCZOS)
l2b.save(out + r"\anonyme_line2b.png")
l1 = im.crop((0, int(h*0.05), w, int(h*0.42)))
l1 = l1.resize((l1.size[0]*2, l1.size[1]*2), Image.LANCZOS)
l1.save(out + r"\anonyme_line1.png")
