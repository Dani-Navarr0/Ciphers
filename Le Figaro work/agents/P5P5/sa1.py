import sys, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

refs = ["18761015-P", "18761104-P", "18761202-P5P5"]
ads = F.ads(refs)
texts = []
for a in ads:
    ct = a["ct"]
    # join drop cap with 5p5
    ct = ct[0] + ct[2:]
    texts.append(ct)
print(texts)
homo = len(sys.argv) > 1 and sys.argv[1] == "h"
lang = sys.argv[2] if len(sys.argv) > 2 else "french"
t0 = time.time()
best = F.solve(texts, language=lang, homophonic=homo, passes=6, steps=800_000, case_sensitive=False)
print("time", time.time() - t0)
for fit, key, plains, alphabet in best[:4]:
    print(fit, F.key_table(alphabet, key))
    for lo in F.lay_over(texts, plains, case_sensitive=False):
        print(lo)
    print()
