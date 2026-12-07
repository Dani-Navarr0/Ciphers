import re, sys, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from freq import MDG, suffix_split

mode = sys.argv[1] if len(sys.argv) > 1 else "all"
refs = list(MDG)
if mode == "noshort":
    refs = ["18780928-MDG", "18781109-MDG", "18790510-GDM"]
texts = []
for r in refs:
    cat = re.sub(r"\D", "", MDG[r])
    toks = suffix_split(cat)
    if "sep" in sys.argv:
        toks = [t for t in toks if t != "10"]
    texts.append(" ".join(toks))
t0 = time.time()
best = F.solve(texts, language="french", homophonic=("homo" in sys.argv), passes=6, steps=800_000, digits="numbers")
print("time", time.time() - t0)
for fit, key, plains, alphabet in best[:4]:
    print(round(fit, 1), F.key_table(alphabet, key))
    for r, p in zip(refs, plains):
        print("  ", r, p)
