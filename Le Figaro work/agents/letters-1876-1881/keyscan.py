"""Apply a fixed cipher->plain letter key to every ad in the corpus and rank ads by decoded French words.
python keyscan.py "a=S b=P ..." """
import sys, re
from lib import *

key = dict(kv.split("=") for kv in sys.argv[1].split())
key = {k.lower(): v.upper() for k, v in key.items()}
res = []
for ad in F.corpus():
    toks = re.findall(r"[A-Za-z]+", ad["ct"])
    toks = [t for t in toks if len(t) >= 2]
    if not toks:
        continue
    good = 0
    dec = []
    for t in toks:
        d = "".join(key.get(c.lower(), "?") for c in t)
        dec.append(d)
        if "?" not in d and F.is_word(d) and not F.is_word(t):
            good += len(d)
    letters = sum(len(t) for t in toks)
    res.append((good / max(letters, 1), good, ad["ref"], " ".join(dec)[:150]))
res.sort(key=lambda r: -r[0])
for r in res[:20]:
    print(f"{r[0]:.2f} {r[1]:3d} {r[2]:20s} {r[3]}")
