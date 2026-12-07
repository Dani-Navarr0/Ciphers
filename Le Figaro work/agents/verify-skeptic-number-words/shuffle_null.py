"""Shuffle null: permute the ad's own numbers (same multiset, same word shapes); best-of-104 French score
and the fixed heading-rule score. Compares with the real ad."""
import random
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-skeptic-number-words")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from shifts_test import ADS, words_of, variants, dec, A26

rng = random.Random(11)
for ref in ("18980917", "18990223"):
    h, words = words_of(ADS[ref])
    real_fixed = F.score("".join(dec(words, A26, "fwd", h)))
    real_best = max(F.score("".join(dec(words, a, d, k))) for an, d, k, a in variants())
    flat = [n for w in words for n in w]
    shapes = [len(w) for w in words]
    N = 400
    ge_fixed = ge_best = 0
    best_examples = []
    for t in range(N):
        rng.shuffle(flat)
        it = iter(flat)
        rw = [[next(it) for _ in range(s)] for s in shapes]
        f = F.score("".join(dec(rw, A26, "fwd", h)))
        if f >= real_fixed:
            ge_fixed += 1
            best_examples.append((f, " : ".join(dec(rw, A26, "fwd", h))))
        b = max(F.score("".join(dec(rw, a, d, k))) for an, d, k, a in variants())
        if b >= real_fixed:
            ge_best += 1
    best_examples.sort(reverse=True)
    print(f"{ref}: real heading-rule score {real_fixed:.1f} (real best-of-104 {real_best:.1f}); "
          f"shuffles with fixed-rule score >= real: {ge_fixed}/{N}; best-of-104 >= real rule score: {ge_best}/{N}")
    for f, s in best_examples[:5]:
        print(f"   {f:.1f}  {s}")
