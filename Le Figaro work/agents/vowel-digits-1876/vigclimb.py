"""Coordinate-ascent search for a periodic key (length 1-7) on the LETTERS of the enciphered tokens,
digits fixed to vowels A1 E2 I3 O4 U5 (do not advance the key unless --adv). Key restarts per word (--word)
or per ad. Score = French 5-gram mean of each ad's plaintext (figlib.score)."""
import random
import sys
from common import F
from vig import ADS

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
V = {"1": "A", "2": "E", "3": "I", "4": "O", "5": "U"}
fam = sys.argv[1]
per_word = "--word" in sys.argv
adv = "--adv" in sys.argv
ads = ADS[fam]


def dec(key, kind):
    out = []
    for ad in ads:
        i = 0
        s = []
        for w in ad:
            if per_word:
                i = 0
            for c in w:
                if c.isdigit():
                    s.append(V[c])
                    i += adv
                    continue
                x = A.index(c.upper())
                k = key[i % len(key)]
                s.append(A[(x - k) % 26] if kind == 0 else A[(k - x) % 26] if kind == 1 else A[(x + k) % 26])
                i += 1
        out.append("".join(s))
    return out


def sc(key, kind):
    return sum(F.score(p) * len(p) for p in dec(key, kind)) / sum(len(p) for p in dec(key, kind))


rng = random.Random(1)
best_all = []
for L in range(1, 8):
    for kind in (0, 1):
        best = (-1, None)
        for r in range(15):
            key = [rng.randrange(26) for _ in range(L)]
            cur = sc(key, kind)
            improved = True
            while improved:
                improved = False
                for p in range(L):
                    for v in range(26):
                        if v == key[p]:
                            continue
                        k2 = key[:]
                        k2[p] = v
                        s2 = sc(k2, kind)
                        if s2 > cur:
                            cur, key, improved = s2, k2, True
            if cur > best[0]:
                best = (cur, key[:])
        best_all.append((best[0], L, kind, "".join(A[k] for k in best[1]), " | ".join(dec(best[1], kind))))
best_all.sort(key=lambda r: -r[0])
for r in best_all[:10]:
    print(round(r[0], 1), r[1:])
