"""p-values with the CCT French dictionary (top N words):
- fixed rule (no free parameter: shift given by the heading): how often do random number words of the same
  shape decode to >= the claimed number of full-word letters?
- best-of-104: same, but the best variant of 104 is taken (as if the shift were chosen freely).
"""
import random
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-skeptic-number-words")
from shifts_test import ADS, words_of, variants, dec, A26

DICT = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\french.txt"
import unicodedata


def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


raw = [strip(w.strip()).upper() for w in open(DICT, encoding="utf-8", errors="replace")]
for TOP in (5000, 20000):
    W = set(w for w in raw[:TOP] if w.isalpha())

    def hl(ws):
        return sum(len(w) for w in ws if len(w) >= 2 and w in W)

    rng = random.Random(7)
    print(f"--- dictionary top {TOP}")
    for ref in ("18980917", "18990223", "18981016-2", "18981022-2", "18980702-2"):
        h, words = words_of(ADS[ref])
        claim = dec(words, A26, "fwd", h)
        c = hl(claim)
        lo, hi = min(min(w) for w in words), max(max(w) for w in words)
        N = 2000
        fixed_ge = 0
        best_ge = 0
        for t in range(N):
            rw = [[rng.randint(lo, hi) for _ in w] for w in words]
            if hl(dec(rw, A26, "fwd", h)) >= c:
                fixed_ge += 1
            if t < 500:
                b = max(hl(dec(rw, alph, d, k)) for an, d, k, alph in variants())
                if b >= c:
                    best_ge += 1
        print(f"  {ref}: claimed {' '.join(claim)} -> full-word letters {c}; "
              f"fixed-rule null >= claimed {fixed_ge}/{N}; best-of-104 null >= claimed {best_ge}/500")
