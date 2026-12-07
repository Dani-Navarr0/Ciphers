"""Skeptic checks for the 19001002-ABM word-reversal claim.
1. Base rate: over every alphabetic token (length >= 5) of the unsolved corpus that is NOT itself a
   dictionary word, how often is its reversal a dictionary word? (Would reversal 'find' words in noise?)
2. Same base rate for random strings drawn from French letter frequencies (lengths 7, 7, 9).
3. Rival keys on the ABM spans: Caesar 26/25, Atbash 26/25, each forward and reversed; count dictionary
   hits of the four long spans (eur, etterol, serttel, trofenarf) per key.
"""
import random
import re
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

sys.stdout.reconfigure(encoding="utf-8")
W = {F.strip_accents(l.strip()).upper() for l in open(r"C:/Users/daniel.navarro/Documents/Cipher-Cracker-Toolkit-CCT-/Dictionaries/french.txt", encoding="utf-8") if l.strip()}
print("French dictionary words:", len(W))

# 1. corpus base rate
toks = []
for r in F.corpus():
    for t in re.findall(r"[A-Za-zÀ-ÿ]+", r["ct"]):
        u = F.strip_accents(t).upper()
        if len(u) >= 5:
            toks.append((r["ref"], t, u))
nonword = [(ref, t, u) for ref, t, u in toks if u not in W]
revword = [(ref, t, u) for ref, t, u in nonword if u[::-1] in W]
print(f"corpus tokens len>=5: {len(toks)}; not words: {len(nonword)}; of those, reversal is a word: {len(revword)}")
for ref, t, u in revword:
    print("   ", ref, t, "->", u[::-1])

# 2. random strings with French letter frequencies
FREQ = "E 14.7 A 7.6 S 7.9 I 7.5 T 7.2 N 7.1 R 6.6 U 6.3 L 5.5 O 5.4 D 3.7 C 3.3 M 3.0 P 3.0 V 1.6 Q 1.4 G 1.0 F 1.1 B 0.9 H 0.7 X 0.4 J 0.5 Y 0.3 Z 0.1 K 0.1 W 0.1".split()
letters = FREQ[0::2]
weights = [float(x) for x in FREQ[1::2]]
random.seed(1)
for L in (3, 7, 9):
    N = 200000
    hits = sum(1 for _ in range(N) if "".join(random.choices(letters, weights, k=L)) in W)
    print(f"random French-frequency strings length {L}: P(word) = {hits}/{N} = {hits / N:.5f}")

# 3. rival keys
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
spans = ["EUR", "ETTEROL", "ED", "DN", "SERTTEL", "TROFENARF"]


def sh(w, k, a):
    return "".join(a[(a.index(c) + k) % len(a)] if c in a else "?" for c in w)


def at(w, a):
    return "".join(a[len(a) - 1 - a.index(c)] if c in a else "?" for c in w)


res = []
for rev in (False, True):
    for name, a in (("26", A26), ("25", A25)):
        for k in range(len(a)):
            outs = [sh(s[::-1] if rev else s, k, a) for s in spans]
            res.append((sum(o in W for o in outs), f"{'rev ' if rev else ''}Caesar{name}{k:+d}", outs))
        outs = [at(s[::-1] if rev else s, a) for s in spans]
        res.append((sum(o in W for o in outs), f"{'rev ' if rev else ''}Atbash{name}", outs))
res.sort(key=lambda x: -x[0])
print("rival keys, dictionary hits among", spans)
for n, name, outs in res[:8]:
    print(f"  {n}  {name:16s} {' '.join(outs)}")
