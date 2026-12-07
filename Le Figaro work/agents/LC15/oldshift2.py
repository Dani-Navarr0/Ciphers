"""Old LC15 key, cipher symbols shifted along a single 36-symbol ring; also plain-side shifts."""
import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

OLD = {"0": "S", "1": "EU", "2": "L", "3": "A", "4": "F", "5": "V", "6": "R", "7": "I", "8": "P", "9": "T",
       "a": "Q", "b": "G", "d": "U", "g": "N", "h": "C", "i": "OU", "m": "E", "n": "Z", "o": "S", "p": "D",
       "q": "X", "r": "H", "s": "B", "t": "O", "u": "J", "y": "M"}
refs = ["18810816-LC15", "18810830-LC15", "18810918-LC15", "18810928-LC15", "18811018-LC15", "18820702-LC15"]
texts = [re.sub(r"[^0-9a-z]", "", re.sub(r"^.*?15\.\s*(—\s*)?", "", a["ct"]).lower()) for a in F.ads(refs)]
res = []
for ring in ("abcdefghijklmnopqrstuvwxyz0123456789", "0123456789abcdefghijklmnopqrstuvwxyz"):
    n = len(ring)
    for k in range(n):
        for rev in (False, True):
            plains, unk = [], 0
            for t in texts:
                out = ""
                for ch in t:
                    i = ring.index(ch)
                    o = ring[(n - 1 - i + k) % n] if rev else ring[(i - k) % n]
                    if o in OLD:
                        out += OLD[o]
                    else:
                        out += "?"; unk += 1
                plains.append(out)
            j = "".join(p.replace("?", "") for p in plains)
            res.append((F.score(j) - unk, ring[:3], k, rev, unk, plains))
# plain-side shift: new symbol for plain letter X = old symbol of plain letter X+k (26 letters)
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
inv = {}
for s, p in OLD.items():
    if len(p) == 1:
        inv.setdefault(p, s)
for k in range(1, 26):
    m = {}
    for p in A:
        q = A[(A.index(p) + k) % 26]
        if q in inv:
            m[inv[q]] = p
    plains, unk = [], 0
    for t in texts:
        out = ""
        for ch in t:
            if ch in m:
                out += m[ch]
            else:
                out += "?"; unk += 1
        plains.append(out)
    j = "".join(p.replace("?", "") for p in plains)
    res.append((F.score(j) - unk, "plainshift", k, False, unk, plains))
res.sort(key=lambda r: -r[0])
for r in res[:6]:
    print(r[:5])
    for p in r[5]:
        print("   ", p)
