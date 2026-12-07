"""Periodic Vigenere/Beaufort/variant hill-climb with n-gram score, 26 or 25 letters.
python vigsolve.py TEXT lang maxperiod alpha(26|25)"""
import sys, random
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
import ngram_scoring as ng

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
text = F.strip_accents(sys.argv[1]).upper()
lang = sys.argv[2] if len(sys.argv) > 2 else "french"
maxp = int(sys.argv[3]) if len(sys.argv) > 3 else 8
A = A25 if (len(sys.argv) > 4 and sys.argv[4] == "25") else A26
n = len(A)
letters = [A.index(c) for c in text if c in A]
m = F.model(lang)
sc = m.scores


def dec(key, mode):
    out = []
    p = len(key)
    for i, c in enumerate(letters):
        k = key[i % p]
        if mode == 0:
            x = (c - k) % n
        elif mode == 1:
            x = (k - c) % n
        else:
            x = (c + k) % n
        out.append(A26.index(A[x]))
    return out


def score(key, mode):
    return ng.ngram_total(bytes(dec(key, mode)), sc, 5)


res = []
rnd = random.Random(0)
for p in range(1, maxp + 1):
    for mode in range(3):
        best = None
        for r in range(6):
            key = [rnd.randrange(n) for _ in range(p)]
            s = score(key, mode)
            improved = True
            while improved:
                improved = False
                for i in range(p):
                    for k in range(n):
                        if k == key[i]:
                            continue
                        k2 = key[:]
                        k2[i] = k
                        s2 = score(k2, mode)
                        if s2 > s:
                            s, key, improved = s2, k2, True
            if best is None or s > best[0]:
                best = (s, key)
        s, key = best
        res.append((s / max(1, len(letters) - 4), p, mode, "".join(A[k] for k in key), "".join(A26[x] for x in dec(key, mode))))
res.sort(key=lambda r: -r[0])
for r in res[:12]:
    print(f"{r[0]:6.1f} p={r[1]} mode={'vig beau var'.split()[r[2]]} key={r[3]} {r[4][:100]}")
