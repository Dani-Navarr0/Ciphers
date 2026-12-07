"""Given a partial key (cipher=plain pairs), list dictionary words compatible with each token.
python seeded.py "l=A,e=E,g=R,p=N,B=C" [--case] TOKEN ...  (simple substitution, one-to-one)"""
import sys
from common import load_words

W = load_words()
case = "--case" in sys.argv
pairs = sys.argv[1]
m = {}
for p in pairs.split(","):
    if p:
        c, x = p.split("=")
        m[c if case else c.lower()] = x
inv = {v: k for k, v in m.items()}
for tok in [a for a in sys.argv[2:] if not a.startswith("--")]:
    t = tok if case else tok.lower()
    hits = []
    for w in W:
        if len(w) != len(t):
            continue
        mm = dict(m)
        ii = dict(inv)
        ok = True
        for c, x in zip(t, w):
            if c in mm:
                if mm[c] != x:
                    ok = False
                    break
            else:
                if x in ii and ii[x] != c:
                    ok = False
                    break
                mm[c] = x
                ii[x] = c
        if ok:
            hits.append(w)
    print(tok, len(hits), " ".join(hits[:60]))
