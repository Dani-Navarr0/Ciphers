import re, sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from freq import suffix_split, prefix_split

DIA1 = "811634951 0181633 821452390384 531847019 8090 1638137096473464 035454197480370"
DIA2 = ["824811", "64805273811"]
cat1 = re.sub(r"\D", "", DIA1)
tok = sys.argv[1]
lang = sys.argv[2]
if tok == "prefix":
    texts = [" ".join(prefix_split(cat1))] + [" ".join(prefix_split(w)) for w in DIA2]
elif tok == "suffix":
    texts = [" ".join(suffix_split(cat1))] + [" ".join(suffix_split(w)) for w in DIA2]
elif tok == "digits":
    texts = [" ".join(cat1)] + [" ".join(w) for w in DIA2]
best = F.solve(texts, language=lang, passes=6, steps=500_000, digits="numbers")
for fit, key, plains, alphabet in best[:2]:
    print(tok, lang, round(fit, 1), " | ".join(plains))
