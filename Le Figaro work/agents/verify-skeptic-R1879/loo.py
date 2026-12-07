"""Leave-one-out: key solved blind from the other 18 ads, applied to the held-out ad."""
import sys, time
exec(open("stats_test.py", encoding="utf-8").read().split("# (b) rival keys")[0])
import random
syms = sorted({s for w in allwords for s in w})
rng = random.Random(7)
labels = rng.sample(F.ALPHA, len(syms))
lab = dict(zip(syms, labels)); inv = {v: k for k, v in lab.items()}
refs = list(ads)
t0 = time.time()
for held in refs:
    train = [r for r in refs if r != held]
    texts = [" ".join("".join(lab[s] for s in w) for w in ads[r]) for r in train]
    best = F.solve(texts, language="french", passes=2, steps=400_000, letters_only=True, seed=3)
    fit, key, plains, alphabet = best[0]
    m = {inv[a]: F.ALPHA[key[i]] for i, a in enumerate(alphabet)}
    out = " ".join("".join(m.get(s, "_") for s in w) for w in ads[held])
    claim = " ".join(dec(w, CLAIM) for w in ads[held])
    print(f"{held:16s} {'SAME ' if out == claim.replace('H','H') else 'DIFF '} {out}")
print("time", round(time.time() - t0, 1))
