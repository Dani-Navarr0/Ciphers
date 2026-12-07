"""Bijective substitution annealer: symbols (letters + ; ?, digits dropped as nulls) <-> units
(23 letters without K W Y, plus OU and EU) -- the old L. C. 15 unit set. Swap moves only.
usage: python ann3.py restarts iters [sym=UNIT ...] [--keepdigits] [--units=26] [--rev]"""
import sys, math, random, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
import ngram_scoring as ng
from tele import NEW

args = sys.argv[1:]
R = int(args[0]); ITERS = int(args[1])
fixed = {}
for a in args[2:]:
    if "=" in a and not a.startswith("--"):
        s, p = a.split("=", 1)
        fixed[s] = p
SC = F.model("french").scores
units26 = "--units=26" in args
UNITS = (list("ABCDEFGHIJKLMNOPQRSTUVWXYZ") if units26 else list("ABCDEFGHIJLMNOPQRSTUVXZ") + ["OU", "EU"])
texts = ["".join(c for c in v if c.isalpha() or c in ";?" or ("--keepdigits" in args and c.isdigit()))
         for v in NEW.values()]
if "--rev" in args:
    texts = [t[::-1] for t in texts]
syms = sorted(set("".join(texts)))
while len(UNITS) < len(syms):
    UNITS.append("E")  # pad (homophone of E) if more symbols than units
sidx = {c: i for i, c in enumerate(syms)}
enc = [[sidx[c] for c in t] for t in texts]
UC = [ng.text_to_codes(u) for u in UNITS]
nlet = sum(len(t) for t in texts)


def score(key):
    s = 0
    for e in enc:
        s += ng.ngram_total(b"".join(UC[key[x]] for x in e), SC, 5)
    return s


def run(seed):
    rnd = random.Random(seed)
    # key[s] = unit index; units are a pool, symbols take distinct units
    pool = list(range(len(UNITS)))
    rnd.shuffle(pool)
    fx = {sidx[s]: UNITS.index(u) for s, u in fixed.items() if s in sidx}
    for i, u in fx.items():
        if u in pool:
            pool.remove(u)
        pool.insert(i, u)
    # ensure fixed at positions
    key = pool[:]  # key over len(UNITS) slots; first len(syms) are symbol slots, rest spare units
    for i, u in fx.items():
        j = key.index(u)
        key[i], key[j] = key[j], key[i]
    free = [i for i in range(len(key)) if i not in fx]
    symfree = [i for i in free if i < len(syms)]
    cur = score(key)
    best = (cur, key[:])
    T0, T1 = 250.0, 3.0
    for it in range(ITERS):
        T = T0 * (T1 / T0) ** (it / ITERS)
        i = rnd.choice(symfree)
        j = rnd.choice(free)
        if i == j:
            continue
        key[i], key[j] = key[j], key[i]
        new = score(key)
        if new >= cur or rnd.random() < math.exp((new - cur) / T):
            cur = new
            if cur > best[0]:
                best = (cur, key[:])
        else:
            key[i], key[j] = key[j], key[i]
    return best


t0 = time.time()
res = [run(r * 104729 + 11) for r in range(R)]
res.sort(key=lambda x: -x[0])
for sc, key in res[:4]:
    print(round(sc / nlet, 1), " ".join(f"{s}={UNITS[key[i]]}" for i, s in enumerate(syms)))
    for e in enc:
        print("    ", "".join(UNITS[key[b]] for b in e))
print("time", round(time.time() - t0, 1))
