"""Homophonic annealer with digraph units (OU, EU) and fixed cribs, 5-gram French scoring (CCT C scorer).
usage: python ann2.py restarts iters [sym=UNIT ...] [--nodigits] [--nopunct] [--homo=PEN] [--rev]
Each symbol maps to one unit (A-Z, OU, EU); a unit used by k symbols costs PEN*(k-1)."""
import sys, math, random, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
import ngram_scoring as ng
from tele import NEW

args = sys.argv[1:]
R = int(args[0]); ITERS = int(args[1])
fixed = {}
PEN = 40.0
for a in args[2:]:
    if a.startswith("--homo="):
        PEN = float(a.split("=")[1])
    elif "=" in a and not a.startswith("--"):
        s, p = a.split("=", 1)
        fixed[s] = p
M = F.model("french")
SC = M.scores
UNITS = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ") + ["OU", "EU"]
nodig = "--nodigits" in args
nopunct = "--nopunct" in args


def keep(c):
    if c.isdigit():
        return not nodig
    if c in ";?":
        return not nopunct
    return True


texts = ["".join(c for c in v if keep(c)) for v in NEW.values()]
if "--rev" in args:
    texts = [t[::-1] for t in texts]
syms = sorted(set("".join(texts)))
sidx = {c: i for i, c in enumerate(syms)}
enc = [[sidx[c] for c in t] for t in texts]
occ = [[k for k, e in enumerate(enc) if i in e] for i in range(len(syms))]
UC = [ng.text_to_codes(u) for u in UNITS]


def ad_score(e, key):
    codes = b"".join(UC[key[s]] for s in e)
    return ng.ngram_total(codes, SC, 5)


def homo_cost(key):
    cnt = {}
    for k in key:
        cnt[k] = cnt.get(k, 0) + 1
    return PEN * sum(v - 1 for v in cnt.values())


def run(seed):
    rnd = random.Random(seed)
    key = [rnd.randrange(26) for _ in syms]
    fx = {sidx[s]: UNITS.index(p) for s, p in fixed.items() if s in sidx}
    for i, u in fx.items():
        key[i] = u
    free = [i for i in range(len(syms)) if i not in fx]
    part = [ad_score(e, key) for e in enc]
    cur = sum(part) - homo_cost(key)
    best = (cur, key[:])
    T0, T1 = 300.0, 4.0
    for it in range(ITERS):
        T = T0 * (T1 / T0) ** (it / ITERS)
        i = rnd.choice(free)
        old = key[i]
        if rnd.random() < 0.4:
            j = rnd.choice(free)
            key[i], key[j] = key[j], key[i]
            ch = set(occ[i]) | set(occ[j])
        else:
            j = None
            key[i] = rnd.randrange(26)
            ch = occ[i]
        newp = {k: ad_score(enc[k], key) for k in ch}
        new = sum(newp.get(k, part[k]) for k in range(len(enc))) - homo_cost(key)
        if new >= cur or rnd.random() < math.exp((new - cur) / T):
            cur = new
            for k, v in newp.items():
                part[k] = v
            if cur > best[0]:
                best = (cur, key[:])
        else:
            if j is None:
                key[i] = old
            else:
                key[i], key[j] = key[j], key[i]
    return best


t0 = time.time()
res = [run(r * 7717 + 3) for r in range(R)]
res.sort(key=lambda x: -x[0])
for sc, key in res[:4]:
    print(round(sc, 1), " ".join(f"{s}={UNITS[k]}" for s, k in zip(syms, key)))
    for e in enc:
        print("    ", "".join(UNITS[key[b]] for b in e))
print("time", round(time.time() - t0, 1))
