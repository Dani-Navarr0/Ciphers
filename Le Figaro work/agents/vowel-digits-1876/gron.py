"""Periodic shifts (Gronsfeld / Vigenere) with ALL key tuples of length L over shifts 0..25, digits = wildcards
(consistent per token), letters decrypted plain = c - s (or s - c). Key restarts per word; digits do or do not
advance the key. Lists, per family, keys under which the most enciphered letters fall in dictionary words."""
import itertools
import sys
from collections import defaultdict
from common import FAM, load_words

W = load_words()
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
bylen = defaultdict(list)
for w in W:
    bylen[len(w)].append(w)
fam = sys.argv[1]
L = int(sys.argv[2])
toks = [t.replace(".", "") for t in FAM[fam] if len(t.replace(".", "")) >= 4]
res = []
for key in itertools.product(range(26), repeat=L):
    for mode in ("vig", "beau"):
        for adv in (0, 1):
            tot = 0
            found = []
            for t in toks:
                s = []
                i = 0
                for c in t:
                    if c.isdigit():
                        s.append(c)
                        i += adv
                        continue
                    x = A.index(c.upper())
                    k = key[i % L]
                    s.append(A[(x - k) % 26] if mode == "vig" else A[(k - x) % 26])
                    i += 1
                hit = None
                for w in bylen[len(t)]:
                    dm = {}
                    ok = True
                    for c, y in zip(s, w):
                        if c.isdigit():
                            if dm.setdefault(c, y) != y:
                                ok = False
                                break
                        elif c != y:
                            ok = False
                            break
                    if ok:
                        hit = w
                        break
                if hit:
                    tot += len(t)
                    found.append(f"{t}={hit}")
            res.append((tot, "".join(A[k] for k in key), mode, adv, " ".join(found)))
res.sort(key=lambda r: -r[0])
for r in res[:10]:
    print(r)
