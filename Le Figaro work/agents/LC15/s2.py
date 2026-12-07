import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

groups = {
 "1879": ["18790809-LC15", "18790917-LC15", "18790924-LC15", "18791007-LC15", "18791015-LC15", "18791021-LC15"],
 "1880": ["18800828-LC15", "18800905-LC15", "18800912-LC15", "18800919-LC15", "18800926-LC15", "18801003-LC15",
          "18801010-LC15", "18801019-LC15", "18801026-LC15", "18810424-LC15"],
}
g = sys.argv[1]
hom = len(sys.argv) > 2 and sys.argv[2] == "h"
refs = groups[g]
ads = F.ads(refs)
texts = [re.sub(r"^.*?15\.\s*(—\s*)?", "", a["ct"]).lower() for a in ads]
best = F.solve(texts, language="french", homophonic=hom, passes=8, steps=1_000_000)
for fit, key, plains, alphabet in best[:3]:
    print(fit)
    print(F.key_table(alphabet, key))
    for r, p in zip(refs, plains):
        print(r, p)
