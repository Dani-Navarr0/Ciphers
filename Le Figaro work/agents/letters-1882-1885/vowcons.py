"""Hypothesis: some cipher letters are vowels (any assignment), the other letters are consonants shifted by k
(26 or 25 letters). Count dictionary words. python vowcons.py "text" "sdcq" """
import sys, re, itertools
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from wsolve import load_dict

D = load_dict("french", 80000)
text = F.strip_accents(sys.argv[1]).upper()
vsyms = sys.argv[2].upper()
words = re.findall(r"[A-Z]+", text)
res = []
for A in ("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "ABCDEFGHIJKLMNOPQRSTUVXYZ"):
    n = len(A)
    for k in range(n):
        for vs in itertools.permutations("AEIOUY", len(vsyms)):
            m = dict(zip(vsyms, vs))
            out = []
            for w in words:
                o = "".join(m[c] if c in m else (A[(A.index(c) - k) % n] if c in A else "?") for c in w)
                out.append(o)
            sc = sum(len(o) ** 2 for o in out if o in D)
            res.append((sc, n, k, "".join(vs), " ".join(out)))
res.sort(key=lambda r: -r[0])
for r in res[:10]:
    print(r)
