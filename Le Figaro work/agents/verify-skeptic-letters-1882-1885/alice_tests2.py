"""Skeptic tests for the Alice family (18820402, 18820407-G).

1. Ad 2 (18820407-G): deterministic decode from the printed superscripts (positions checked on the scan).
2. Superscript-order consistency: under the claimed rule, n-th occurrence must follow alphabet order.
3. Ad 1 (18820402, no superscripts): how much freedom do the polyphonic option lists give?
   For each cipher word, enumerate every reading allowed by the option lists and test whether any is a
   French word (or elision X'word). Compare the real ad with letter-shuffled versions of itself
   (same word lengths, same letter multiset), and with random phrase keys (random 21-letter keys drawn
   with the same multiplicity pattern), to see if 'readability' is easy to get by chance.
"""
import itertools
import random
import re
import sys
import unicodedata
import os

sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
PHRASE = "ALICEESTBIENMONGENTIL"


def options_for(phrase):
    d = {}
    for i, x in enumerate(phrase):
        d.setdefault(x.lower(), []).append(A[i])
    return d


OPT = options_for(PHRASE)
OPT["o"] = OPT["o"] + ["Y"]

# French-only word set (accent-free, upper) from the CCT French normalisation corpus, count >= 2
text = open(os.path.join(F.NORM, "French normalization.txt"), encoding="utf-8", errors="replace").read()
cnt = {}
for w in re.findall(r"[A-Za-z]+", F.strip_accents(text).upper()):
    cnt[w] = cnt.get(w, 0) + 1
FR = {l.strip().upper() for l in open(r"C:/Users/daniel.navarro/Documents/Cipher-Cracker-Toolkit-CCT-/Dictionaries/french.txt", encoding="utf-8") if l.strip()}
FR = {w for w in FR if len(w) > 1} | {"A", "Y", "O"}
print("French word set size:", len(FR))


def is_fr(w):
    if w in FR:
        return True
    # elision: l' d' j' m' n' s' t' qu' c' + word starting with vowel/h
    if len(w) >= 3 and w[0] in "LDJMNSTC" and w[1] in "AEIOUYH" and w[1:] in FR:
        return True
    return False


def readings(word, opt):
    lists = []
    for ch in word:
        if ch in "éèêàùâîôûç":
            lists.append([F.strip_accents(ch).upper()])
        else:
            lists.append(opt.get(ch.lower(), ["?"]))
    return ["".join(p) for p in itertools.product(*lists)]


AD1 = "Teonb ic iabmenab inlinlnt ei ie tenab ebcène ie gnelne ie oab gat ne tnl macame lnaci eo cemaoce négnoct mnb ce tlbie Anbie".split()


def score_ad(words, opt, minlen=1):
    """number of words (len>=minlen) with >=1 French reading, and letters covered."""
    nw = nl = 0
    tot_w = tot_l = 0
    for w in words:
        if len(w) < minlen:
            continue
        tot_w += 1
        tot_l += len(w)
        r = readings(w, opt)
        if any(is_fr(x) for x in r):
            nw += 1
            nl += len(w)
    return nw, tot_w, nl, tot_l


print("\n=== Ad 1 real, per word ===")
for w in AD1:
    r = readings(w, OPT)
    fr = [x for x in r if is_fr(x)]
    print(f"  {w:10s} {len(r):4d} readings  French: {fr[:8]}")
real = score_ad(AD1, OPT)
real3 = score_ad(AD1, OPT, minlen=4)
print("real: words with French reading %d/%d, letters %d/%d" % real)
print("real (words >=4 letters): %d/%d, letters %d/%d" % real3)

# shuffle test: permute cipher letters (not accented ones) across positions, keep word lengths
rng = random.Random(1882)
letters = [c for w in AD1 for c in w if c not in "éè"]
N = 3000
res, res3 = [], []
for _ in range(N):
    perm = letters[:]
    rng.shuffle(perm)
    it = iter(perm)
    sw = ["".join(c if c in "éè" else next(it) for c in w) for w in AD1]
    res.append(score_ad(sw, OPT)[2])
    res3.append(score_ad(sw, OPT, minlen=4)[2])
res.sort(); res3.sort()
print("\nshuffled ad, same option lists (%d trials): French letters covered: median %d, 99%% %d, max %d (real %d)"
      % (N, res[N // 2], res[int(N * .99)], res[-1], real[2]))
print("  words>=4: median %d, 99%% %d, max %d (real %d)" % (res3[N // 2], res3[int(N * .99)], res3[-1], real3[2]))

# random phrase keys: random keys with the same multiplicity pattern (letters relabelled at random),
# i.e. a random polyphonic key of the same ambiguity; applied to the real ciphertext
pattern = PHRASE
distinct = sorted(set(pattern))
res_k, res_k3 = [], []
alph = list("abcdefghijklmnopqrstuvwxyz")
for _ in range(N):
    # keep the cipher symbols the ad uses, but randomly re-assign which plain letters each covers
    plain = list(A[:21]) + ["Y"]
    rng.shuffle(plain)
    # group sizes as in the real key (a1 b1 c1 e4 g1 i3 l2 m1 n3 o2(+Y) s1 t2)
    sizes = {k.lower(): len(v) for k, v in OPT.items()}
    opt = {}
    p = 0
    for k, s in sizes.items():
        opt[k] = plain[p:p + s]
        p += s
    res_k.append(score_ad(AD1, opt)[2])
    res_k3.append(score_ad(AD1, opt, minlen=4)[2])
res_k.sort(); res_k3.sort()
print("random polyphonic keys, same ambiguity, real ciphertext (%d trials): letters covered median %d, 99%% %d, max %d (real %d)"
      % (N, res_k[N // 2], res_k[int(N * .99)], res_k[-1], real[2]))
print("  words>=4: median %d, 99%% %d, max %d (real %d)" % (res_k3[N // 2], res_k3[int(N * .99)], res_k3[-1], real3[2]))

# rival: ALICECST... (F = c) on ad 1
OPT2 = options_for("ALICECSTBIENMONGENTIL"); OPT2["o"] = OPT2["o"] + ["Y"]
print("\nrival ALICECST: ebcène ->", [x for x in readings("ebcène", OPT2) if is_fr(x)], " all:", readings("ebcène", OPT2)[:12])
print("ALICEEST: ebcène ->", [x for x in readings("ebcène", OPT) if is_fr(x)])
print("lnaci all readings:", readings("lnaci", OPT))
print("lnaci French:", [x for x in readings("lnaci", OPT) if is_fr(x)])
print("ic all readings:", readings("ic", OPT))

# 2. Ad 2 deterministic decode
AD2 = [("g", 1), ("a", 1), ("t", 2), None, ("m", 1), ("n", 2), ("o", 2), ("e", 1), ("v", 1), None,
       ("e", 1), ("i", 1), ("n", 3), ("b", 1), ("n", 3), ("e", 1), None,
       ("i", 1), ("n", 2), ("l", 2), ("i", 3), ("e", 1), None,
       ("t", 1), ("l", 2), ("b", 1), ("i", 3), None,
       ("c", 2), ("n", 3), ("a", 1), ("o", 1), ("i", 1), ("t", 2), None,
       ("n", 1), ("b", 1), ("s", 1), ("o", 1), ("e", 1), None,
       ("a", 1), ("n", 1), ("b", 1), ("i", 1), ("e", 1)]
out = ""
for x in AD2:
    if x is None:
        out += " "
        continue
    c, n = x
    o = OPT.get(c, [])
    out += o[n - 1] if n <= len(o) else "?"
print("\nAd 2 deterministic decode (? = symbol not valid under the key):", out)
