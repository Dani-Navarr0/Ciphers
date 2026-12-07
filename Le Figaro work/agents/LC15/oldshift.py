"""Test whether the 1881-82 ads are the old LC15 key with the cipher symbols shifted (several orderings)."""
import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

OLD = {"0": "S", "1": "EU", "l": "EU", "2": "L", "3": "A", "4": "F", "5": "V", "6": "R", "7": "I", "8": "P", "9": "T",
       "a": "Q", "b": "G", "d": "U", "g": "N", "h": "C", "i": "OU", "m": "E", "n": "Z", "o": "S", "p": "D",
       "q": "X", "r": "H", "s": "B", "t": "O", "u": "J", "y": "M"}
refs = ["18810816-LC15", "18810830-LC15", "18810918-LC15", "18810928-LC15", "18811018-LC15", "18820702-LC15"]
texts = [re.sub(r"[^0-9a-z]", "", re.sub(r"^.*?15\.\s*(—\s*)?", "", a["ct"]).lower()) for a in F.ads(refs)]
L = "abcdefghijklmnopqrstuvwxyz"
D = "0123456789"
res = []
for kl in range(26):
    for kd in range(10):
        for sgn in (1, -1):
            plains = []
            unk = 0
            for t in texts:
                out = ""
                for ch in t:
                    if ch in L:
                        o = L[(L.index(ch) - sgn * kl) % 26]
                    else:
                        o = D[(D.index(ch) - sgn * kd) % 10]
                    if o in OLD:
                        out += OLD[o]
                    else:
                        out += "?"
                        unk += 1
                plains.append(out)
            joined = "".join(p.replace("?", "") for p in plains)
            res.append((F.score(joined) - unk, kl, kd, sgn, unk, plains))
res.sort(key=lambda r: -r[0])
for r in res[:8]:
    print(r[:5])
    for p in r[5]:
        print("   ", p)
