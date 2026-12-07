"""Vowels written either in clear or as digits (digits -> vowels, consistent per family); consonants shifted by k
(full alphabet) or reversed alphabet + k. A cipher vowel letter may be a clear vowel or a shifted consonant.
Count dictionary matches per k."""
import re
import sys
from collections import defaultdict
from common import FAM, load_words

W = load_words()
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
V = "AEIOU"
bylen = defaultdict(list)
for w in W:
    bylen[len(w)].append(w)
fam = sys.argv[1]
toks = [t.replace(".", "") for t in FAM[fam] if len(t.replace(".", "")) >= 3]
for kind in ("shift", "rev"):
    for k in range(26):
        tot = 0
        found = []
        for t in toks:
            opts = []
            for c in t:
                if c.isdigit():
                    opts.append(None)
                else:
                    x = A.index(c.upper())
                    p = A[(x - k) % 26] if kind == "shift" else A[(k - x) % 26]
                    s = {p}
                    if c.upper() in V:
                        s.add(c.upper())
                    opts.append(s)
            hits = []
            for w in bylen[len(t)]:
                dm = {}
                ok = True
                for c, o, y in zip(t, opts, w):
                    if o is None:
                        if y not in V or dm.setdefault(c, y) != y:
                            ok = False
                            break
                    elif y not in o:
                        ok = False
                        break
                if ok:
                    hits.append(w)
            if hits:
                tot += len(t)
                found.append(f"{t}={'/'.join(hits[:3])}")
        if tot >= 10:
            print(kind, k, tot, "; ".join(found))
