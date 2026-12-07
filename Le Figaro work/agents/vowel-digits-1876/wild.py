"""Letters shifted by k (or reversed alphabet + k), digits = unknown letters (consistent per family).
For each k, list tokens that match dictionary words, with the digit assignments they need."""
import re
import sys
from collections import defaultdict
from common import FAM, load_words

W = load_words()
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
bylen = defaultdict(list)
for w in W:
    bylen[len(w)].append(w)


def maps():
    for k in range(26):
        yield f"shift{k}", {c.lower(): A[(i + k) % 26] for i, c in enumerate(A)}
    for k in range(26):
        yield f"rev{k}", {c.lower(): A[(k - i) % 26] for i, c in enumerate(A)}


fams = sys.argv[1].split(",")
toks = [t.replace(".", "") for f in fams for t in FAM[f]]
for name, m in maps():
    total = 0
    found = []
    for t in toks:
        if len(t) < 3:
            continue
        s = [m[c.lower()] if c.isalpha() else c for c in t]
        hits = []
        for w in bylen[len(t)]:
            dm = {}
            ok = True
            for c, x in zip(s, w):
                if c.isdigit():
                    if dm.setdefault(c, x) != x:
                        ok = False
                        break
                elif c != x:
                    ok = False
                    break
            if ok:
                hits.append(w)
        if hits:
            total += len(t)
            found.append(f"{t}={'/'.join(hits[:4])}")
    if total >= 8:
        print(name, total, "; ".join(found))
