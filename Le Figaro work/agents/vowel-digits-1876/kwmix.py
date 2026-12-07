"""Keyword-mixed alphabets for the LETTERS (digits = wildcards, consistent within a token; optional vowel-only).
For every keyword in the French+English word lists (len >= 4): mixed = unique letters of keyword + the rest of the
alphabet (from A, or continuing after the last keyword letter). Two directions:
  enc1: plain A..Z -> cipher mixed ; enc2: plain mixed -> cipher A..Z.
Score = letters of long tokens decoding to dictionary words. python kwmix.py FAM [--vowels]"""
import sys
from collections import defaultdict
from common import FAM, load_words

W = load_words()
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
fam = sys.argv[1]
vow = "--vowels" in sys.argv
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
            if (vow and w[i] not in "AEIOUY") or dm.setdefault(t[i], w[i]) != w[i]:
                ok = False
                break
        if ok:
            d["".join("?" if i in mask else w[i] for i in range(len(w)))].append(w)
    index[t] = d


def mixed(kw, cont):
    u = []
    for c in kw:
        if c not in u:
            u.append(c)
    if cont:
        start = A.index(u[-1])
        rest = [A[(start + i) % 26] for i in range(1, 27)]
    else:
        rest = list(A)
    for c in rest:
        if c not in u:
            u.append(c)
    return "".join(u)


res = []
kws = sorted(w for w in W if len(w) >= 4)
for kw in kws:
    for cont in (0, 1):
        mx = mixed(kw, cont)
        for direction in (1, 2):
            if direction == 1:
                dec = {mx[i]: A[i] for i in range(26)}
            else:
                dec = {A[i]: mx[i] for i in range(26)}
            tot = 0
            found = []
            for t in toks:
                s = "".join("?" if c.isdigit() else dec[c.upper()] for c in t)
                h = index[t].get(s)
                if h:
                    tot += len(t)
                    found.append(f"{t}={h[0]}")
            if tot >= 10:
                res.append((tot, kw, cont, direction, " ".join(found)))
res.sort(key=lambda r: -r[0])
for r in res[:15]:
    print(r)
print("keywords tested", len(kws))
