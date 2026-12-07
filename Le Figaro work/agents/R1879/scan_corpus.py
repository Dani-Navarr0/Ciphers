"""Decode every corpus ad with the R1879 key; rank by share of digit tokens that decode to dictionary words."""
import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\R1879")
import figlib as F
from decode import dec_token, dec_ad

W = F.words()
rows = []
for a in F.corpus():
    toks = re.findall(r"[0-9h]*[0-9][0-9h]*", a["ct"])
    toks = [t for t in toks if len(t) >= 3]
    if len(toks) < 2:
        continue
    hits = 0
    letters = 0
    for t in toks:
        s, ok = dec_token(t)
        if ok and s.upper() in W and len(s) >= 2:
            hits += 1
    rows.append((hits / len(toks), hits, len(toks), a["ref"], a["ct"][:110]))
rows.sort(reverse=True)
for r in rows[:45]:
    print(f"{r[0]:.2f} {r[1]:2d}/{r[2]:2d} {r[3]:22s} {r[4]}")
