"""Joint crib search on the 6-symbol groups that end at ; or ? (taken as cipher symbols):
W1 = tiuik; (A1, before 'ao'), W2 = tigik? (A2 start), W3 = unpnz; (A4 start), W4 = ontpn; (A3 start).
Each must be a French word (units: letters, or OU / EU as one unit, as in the old L. C. 15 key).
A cipher symbol maps to one unit (homophones allowed: several symbols may share a unit).
Prints the best consistent combinations."""
import itertools, math, sys

DICT = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\french.txt"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 60000
words = []
for i, line in enumerate(open(DICT, encoding="utf-8")):
    w = line.strip().upper()
    if w.isalpha():
        words.append((w, i))
    if len(words) >= N:
        break


def unitings(w):
    """all ways to read w as units, OU->'0', EU->'1' optional"""
    out = [[]]
    i = 0
    res = []

    def rec(i, acc):
        if i == len(w):
            res.append(tuple(acc))
            return
        if w[i:i + 2] == "OU":
            rec(i + 2, acc + ["OU"])
        if w[i:i + 2] == "EU":
            rec(i + 2, acc + ["EU"])
        rec(i + 1, acc + [w[i]])

    rec(0, [])
    return res


def pat(s):
    m = {}
    return tuple(m.setdefault(c, len(m)) for c in s)


CW = {"W1": "tiuik;", "W2": "tigik?", "W3": "unpnz;", "W4": "ontpn;"}
cands = {k: [] for k in CW}
for w, r in words:
    for u in unitings(w):
        if len(u) != 6:
            continue
        pu = pat(u)
        for k, c in CW.items():
            # homophones allowed: cipher-equal => plain-equal (required); plain-equal need not be cipher-equal
            ok = True
            m = {}
            for a, b in zip(c, u):
                if m.setdefault(a, b) != b:
                    ok = False
                    break
            if ok:
                cands[k].append((w, u, r))
for k in cands:
    print(k, CW[k], len(cands[k]), " ".join(sorted({w for w, u, r in cands[k][:80]})))


def merge(m, c, u):
    m = dict(m)
    for a, b in zip(c, u):
        if m.setdefault(a, b) != b:
            return None
    return m


res = []
# homophone count penalty: number of extra symbols per unit
for w1, u1, r1 in cands["W1"]:
    m1 = merge({}, CW["W1"], u1)
    for w2, u2, r2 in cands["W2"]:
        m2 = merge(m1, CW["W2"], u2)
        if m2 is None:
            continue
        for w3, u3, r3 in cands["W3"]:
            m3 = merge(m2, CW["W3"], u3)
            if m3 is None:
                continue
            for w4, u4, r4 in cands["W4"]:
                m4 = merge(m3, CW["W4"], u4)
                if m4 is None:
                    continue
                inv = {}
                for a, b in m4.items():
                    inv.setdefault(b, set()).add(a)
                extra = sum(len(v) - 1 for v in inv.values())
                sc = -sum(math.log(r + 50) for r in (r1, r2, r3, r4)) - 3 * extra
                res.append((sc, w1, w2, w3, w4, extra))
res.sort(reverse=True)
for r in res[:60]:
    print(round(r[0], 1), r[1:])
print(len(res))
