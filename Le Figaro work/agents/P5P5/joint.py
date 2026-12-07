"""Joint word-pattern search: find plaintext assignments consistent with several cipher words under one
simple substitution (dictionary words only)."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\P5P5")
from pat import rank, pattern

TOP = int(sys.argv[1]) if len(sys.argv) > 1 else 30000
cws = sys.argv[2].split(",")
rev = len(sys.argv) > 3 and sys.argv[3] == "rev"
if rev:
    cws = [w[::-1] for w in cws]
cand = {}
for cw in cws:
    p = pattern(cw)
    cand[cw] = [w for w in rank if rank[w] < TOP and len(w) == len(cw) and pattern(w) == p]
    print(cw, len(cand[cw]), file=sys.stderr)
order = sorted(cws, key=lambda c: len(cand[c]))
res = []

def rec(i, m, inv, chosen):
    if i == len(order):
        res.append((sum(rank[w] for w in chosen), list(chosen)))
        return
    cw = order[i]
    for w in cand[cw]:
        ok = True
        m2, inv2 = dict(m), dict(inv)
        for c, p in zip(cw, w):
            if m2.get(c, p) != p or inv2.get(p, c) != c:
                ok = False
                break
            m2[c] = p
            inv2[p] = c
        if ok:
            chosen.append(w)
            rec(i + 1, m2, inv2, chosen)
            chosen.pop()

rec(0, {}, {}, [])
res.sort()
print(len(res))
for s, ch in res[:40]:
    print(s, dict(zip(order, ch)))
