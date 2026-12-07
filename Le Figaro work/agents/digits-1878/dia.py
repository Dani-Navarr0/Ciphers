import re, sys, time
from collections import Counter
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from freq import suffix_split, prefix_split

DIA1 = "811634951 : 0181633 821452390384 : 531847019-8090 : 1638137096473464 035454197480370"
DIA2 = ["824811", "64805273811"]

cat1 = re.sub(r"\D", "", DIA1)
print(len(cat1), cat1)
print("digits", sorted(Counter(cat1 + "".join(DIA2)).items(), key=lambda x: -x[1]))
print("suffix", suffix_split(cat1))
print("prefix", prefix_split(cat1))
print("pairs", [cat1[i:i + 2] for i in range(0, len(cat1), 2)])
c = Counter(suffix_split(cat1) + suffix_split(DIA2[0]) + suffix_split(DIA2[1]))
print("suffix codes", c.most_common())

mode = sys.argv[1] if len(sys.argv) > 1 else "suffix"
if mode == "suffix":
    texts = [" ".join(suffix_split(cat1))] + [" ".join(suffix_split(w)) for w in DIA2]
elif mode == "pairs":
    texts = [" ".join(cat1[i:i + 2] for i in range(0, len(cat1), 2))]
elif mode == "digits":
    texts = [" ".join(cat1)] + [" ".join(w) for w in DIA2]
best = F.solve(texts, language="french", passes=8, steps=600_000, digits="numbers",
               homophonic=(mode == "pairs"))
for fit, key, plains, alphabet in best[:4]:
    print(round(fit, 1), F.key_table(alphabet, key))
    print("   ", plains)
