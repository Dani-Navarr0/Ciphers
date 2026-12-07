"""For each token of the SALAM / ABM ads: try reversal, Caesar shifts (26 and 25 letters), Atbash,
and report dictionary hits (French+English word set of figlib)."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"


def shift(w, k, alpha):
    out = []
    for c in w:
        if c in alpha:
            out.append(alpha[(alpha.index(c) + k) % len(alpha)])
        else:
            return None
    return "".join(out)


def atbash(w, alpha):
    return "".join(alpha[len(alpha) - 1 - alpha.index(c)] if c in alpha else "?" for c in w)


tokens = sys.argv[1:]
W = F.words()
for t in tokens:
    w = F.strip_accents(t).upper()
    w = "".join(c for c in w if c.isalpha())
    hits = []
    for rev in (False, True):
        ww = w[::-1] if rev else w
        for name, alpha in (("26", A26), ("25", A25)):
            n = len(alpha)
            for k in range(n):
                s = shift(ww, k, alpha)
                if s and s in W:
                    hits.append(f"{'rev ' if rev else ''}C{name}{k:+d}={s}")
            a = atbash(ww, alpha)
            if a in W:
                hits.append(f"{'rev ' if rev else ''}Atbash{name}={a}")
    print(t, "->", ", ".join(sorted(set(hits))) if hits else "-")
