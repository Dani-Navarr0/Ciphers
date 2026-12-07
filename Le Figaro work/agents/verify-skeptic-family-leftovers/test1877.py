"""Skeptic checks for 18771108-R (R letters family, 1877 ad).
1) decode with the key taken ONLY from the 1879 and 1880 ads (independent of this ad);
2) annealer on this ad alone vs on shuffled copies of its letters (is the reading fitted to noise?);
3) word coverage (segmentation) of the claimed reading vs the annealer outputs."""
import random
import sys
import time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\family-leftovers")
import figlib as F
import seg

CT = "Uml lvclm bfvn nvcf mdsxvsf vt Bevc rygf vlsy ckmagbxsn"
letters = "".join(c for c in CT.lower() if c.isalpha())
print("cipher letters:", len(letters), "distinct:", len(set(letters)), sorted(set(letters)))

# 1) key from the 1879 and 1880 ads only (cipher -> plain)
K7980 = dict(a="R", b="U", c="S", g="T", h="H", i="I", j="P", l="N", m="O", n="L", o="M",
             r="D", s="A", u="B", v="E", x="X")
dec = "".join(K7980.get(c, "?") for c in letters)
print("1879/1880 key only :", dec)
K77 = dict(a="R", b="U", c="S", d="Y", f="V", g="T", k="P", l="N", m="O", n="L", s="A", t="C",
           u="B", v="E", x="G")
claimed = "".join(K77.get(c, "?") for c in letters)
print("claimed 1877 key   :", claimed)
agree = sum(1 for c in set(letters) if c in K7980 and c in K77 and K7980[c] == K77[c])
diff = [c for c in set(letters) if c in K7980 and c in K77 and K7980[c] != K77[c]]
print("shared key letters agreeing:", agree, "disagreeing:", diff)
cov = sum(1 for c in letters if c in K7980)
print("cipher letters of this ad decoded by the 1879/1880 key:", cov, "of", len(letters))

# readable part score
read_part = "BONNESNOUVELLESVOYAGEAVEC"
print("5-gram score of claimed readable part:", round(F.score(read_part), 1),
      "+ PORTUGAL:", round(F.score("SPORTUGAL"), 1))


def coverage(pt):
    c, w = seg.segment(pt)
    lex = seg.lexicon()
    known = sum(len(x) for x in w if x in lex and len(x) > 1)
    return c, known, w


# 2) annealer on the ad alone and on shuffles
t0 = time.time()
best = F.solve([CT], language="french", homophonic=False, passes=4, steps=600_000, seed=1)
fit, key, plains, alpha = best[0]
pt = plains[0]
c, known, w = coverage(pt)
print(f"\nANNEAL real ad: fit={fit:.1f} ng={F.score(pt):.1f} segcost={c:.2f} known={known}/{len(pt)}")
print("  ", pt)
print("  ", " ".join(w))
for f2, k2, p2, a2 in best[1:]:
    print(f"   other pass fit={f2:.1f}: {p2[0]}")
print("time", round(time.time() - t0, 1))

rng = random.Random(7)
for i in range(6):
    l = list(letters)
    rng.shuffle(l)
    # keep the same group lengths
    groups = [len(g) for g in CT.split()]
    out, p = [], 0
    for g in groups:
        out.append("".join(l[p:p + g]))
        p += g
    sct = " ".join(out)
    b = F.solve([sct], language="french", homophonic=False, passes=4, steps=600_000, seed=1)
    pt2 = b[0][2][0]
    c2, k2, w2 = coverage(pt2)
    print(f"SHUF{i}: fit={b[0][0]:.1f} ng={F.score(pt2):.1f} segcost={c2:.2f} known={k2}/{len(pt2)}  {' '.join(w2)}")

c, known, w = coverage(claimed.replace("?", "Q"))
print(f"\nclaimed (unknowns as Q): ng={F.score(claimed.replace('?', 'Q')):.1f} segcost={c:.2f} known={known}/{len(claimed)}")
print("total time", round(time.time() - t0, 1))
