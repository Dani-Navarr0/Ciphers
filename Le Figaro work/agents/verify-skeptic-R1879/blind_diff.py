import sys
sys.argv = ["x"]
exec(open("stats_test.py", encoding="utf-8").read().split("# (b) rival keys")[0])
import random
syms = sorted({s for w in allwords for s in w})
rng = random.Random(7)
labels = rng.sample(F.ALPHA, len(syms))
lab = dict(zip(syms, labels)); inv = {v: k for k, v in lab.items()}
refs = list(ads)
texts = [" ".join("".join(lab[s] for s in w) for w in ads[r]) for r in refs]
best = F.solve(texts, language="french", passes=3, steps=600_000, letters_only=True, seed=11)
fit, key, plains, alphabet = best[0]
for i, sym in enumerate(alphabet):
    s = inv.get(sym)
    print(s, CLAIM.get(s, "(clear)"), "->", F.ALPHA[key[i]], "" if CLAIM.get(s) == F.ALPHA[key[i]] else "  <-- differs")
print([round(b[0],1) for b in best])
