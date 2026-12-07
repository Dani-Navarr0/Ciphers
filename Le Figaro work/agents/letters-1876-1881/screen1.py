"""Screen enciphered tokens of each ad with Caesar/Atbash/affine on 25/26 letters, plus word reversal."""
from lib import *
from math import gcd

from enc import ENC


def affine_dec(word, a, b, alpha):
    n = len(alpha)
    ainv = pow(a, -1, n)
    out = ""
    for c in word.upper():
        if c in alpha:
            out += alpha[(ainv * (alpha.index(c) - b)) % n]
        else:
            out += "?"
    return out


def evaluate(words):
    s = " ".join(words)
    nw = sum(1 for w in words if F.is_word(w) and len(w) > 1)
    return nw, F.score(s.replace(" ", ""))


for ref, txt in ENC.items():
    ws = txt.split()
    res = []
    for alpha, an in ((A26, 26), (A25, 25)):
        for a in range(1, an):
            if gcd(a, an) != 1:
                continue
            for b in range(an):
                dec = [affine_dec(w, a, b, alpha) for w in ws]
                nw, sc = evaluate(dec)
                res.append((sc, nw, f"affine{an} a={a} b={b}", " ".join(dec)))
                rdec = [d[::-1] for d in dec]
                nw, sc = evaluate(rdec)
                res.append((sc, nw, f"rev-affine{an} a={a} b={b}", " ".join(rdec)))
    res.sort(key=lambda r: -r[0])
    print("==", ref, txt)
    for r in res[:6]:
        print(f"  {r[0]:6.1f} {r[1]:2d} {r[2]:22s} {r[3]}")
    res.sort(key=lambda r: -r[1])
    for r in res[:3]:
        print(f"  W{r[0]:6.1f} {r[1]:2d} {r[2]:22s} {r[3]}")
