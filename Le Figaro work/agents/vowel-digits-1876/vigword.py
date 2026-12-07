"""Vigenere/Beaufort with key restarting at each enciphered word (or running through the ad), key length 1-4,
digits = wildcards that must be vowels (and consistent across the family) - or free letters with --free.
Score = letters of tokens that decode to dictionary words. Fast: masked-word lookup."""
import itertools
import sys
from collections import defaultdict
from common import FAM, load_words

W = load_words()
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
fam = sys.argv[1]
L = int(sys.argv[2])
free = "--free" in sys.argv
digit_adv = "--adv" in sys.argv
toks = [t.replace(".", "") for t in FAM[fam] if len(t.replace(".", "")) >= 4]
index = {}
for t in toks:
    mask = [i for i, c in enumerate(t) if c.isdigit()]
    d = defaultdict(list)
    for w in W:
        if len(w) != len(t):
            continue
        dm = {}
        ok = True
        for i in mask:
            c = t[i]
            if (not free and w[i] not in "AEIOUY") or dm.setdefault(c, w[i]) != w[i]:
                ok = False
                break
        if ok:
            d["".join("?" if i in mask else w[i] for i in range(len(w)))].append(w)
    index[t] = d
res = []
for key in itertools.product(range(26), repeat=L):
    for kind in (0, 1):
        tot = 0
        found = []
        for t in toks:
            s = []
            i = 0
            for c in t:
                if c.isdigit():
                    s.append("?")
                    i += digit_adv
                    continue
                x = A.index(c.upper())
                k = key[i % L]
                s.append(A[(x - k) % 26] if kind == 0 else A[(k - x) % 26])
                i += 1
            hits = index[t].get("".join(s))
            if hits:
                tot += len(t)
                found.append(f"{t}={'/'.join(hits[:3])}")
        if tot:
            res.append((tot, "".join(A[k] for k in key), "vig" if kind == 0 else "beau", " ".join(found)))
res.sort(key=lambda r: -r[0])
for r in res[:12]:
    print(r)
