"""Noise level: annealer fitness on shuffled versions of the letters-only new ads (same lengths, same
symbol counts) vs. the real ones."""
import sys, random, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from tele import NEW

real = ["".join(c for c in v if c.isalpha()) for v in NEW.values()]
allc = list("".join(real))
for seed in range(int(sys.argv[1])):
    rnd = random.Random(seed)
    rnd.shuffle(allc)
    out, i = [], 0
    for r in real:
        out.append(" ".join(allc[i:i + len(r)]))
        i += len(r)
    best = F.solve(out, language="french", homophonic=False, passes=6, steps=1_500_000, seed=seed)
    print("shuffle", seed, round(best[0][0], 1), best[0][2][:2])
    sys.stdout.flush()
