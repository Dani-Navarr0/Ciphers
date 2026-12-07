"""DIA: polyphonic digit readings: each digit stands for several letters (digit = alphabet position
+ k mod 10, alphabets of 25/26 letters, forward/backward); best letter string by 5-gram beam search."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

M = F.model("french")
S = M.scores
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
WORDS = ["811634951", "0181633", "821452390384", "5318470198090", "1638137096473464", "035454197480370",
         "824811", "64805273811"]


def g5(c):
    i = 0
    for x in c:
        i = i * 26 + x
    return S[i]


def beam(digs, opts, width=3000):
    beams = [((), 0)]
    for d in digs:
        nb = {}
        for seq, sc in beams:
            for L in opts[d]:
                s2 = seq + (L,)
                add = g5(s2[-5:]) if len(s2) >= 5 else 0
                key = s2[-4:]
                v = sc + add
                if key not in nb or nb[key][1] < v:
                    nb[key] = (s2, v)
        beams = sorted(nb.values(), key=lambda x: -x[1])[:width]
    return beams[0]


res = []
for alpha in (A25, A26):
    for back in (False, True):
        for k in range(10):
            opts = {str(d): [] for d in range(10)}
            for i, ch in enumerate(alpha):
                p = (len(alpha) - i if back else i + 1) + k
                opts[str(p % 10)].append(ord(ch) - 65)
            txt = "".join(WORDS)
            seq, sc = beam(txt, opts)
            res.append((sc / len(txt), len(alpha), back, k, "".join(chr(65 + c) for c in seq)))
res.sort(key=lambda r: -r[0])
for r in res[:6]:
    print(round(r[0], 1), r[1:])
