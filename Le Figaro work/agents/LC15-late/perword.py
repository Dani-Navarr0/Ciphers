"""Hypothesis: Vigenere/Beaufort whose key restarts at every (invisible) word start.
For each key (length 1-3), find the best segmentation of each ad into lexicon tokens where every token is
decrypted with the key from its first letter. Digits and ; ? dropped. Prints best keys."""
import sys, math, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\LC15-late")
import tele as T
from tele import NEW

lex = T.build_lex(True)
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
texts = ["".join(c for c in v if c.isalpha()).upper() for v in NEW.values()]
codes = [[AZ.index(c) for c in t] for t in texts]
MAXL = 8
mode = sys.argv[1] if len(sys.argv) > 1 else "vig"
KL = int(sys.argv[2]) if len(sys.argv) > 2 else 3


def dec_token(cs, key):
    out = []
    for j, c in enumerate(cs):
        k = key[j % len(key)]
        if mode == "vig":
            out.append(AZ[(c - k) % 26])
        elif mode == "beau":
            out.append(AZ[(k - c) % 26])
        else:
            out.append(AZ[(c + k) % 26])
    return "".join(out)


def best_seg(cs, key):
    n = len(cs)
    best = [0.0] + [-1e18] * n
    for i in range(1, n + 1):
        b = -1e18
        for j in range(max(0, i - MAXL), i):
            v = lex.get(dec_token(cs[j:i], key))
            if v is not None and best[j] + v > b:
                b = best[j] + v
        best[i] = b
    return best[n]


import itertools
t0 = time.time()
res = []
for L in range(1, KL + 1):
    for key in itertools.product(range(26), repeat=L):
        if L > 1 and len(set(key)) == 1:
            continue
        s = sum(best_seg(cs, key) for cs in codes)
        res.append((s, key))
res.sort(reverse=True)
for s, key in res[:15]:
    print(round(s, 1), "".join(AZ[k] for k in key))
print("time", round(time.time() - t0, 1))
