"""Joint crib search, stricter: simple substitution (injective) except that ';' and '?' may share a plain unit.
W1 = tiuik; W2 = tigik? W3 = unpnz; W4 = ontpn;  Each must be a word (or a prefix-abbreviation >= the
whole group) from the French list; units: letters or OU/EU."""
import math, sys
DICT = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\french.txt"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 40000
allow_prefix = "prefix" in sys.argv
words = []
for i, line in enumerate(open(DICT, encoding="utf-8")):
    w = line.strip().upper()
    if w.isalpha():
        words.append((w, i))
    if len(words) >= N:
        break


def unitings(w):
    res = []

    def rec(i, acc):
        if len(acc) > 6:
            return
        if i == len(w):
            res.append(tuple(acc))
            return
        if w[i:i + 2] in ("OU", "EU"):
            rec(i + 2, acc + [w[i:i + 2]])
        rec(i + 1, acc + [w[i]])

    rec(0, [])
    return res


CW = {"W1": "tiuik;", "W2": "tigik?", "W3": "unpnz;", "W4": "ontpn;"}


def fits(c, u):
    m = {}
    inv = {}
    for a, b in zip(c, u):
        if m.setdefault(a, b) != b:
            return None
        if a not in ";?" and inv.setdefault(b, a) != a:
            return None
    return m


cands = {k: {} for k in CW}
for w, r in words:
    forms = set(u for u in unitings(w) if len(u) == 6)
    if allow_prefix:
        for u in unitings(w):
            pass
    for u in forms:
        for k, c in CW.items():
            m = fits(c, u)
            if m is not None:
                cands[k].setdefault(u, r)
for k in cands:
    print(k, len(cands[k]), " ".join("".join(u) for u in list(cands[k])[:70]))


def merge(m, c, u):
    m = dict(m)
    for a, b in zip(c, u):
        if m.setdefault(a, b) != b:
            return None
    inv = {}
    for a, b in m.items():
        if a in ";?":
            continue
        if inv.setdefault(b, a) != a:
            return None
    return m


res = []
L = {k: sorted(v.items(), key=lambda x: x[1]) for k, v in cands.items()}
for u1, r1 in L["W1"]:
    m1 = merge({}, CW["W1"], u1)
    for u2, r2 in L["W2"]:
        m2 = merge(m1, CW["W2"], u2)
        if m2 is None:
            continue
        for u3, r3 in L["W3"]:
            m3 = merge(m2, CW["W3"], u3)
            if m3 is None:
                continue
            for u4, r4 in L["W4"]:
                m4 = merge(m3, CW["W4"], u4)
                if m4 is None:
                    continue
                sc = -sum(math.log(r + 50) for r in (r1, r2, r3, r4))
                res.append((sc, "".join(u1), "".join(u2), "".join(u3), "".join(u4)))
res.sort(reverse=True)
for r in res[:40]:
    print(round(r[0], 1), r[1:])
print(len(res))
