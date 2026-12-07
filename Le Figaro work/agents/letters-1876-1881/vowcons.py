"""Vowels shifted within the vowel cycle and consonants within the consonant cycle (and reversed variants)."""
import sys
from lib import *
from enc import ENC

VOW = ["AEIOU", "AEIOUY"]
ALL = A26


def make(vset, vs, cs, alpha=A26, vrev=False, crev=False):
    cons = "".join(c for c in alpha if c not in vset)
    m = {}
    for i, c in enumerate(vset):
        j = (len(vset) - 1 - i if vrev else i)
        m[c] = vset[(j + vs) % len(vset)]
    for i, c in enumerate(cons):
        j = (len(cons) - 1 - i if crev else i)
        m[c] = cons[(j + cs) % len(cons)]
    return m


refs = sys.argv[1:] or list(ENC)
for ref in refs:
    words = ENC[ref].upper().split()
    res = []
    for vset in VOW:
        for alpha in (A26, A25):
            cons_n = len([c for c in alpha if c not in vset])
            for vrev in (False, True):
                for crev in (False, True):
                    for vs in range(len(vset)):
                        for cs in range(cons_n):
                            m = make(vset, vs, cs, alpha, vrev, crev)
                            dec = ["".join(m.get(c, "?") for c in w) for w in words]
                            nw = sum(1 for d in dec if len(d) > 1 and F.is_word(d))
                            sc = F.score("".join(dec))
                            res.append((sc + 10 * nw, nw, sc, f"{vset} vs={vs} cs={cs} {len(alpha)} vrev={vrev} crev={crev}", " ".join(dec)))
    res.sort(key=lambda r: -r[0])
    print("==", ref)
    for r in res[:5]:
        print(f"  {r[1]} {r[2]:5.1f} {r[3]:40s} {r[4]}")
