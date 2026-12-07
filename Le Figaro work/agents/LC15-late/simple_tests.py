"""Quick systematic tests: Caesar/Atbash on 26 and 25 letters (digits dropped or kept), reversal,
old-key composed with letter/digit shifts."""
import sys, re, itertools
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

BODIES = {
    "18810816": "rianvmgitmrv4w3trtiuik;ao",
    "18810830": "tigik?etmrec2peivghwia;ac9vo",
    "18810918": "ontpn;zsq8eear9e25dw2?6ndtmeeivao",
    "18810928": "unpnz;tnzgitrianv?antdeivead4tao",
    "18811018": "w2o7l4t9b8eiv9otw4pasdde7btnte9vo",
    "18820702": "5uadliutdtync8wyremdwytwia6ivste3w3t",
}
A26 = "abcdefghijklmnopqrstuvwxyz"
A25 = "abcdefghijklmnopqrstuvxyz"
res = []


def sc(texts):
    s = [F.score(t.upper()) for t in texts if len(t) >= 5]
    return sum(s) / len(s)


for alph in (A26, A25):
    n = len(alph)
    for k in range(n):
        for atb in (False, True):
            for rev in (False, True):
                outs = []
                for b in BODIES.values():
                    letters = [c for c in b if c in alph]
                    if rev:
                        letters = letters[::-1]
                    if atb:
                        o = "".join(alph[(n - 1 - alph.index(c) + k) % n] for c in letters)
                    else:
                        o = "".join(alph[(alph.index(c) + k) % n] for c in letters)
                    outs.append(o)
                res.append((sc(outs), f"{'A25' if n == 25 else 'A26'} k={k} atbash={atb} rev={rev}", outs))
res.sort(key=lambda r: -r[0])
for r in res[:8]:
    print(round(r[0], 1), r[1], r[2])

# old key decode after shifting symbols
OLD = {"3": "A", "s": "B", "h": "C", "p": "D", "m": "E", "4": "F", "b": "G", "r": "H", "7": "I", "u": "J", "2": "L",
       "y": "M", "g": "N", "t": "O", "8": "P", "a": "Q", "6": "R", "0": "S", "o": "S", "9": "T", "d": "U", "5": "V",
       "q": "X", "n": "Z", "i": "OU", "1": "EU"}
res = []
D = "0123456789"
for k in range(26):
    for j in range(10):
        for rev in (False, True):
            outs = []
            for b in BODIES.values():
                s = [c for c in b if c.isalnum()]
                if rev:
                    s = s[::-1]
                o = ""
                for c in s:
                    c2 = A26[(A26.index(c) + k) % 26] if c.isalpha() else D[(D.index(c) + j) % 10]
                    o += OLD.get(c2, "?")
                outs.append(o)
            q = sum(o.count("?") for o in outs)
            res.append((sc([o.replace("?", "") for o in outs]) - 3 * q, k, j, rev, outs))
res.sort(key=lambda r: -r[0])
for r in res[:6]:
    print(round(r[0], 1), r[1:4], r[4])
