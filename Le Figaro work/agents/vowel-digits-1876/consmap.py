"""Cipher letters = positions in the full alphabet; plain consonants = positions in a consonant list.
plain = CONS[(sgn*c + k) mod n] ; digits -> vowels (all permutations). Score: dictionary words."""
import itertools
from common import FAM, load_words

W = load_words()
A = "abcdefghijklmnopqrstuvwxyz"
CL = {"c20": "BCDFGHJKLMNPQRSTVWXZ", "c21": "BCDFGHJKLMNPQRSTVWXYZ"}
for fam in ("24J", "MA", "2S", "bonjour"):
    toks = [t.replace(".", "") for t in FAM[fam]]
    digits = sorted({c for t in toks for c in t if c.isdigit()})
    res = []
    for cname, cons in CL.items():
        n = len(cons)
        for sgn in (1, -1):
            for k in range(n):
                lm = {a: cons[(sgn * i + k) % n] for i, a in enumerate(A)}
                for perm in itertools.permutations("AEIOU", min(5, len(digits))):
                    if len(digits) > 5:
                        break
                    dm = dict(zip(digits, perm))
                    outs = ["".join(dm.get(c, lm.get(c.lower(), "?")) for c in t) for t in toks]
                    sc = sum(len(o) for o in outs if o in W and len(o) > 2)
                    res.append((sc, cname, sgn, k, "".join(perm), " ".join(outs)))
    res.sort(key=lambda r: -r[0])
    for r in res[:4]:
        print(fam, r)
