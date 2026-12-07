"""Try the two keys found here on every digit-rich ad of the corpus (to find other ads of the families)."""
import re, sys, functools
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from decode_mdg import KEY as MDGKEY
from freq import suffix_split

A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
GAND = {i + 7: ch for i, ch in enumerate(A25)}  # A=7 ... Z=31


def gand_word(w):
    @functools.lru_cache(None)
    def go(i):
        if i == len(w):
            return ""
        best = None
        for L in (1, 2):
            if i + L <= len(w) and w[i] != "0":
                n = int(w[i:i + L])
                if n in GAND:
                    r = go(i + L)
                    if r is not None:
                        cand = GAND[n] + r
                        if best is None or F.score(cand) > F.score(best):
                            best = cand
        return best
    return go(0)


out = []
for ad in F.corpus():
    digits = re.findall(r"\d+", ad["ct"])
    nd = sum(len(d) for d in digits)
    if nd < 10:
        continue
    cat = "".join(digits)
    m = "".join(MDGKEY.get(s, "?") for s in suffix_split(cat.lstrip("0")))
    g = [gand_word(d) for d in digits]
    okd = sum(len(d) for d, x in zip(digits, g) if x)
    gs = "".join(x for x in g if x) if okd >= 0.7 * nd else None
    sm = F.score(m) if "?" not in m else -1
    sg = max(F.score(gs, "french"), F.score(gs, "english")) if gs else -1
    out.append((max(sm, sg), ad["ref"], round(sm), m[:60], round(sg), (gs or "")[:60]))
out.sort(key=lambda r: -r[0])
out.sort(key=lambda r: -r[4])
for r in out[:15]:
    print(r)
print()
out.sort(key=lambda r: -r[0])
for r in out[:0]:
    print(r)
