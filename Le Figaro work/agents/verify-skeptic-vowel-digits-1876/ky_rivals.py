"""Dictionary rivals for K. Y. (18780223): which injective maps of the digits 0 2 3 4 5 6 8 to letters NOT
printed in clear make s48602 a French word and p4l, g4l, v2tr, r3y, 4835 word beginnings?"""
import sys, re, unicodedata
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")

def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")

W = set()
for line in open(r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\French.txt",
                 encoding="utf-8", errors="replace"):
    w = strip(line.strip()).upper()
    if w.isalpha():
        W.add(w)
print("French words:", len(W))
P = set()
for w in W:
    for i in range(1, len(w) + 1):
        P.add(w[:i])

clear = set("SPLRYGVT")
pool = [c for c in "ABCDEFGHIJKLMNOQUXZW" if c not in clear]

# s48602 as a whole word (and, separately, as an abbreviation = prefix of a word)
for mode in ("word", "prefix"):
    src = W if mode == "word" else P
    cands = sorted(w for w in src if len(w) == 6 and w[0] == "S" and len(set(w[1:])) == 5
                   and all(c in pool for c in w[1:]))
    full = []
    for w in cands:
        m = dict(zip("48602", w[1:]))
        a, mm, e, d, i = (m[k] for k in "48602")
        if ("P" + a + "L") not in P or ("G" + a + "L") not in P or ("V" + i + "TR") not in P:
            continue
        used = set(m.values())
        r3 = [o for o in pool if o not in used and ("R" + o + "Y") in P]
        for o in r3:
            u5 = [u for u in pool if u not in used | {o} and (a + mm + o + u) in P]
            full.append((w, o, u5))
    print(f"\n{mode}: {len(cands)} S-candidates for s48602; {len(full)} survive p4l g4l v2tr r3y 4835 (prefix test)")
    for w, o, u5 in full[:80]:
        print("  ", w, "3=" + o, "5 in", "".join(u5), " ->", w[1] + w[2] + o + "? " + w + " P" + w[1] + "L R" + o + "Y G"
              + w[1] + "L V" + w[5] + "TR")
