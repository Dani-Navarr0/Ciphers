"""Background rate with a permissive dictionary (figlib French+English words  UNION  CCT words_alpha.txt,
452k English entries) and apostrophe splitting (D'ETOILE -> D + ETOILE). A permissive dictionary makes
the chance rate HIGHER, so the test is conservative.
"""
import re
import sys
import random
from collections import defaultdict

sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

sys.stdout.reconfigure(encoding="utf-8")
W = set(F.words())
for line in open(r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\scripts\data\words_alpha.txt",
                 encoding="utf-8", errors="replace"):
    w = line.strip().upper()
    if w:
        W.add(w)
# a few common French function words with elision
ELIDE = {"C", "D", "L", "J", "M", "N", "S", "T", "QU"}


def norm(t):
    return F.strip_accents(t).upper()


def isword(t):
    t = norm(t)
    parts = [p for p in t.split("'") if p]
    if not parts:
        return False
    for i, p in enumerate(parts):
        p = "".join(c for c in p if c.isalpha())
        if not p:
            return False
        if i < len(parts) - 1 and p in ELIDE:
            continue
        if p not in W:
            return False
    return True


def toks(ct):
    return [t for t in re.split(r"[^A-Za-zÀ-ÿœŒ']+", ct) if t]


SALAM = {"18780525-SALAM", "18780611-SALAM", "18780628-SALAM"}
stat = defaultdict(lambda: [0, 0])
pool = defaultdict(list)
hits_examples = defaultdict(list)
for r in F.corpus():
    if r["ref"] in SALAM:
        continue
    for t in toks(r["ct"]):
        L = len("".join(c for c in t if c.isalpha()))
        if L < 2 or isword(t):
            continue
        stat[L][0] += 1
        pool[L].append(t)
        if isword(t[::-1]):
            stat[L][1] += 1
            if L >= 4:
                hits_examples[L].append((r["ref"], t, t[::-1]))
print("Permissive dictionary size:", len(W))
print("corpus tokens (excluding SALAM) that are non-words forwards; how many reverse to a word")
rate = {}
for L in sorted(stat):
    n, h = stat[L]
    rate[L] = h / n
    if L <= 12:
        print(f"   len {L:2d}: n={n:5d} rev-word={h:4d} rate={h / n:.4f}")
for L in sorted(hits_examples):
    print(f"   examples len {L}:", hits_examples[L][:8])

CLAIM = ["Reih", "el", "noyar", "ecnecsba", "ytisorbénet", "Xuey", "tse'c", "etted", "elioté'd"]
print("\nclaimed spans, reversed, in permissive dict:")
for t in CLAIM:
    print(f"   {t:12s} -> {t[::-1]:12s} word={isword(t[::-1])} fwd-word={isword(t)}")
p = 1.0
for t in CLAIM:
    L = len("".join(c for c in t if c.isalpha()))
    r = max(rate.get(L, 0), 1 / (stat[L][0] + 1)) if stat[L][0] else 0.5
    p *= r
    print(f"   {t:12s} len {L:2d} chance<= {r:.4f}")
print(f"   product (upper bound on chance all 9 reverse to words, given not words forwards) ~ {p:.2e}")

# other SALAM tokens under the permissive dictionary
print("\nother SALAM tokens, reversed:")
for t in ["mei", "émot", "reibe", "cherc", "cerb", "eerb", "mal", "taf", "whe", "ar", "answ", "immedly", "croire", "ch"]:
    print(f"   {t:8s} fwd={isword(t)} rev={t[::-1]} rev-word={isword(t[::-1])}")
