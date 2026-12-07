"""For each simple letter rule (Caesar/Atbash on 26 or 25 letters), map cipher letters, leave digits as
consistent wildcards per word, and count cipher words having a dictionary match."""
import re, sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\P5P5")
from pat import rank
TOP = 60000
D = {}
for w in rank:
    if rank[w] < TOP:
        D.setdefault(len(w), []).append(w)
T = ["P5p5 1f6o3 v5pl4fa g8l1 eg81z3g3 p 85g g1nfi3co5o p7di2 3p3v g7u3 g1p3go 6i5p5a f8v2g53 fgo1l3ov 1l2 p1u1o53o",
     "P5p5 i3ov5 beo g1p3go gei7cao 1ge1 v5 p fez g8l1pu1 3v5ps51 cie 1 f2 pv2g53 1l2 p1u1o53o p3v g7u3 8s p3go"]
words = sorted(set(w for t in T for w in t.lower().split()))
A26 = "abcdefghijklmnopqrstuvwxyz"
A25 = "abcdefghijklmnopqrstuvxyz"

def rules():
    for name, A in (("26", A26), ("25", A25)):
        n = len(A)
        for k in range(n):
            yield f"caesar{name}-{k}", {c: A[(A.index(c) - k) % n] for c in A}
            yield f"atbash{name}-{k}", {c: A[(k - A.index(c)) % n] for c in A}

def count(m):
    hits = []
    for w in words:
        if any(c.isalpha() and c not in m for c in w):
            continue
        # digits: same digit -> same letter (backrefs), different digits -> any letters
        rx, grp = "", {}
        for c in w:
            if c.isdigit():
                if c in grp:
                    rx += "\\%d" % grp[c]
                else:
                    grp[c] = len(grp) + 1
                    rx += "([A-Z])"
            else:
                rx += m[c].upper()
        r = re.compile("^" + rx + "$")
        ms = [x for x in D.get(len(w), []) if r.match(x)]
        if ms:
            hits.append((w, ms[:3]))
    return hits

res = []
for name, m in rules():
    h = count(m)
    res.append((len(h), name, h))
res.sort(key=lambda r: -r[0])
for n, name, h in res[:12]:
    print(n, "/", len(words), name, h[:12])
