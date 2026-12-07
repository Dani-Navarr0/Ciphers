"""Own simple-substitution annealer (C n-gram scoring via CCT) with fixed cribs.
Symbols: the letters of the six ads (digits and ; ? dropped as nulls unless --digits / --punct).
usage: python ann.py restarts iters [sym=PLAIN ...] [--digits] [--punct] [--lang english]"""
import sys, math, random, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
import ngram_scoring as ng
from tele import NEW

args = sys.argv[1:]
R = int(args[0]); ITERS = int(args[1])
fixed = {}
lang = "french"
digits = "--digits" in args
punct = "--punct" in args
for a in args[2:]:
    if "=" in a and not a.startswith("--"):
        s, p = a.split("=")
        fixed[s] = p
    if a.startswith("--lang="):
        lang = a.split("=")[1]
M = F.model(lang)
SC = M.scores
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def keep(c):
    return c.isalpha() or (digits and c.isdigit()) or (punct and c in ";?")


SRC = NEW
if "--control" in args:
    SRC = {"a": "6mh2m9609msmg93p5sys6m5s7mg9836", "b": "mh67583686355mgp93p5sys6mh2m9", "c": "83692dgph637bg83omh693p5sys",
           "d": "6mh2m9gd2hr3oo8mgoa9t793p4t25sys", "e": "ym6h2m93y73pt66mg962dgp8365sys", "f": "mghpl92tgbomy93p4i6mh2m995sys",
           "g": "3y3pt693997y839adut76mh2m95sys"}
texts = ["".join(c for c in v if keep(c)) for v in SRC.values()]
if "--segrev" in args:
    import re as _re
    texts = ["".join(seg[::-1] for seg in _re.split(r"[;?]", v)) for v in SRC.values()]
    texts = ["".join(c for c in t if keep(c)) for t in texts]
if "--rev" in args:
    texts = [t[::-1] for t in texts]
syms = sorted(set("".join(texts)))
sidx = {c: i for i, c in enumerate(syms)}
enc = [bytes(sidx[c] for c in t) for t in texts]
nsym = len(syms)


def total(key):
    tr = bytes(key) + bytes(256 - len(key))
    s = 0
    for e in enc:
        s += ng.ngram_total(e.translate(tr), SC, 5)
    return s


def run(seed):
    rnd = random.Random(seed)
    # injective key over 26 letters (if nsym <= 26), else allow repeats
    letters = list(range(26))
    rnd.shuffle(letters)
    key = letters[:nsym] if nsym <= 26 else [rnd.randrange(26) for _ in syms]
    fixed_idx = {}
    for s, p in fixed.items():
        if s in sidx:
            fixed_idx[sidx[s]] = AZ.index(p)
    # place fixed letters, swapping out conflicts
    for i, p in fixed_idx.items():
        if p in key:
            j = key.index(p)
            key[j] = key[i]
        key[i] = p
    free = [i for i in range(nsym) if i not in fixed_idx]
    cur = total(key)
    best = (cur, key[:])
    T0, T1 = 400.0, 5.0
    for it in range(ITERS):
        T = T0 * (T1 / T0) ** (it / ITERS)
        i = rnd.choice(free)
        old = key[i]
        if rnd.random() < 0.5:
            j = rnd.choice(free)
            if j == i:
                continue
            key[i], key[j] = key[j], key[i]
            new = total(key)
            if new >= cur or rnd.random() < math.exp((new - cur) / T):
                cur = new
            else:
                key[i], key[j] = key[j], key[i]
        else:
            used = set(key)
            unused = [l for l in range(26) if l not in used]
            if not unused:
                continue
            key[i] = rnd.choice(unused)
            new = total(key)
            if new >= cur or rnd.random() < math.exp((new - cur) / T):
                cur = new
            else:
                key[i] = old
        if cur > best[0]:
            best = (cur, key[:])
    return best


if __name__ == "__main__":
    t0 = time.time()
    res = []
    for r in range(R):
        sc, key = run(r * 7919 + 13)
        n = sum(len(e) - 4 for e in enc)
        res.append((sc / n, key))
    res.sort(key=lambda x: -x[0])
    for sc, key in res[:5]:
        print(round(sc, 1), " ".join(f"{s}={AZ[k]}" for s, k in zip(syms, key)))
        for e in enc:
            print("    ", "".join(AZ[key[b]] for b in e))
    print("time", round(time.time() - t0, 1))
