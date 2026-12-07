"""Skeptic test of the One writer key on 18810607-8, 18810517, 18860127-U.
(a) claimed key: count tokens that decode to dictionary words (len>=2) and the letters covered.
(b) 20000 random rival keys (random bijection on the same cipher symbols): distribution of the same count.
(c) claimed key applied to every other corpus ad (not One writer): how often does it give as many word letters?
(d) shuffled symbols within the ad (word lengths kept), claimed key.
"""
import sys, random, string, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
sys.stdout.reconfigure(encoding="utf-8")
AZ = string.ascii_uppercase
ONE = dict(zip("7 1 3 4 6 2 a m 5 n d 0 8 c r b s e t f p j h l g k".split(), AZ))
V1881 = dict(ONE); V1881.update({"9": "O", "l": "O", "i": "U", "G": "Y", "O": "L"})
W = F.words()

ADS = {
    "18810607-8": ("46cf5tf 2e547G f6c 08j6 Gli 467e0G 0m.ff06 h526 t78645 tl 27e", V1881),
    "18810517": ("O9i5t b6ct75 f6 m75e 6c e6j6 f75n6 6c39e", V1881),
    "18860127-U": ("8r je 35 10 6tf 87 tl 87 mod s.sw sp6 n74re6", ONE),
}


def toks(s):
    return [t for t in re.split(r"[ .]+", s) if t]


def dec(t, key):
    return "".join(key.get(c, "?") for c in t)


def wordletters(tokens, key, minlen=3):
    n = 0
    for t in tokens:
        p = dec(t, key)
        if len(p) >= minlen and "?" not in p and p in W:
            n += len(p)
    return n


rng = random.Random(1)
for ref, (ct, key) in ADS.items():
    T = toks(ct)
    real = wordletters(T, key)
    tot = sum(len(t) for t in T)
    print(ref, "claimed key:", [dec(t, key) for t in T], "word letters(len>=3):", real, "/", tot)
    # (b) rival keys: random bijection of plain letters onto the cipher symbols that occur (variant extras kept as their own values)
    syms = sorted(set("".join(T)))
    better = 0
    dist = []
    for _ in range(20000):
        perm = AZ
        letters = list(AZ)
        rng.shuffle(letters)
        rk = {s: letters[i % 26] for i, s in enumerate(syms)}
        v = wordletters(T, rk)
        dist.append(v)
        if v >= real:
            better += 1
    dist.sort()
    print("   rival random keys: max", dist[-1], "99.9pct", dist[int(0.999 * len(dist))], "mean %.2f" % (sum(dist) / len(dist)),
          "count >= claimed:", better)
    # (d) shuffled symbols, same word lengths
    allsym = list("".join(T))
    sb = 0
    sd = []
    for _ in range(5000):
        rng.shuffle(allsym)
        k = 0
        ST = []
        for t in T:
            ST.append("".join(allsym[k:k + len(t)])); k += len(t)
        v = wordletters(ST, key)
        sd.append(v)
        if v >= real:
            sb += 1
    sd.sort()
    print("   shuffled text, claimed key: max", sd[-1], "mean %.2f" % (sum(sd) / len(sd)), "count >= claimed:", sb)

# (c) claimed (standard) key on all other corpus ads: fraction of cipher letters in dictionary words (len>=3)
print()
rows = []
for a in F.corpus():
    ct = a["ct"]
    T = toks(F.cipher_part(ct, drop_heading=True)) if hasattr(F, "cipher_part") else toks(ct)
    T = [t.strip(",;:!?()'\"-—") for t in T]
    T = [t for t in T if t]
    tot = sum(len(t) for t in T)
    if tot < 15:
        continue
    for name, key in (("ONE", ONE), ("V1881", V1881)):
        v = wordletters(T, key)
        rows.append((v / tot, v, tot, a["ref"], name))
rows.sort(reverse=True)
print("Top corpus ads by fraction of letters read as words (len>=3) with the One writer key:")
for r in rows[:25]:
    print("  %.2f %3d/%3d %s %s" % r)
