"""DIA ads: test letter = alphabet[(n + k) mod L] (forward/backward), n = 1-2 digit numbers,
best segmentation per printed word (all segmentations enumerated), and also fixed pairs."""
import re, sys, functools
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

WORDS = ["811634951", "0181633", "821452390384", "531847019", "8090", "1638137096473464",
         "035454197480370", "824811", "64805273811"]
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"


def segs(w):
    @functools.lru_cache(None)
    def go(i):
        if i == len(w):
            return [[]]
        out = []
        for L in (1, 2):
            if i + L <= len(w):
                for r in go(i + L):
                    out.append([int(w[i:i + L])] + r)
        return out
    return go(0)


WORDS = [w[::-1] for w in WORDS] if "rev" in sys.argv else WORDS
WORDS = ["5318470198090" if w == "531847019" else w for w in WORDS if w != "8090"]
SEGS = {w: segs(w) for w in WORDS}
res = []
for alpha in (A25, A26):
    L = len(alpha)
    for back in (False, True):
        for k in range(L):
            f = (lambda n: alpha[(-n + k) % L]) if back else (lambda n: alpha[(n + k) % L])
            tot = 0
            out = []
            for w in WORDS:
                best = max(("".join(f(n) for n in s) for s in SEGS[w]), key=lambda p: F.score(p))
                tot += F.score(best) * len(best)
                out.append(best)
            # fixed pairs on the concatenation of DIA1
            res.append((tot, L, back, k, " ".join(out)))
res.sort(key=lambda r: -r[0])
for r in res[:10]:
    print(round(r[0]), r[1:])
