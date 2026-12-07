"""Screen the cluster ads with Caesar/Atbash/affine (26 and 25 letters) and short Vigenere/Beaufort.
Usage: screen.py REF 'cipher words' [maxlen]"""
import sys, re, itertools
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"


def words_of(s):
    return [F.strip_accents(w).upper() for w in re.findall(r"[A-Za-zÀ-ÿ]+", s)]


def mono(words, f):
    return [''.join(f(c) for c in w) for w in words]


def nword(ws):
    return sum(len(w) for w in ws if len(w) > 1 and F.is_word(w))


def show(tag, ws, results):
    txt = "".join(ws)
    sc = F.score(txt)
    results.append((sc, nword(ws), tag, " ".join(ws)))


def run(ct, maxlen=3, top=12):
    ws = words_of(ct)
    res = []
    for alpha in (A26, A25):
        n = len(alpha)
        al = len(alpha)
        for a in range(1, n):
            from math import gcd
            if gcd(a, n) != 1:
                continue
            for b in range(n):
                def f(c, a=a, b=b):
                    if c not in alpha:
                        return c.lower()
                    return alpha[(a * alpha.index(c) + b) % n]
                show(f"affine{n} a={a} b={b}", mono(ws, f), res)
        # Vigenere / Beaufort with continuous key over letters
        for L in range(2, maxlen + 1):
            for key in itertools.product(range(n), repeat=L):
                for mode in ("vig", "beau"):
                    out = []
                    i = 0
                    for w in ws:
                        o = ""
                        for c in w:
                            if c in alpha:
                                k = key[i % L]
                                x = alpha.index(c)
                                o += alpha[(x - k) % n] if mode == "vig" else alpha[(k - x) % n]
                                i += 1
                            else:
                                o += c.lower()
                        out.append(o)
                    show(f"{mode}{n} key={''.join(alpha[k] for k in key)}", out, res)
    res.sort(key=lambda r: -r[0])
    for r in res[:top]:
        print(f"{r[0]:6.1f} {r[1]:3d} {r[2]:22s} {r[3]}")


if __name__ == "__main__":
    run(sys.argv[2], int(sys.argv[3]) if len(sys.argv) > 3 else 2)
