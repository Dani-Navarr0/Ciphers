import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

refs = ["18810816-LC15", "18810830-LC15", "18810918-LC15", "18810928-LC15", "18811018-LC15", "18820702-LC15"]
if len(sys.argv) > 2:
    refs = sys.argv[2].split(",")
ads = F.ads(refs)
texts = [re.sub(r"^.*?15\.\s*(—\s*)?", "", a["ct"]).lower() for a in ads]
LANG = "english" if "e" in sys.argv[1] else "french"
rev = len(sys.argv) > 1 and "r" in sys.argv[1]
hom = len(sys.argv) > 1 and "h" in sys.argv[1]
if rev:
    texts = [t[::-1] for t in texts]
for t in texts:
    print(t)
best = F.solve(texts, language=LANG, homophonic=hom, passes=8, steps=1_000_000)
for fit, key, plains, alphabet in best[:3]:
    print(fit)
    print(F.key_table(alphabet, key))
    for r, p in zip(refs, plains):
        print(r, p)
