import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

refs = ["18790809-LC15", "18790917-LC15", "18790924-LC15", "18791007-LC15", "18791015-LC15", "18791021-LC15",
        "18800828-LC15", "18800905-LC15", "18800912-LC15", "18800919-LC15", "18800926-LC15", "18801003-LC15",
        "18801010-LC15", "18801019-LC15", "18801026-LC15", "18810424-LC15"]
ads = F.ads(refs)
texts = []
for a in ads:
    t = re.sub(r"^.*?15\.\s*(—\s*)?", "", a["ct"]).lower()
    texts.append(t)
    print(a["ref"], t)
hom = len(sys.argv) > 1 and sys.argv[1] == "h"
best = F.solve(texts, language="french", homophonic=hom, passes=6, steps=1_000_000)
for fit, key, plains, alphabet in best[:3]:
    print(fit)
    print(F.key_table(alphabet, key))
    for r, p in zip(refs, plains):
        print(r, p)
