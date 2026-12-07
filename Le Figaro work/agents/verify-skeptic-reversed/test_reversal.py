"""Skeptic test of the SALAM word-reversal claim.
1) Background: over every token of the 896-ad corpus that is NOT a word forwards, how often is the
   reversed token a word (by length)?  -> chance that a non-word reverses into a word.
2) SALAM ads: per token, forwards word? reversed word?
3) Rival simple transforms (Caesar 26/25 all shifts, Atbash, each with/without reversal) on the
   claimed enciphered tokens: which transforms read ALL of them?
4) Shuffle control: pick random sets of non-word tokens from other ads with the same lengths and
   count how many reverse into words.
"""
import random
import re
import sys
from collections import defaultdict

sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

sys.stdout.reconfigure(encoding="utf-8")
W = F.words()
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"


def norm(t):
    return "".join(c for c in F.strip_accents(t).upper() if c.isalpha())


def toks(ct):
    return [t for t in re.split(r"[^A-Za-zÀ-ÿœŒ']+", ct) if t]


SALAM = ["18780525-SALAM", "18780611-SALAM", "18780628-SALAM"]
corpus = F.corpus()

# 1) background rate
stat = defaultdict(lambda: [0, 0])
pool = defaultdict(list)
for r in corpus:
    if r["ref"] in SALAM:
        continue
    for t in toks(r["ct"]):
        w = norm(t)
        if len(w) < 2 or w in W:
            continue
        stat[len(w)][0] += 1
        pool[len(w)].append(w)
        if w[::-1] in W:
            stat[len(w)][1] += 1
print("1) corpus tokens that are non-words forwards: n, reversed-is-word, rate")
for L in sorted(stat):
    n, h = stat[L]
    if L <= 12:
        print(f"   len {L:2d}: n={n:5d} rev-word={h:4d} rate={h / n:.4f}")

# 2) SALAM per-token table
print("\n2) SALAM tokens: fwd-word / rev-word")
for ref in SALAM:
    ct = F.ads([ref])[0]["ct"]
    print("  ", ref, ":", ct)
    for t in toks(ct):
        w = norm(t)
        if len(w) < 2:
            continue
        print(f"      {t:12s} fwd={'Y' if w in W else '-'} rev={'Y' if w[::-1] in W else '-'}  {w[::-1]}")
print("   tenebrosity in word set:", "TENEBROSITY" in W, "| abscence:", "ABSCENCE" in W, "| absence:", "ABSENCE" in W)

# 3) rival transforms on the claimed enciphered tokens
CLAIM = ["Reih", "el", "noyar", "ecnecsba", "ytisorbénet", "Xuey", "tse'c", "etted", "elioté'd"]
CLAIM = [norm(t) for t in CLAIM]


def shift(w, k, a):
    return "".join(a[(a.index(c) + k) % len(a)] for c in w) if all(c in a for c in w) else None


def atb(w, a):
    return "".join(a[len(a) - 1 - a.index(c)] for c in w) if all(c in a for c in w) else None


print("\n3) rival transforms: number of the", len(CLAIM), "claimed tokens that read as words")
res = []
for rev in (False, True):
    for nm, a in (("C26", A26), ("C25", A25)):
        for k in range(len(a)):
            outs = [shift(w[::-1] if rev else w, k, a) for w in CLAIM]
            res.append((sum(1 for o in outs if o and o in W), f"{'rev+' if rev else ''}{nm}{k:+d}", outs))
        outs = [atb(w[::-1] if rev else w, a) for w in CLAIM]
        res.append((sum(1 for o in outs if o and o in W), f"{'rev+' if rev else ''}Atbash{nm[1:]}", outs))
res.sort(key=lambda x: -x[0])
for s, nm, outs in res[:6]:
    print(f"   {s} {nm:14s} {outs}")

# 4) shuffle control: same lengths drawn from other ads' non-word tokens
lens = [len(w) for w in CLAIM if len(w) <= 12]
rng = random.Random(1)
dist = defaultdict(int)
N = 20000
for _ in range(N):
    hits = sum(1 for L in lens if rng.choice(pool[L])[::-1] in W)
    dist[hits] += 1
print(f"\n4) random draws of {len(lens)} non-word tokens with lengths {lens}: # reversing to words")
for h in sorted(dist):
    print(f"   {h}: {dist[h] / N:.4f}")
print("   (claimed tokens: all", len(CLAIM), "reverse to words; 'tenebrosity' tested separately above)")
