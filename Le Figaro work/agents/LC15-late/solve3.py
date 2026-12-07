"""Letters-only (digits and ; ? dropped as nulls): simple substitution annealing, French."""
import sys, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from tele import NEW

keep_punct = "punct" in sys.argv
texts = []
for v in NEW.values():
    s = "".join(c for c in v if c.isalpha() or (keep_punct and c in ";?"))
    s = s.replace(";", "F").replace("?", "J")
    texts.append(" ".join(s))
passes = int(sys.argv[1]); steps = int(sys.argv[2])
homo = "homo" in sys.argv
t0 = time.time()
best = F.solve(texts, language="french", homophonic=homo, passes=passes, steps=steps, seed=int(time.time()) % 997)
for fit, key, plains, alphabet in best[:6]:
    print(round(fit, 1), F.key_table(alphabet, key).replace("\n", " | "))
    for p in plains:
        print("   ", p)
print("time", round(time.time() - t0, 1))
