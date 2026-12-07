"""Caesar / reversed-alphabet (Atbash with offset) on reduced alphabets (A-Z minus up to 2 letters).
python redalpha.py "text" [top]"""
import sys, itertools, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
import ngram_scoring as ng

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
text = F.strip_accents(sys.argv[1]).upper()
top = int(sys.argv[2]) if len(sys.argv) > 2 else 15
letters = [c for c in text if c.isalpha()]
m = F.model("french")
sc = m.scores
res = []
for k in range(0, 3):
    for drop in itertools.combinations(A26, k):
        A = "".join(c for c in A26 if c not in drop)
        if any(c not in A for c in letters):
            continue
        n = len(A)
        pos = [A.index(c) for c in letters]
        for b in range(n):
            for sign in (1, -1):
                p = [A26.index(A[(sign * x + b) % n]) for x in pos]
                s = ng.ngram_total(bytes(p), sc, 5) / max(1, len(p) - 4)
                res.append((s, "".join(drop), sign, b, p))
        res.sort(key=lambda r: -r[0])
        del res[300:]
for s, d, sign, b, p in res[:top]:
    # rebuild with spaces
    it = iter(p)
    out = "".join(A26[next(it)] if c.isalpha() else c for c in text)
    print(f"{s:6.1f} drop={d or '-':3s} {'caesar' if sign == 1 else 'atbash'} b={b:2d} {out[:120]}")
