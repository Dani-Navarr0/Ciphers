"""Reciprocal pair-swap substitution (an involution: letter pairs swapped, other letters unchanged, as in the
MA-GE-RO-LI-PU-TY / GA-DE-RY-PO-LU-KI syllable keys), annealed with the space-aware 5-gram model.
python invol.py "text" lang restarts steps"""
import sys, math, random
import numpy as np
import spsub
from lib import *

spsub.FILES["polish"] = spsub.SP + r"\Polish\5-grams_polish+spaces_jarlve_wortschatz_v1.gz"


def solve_invol(text, lang="french", restarts=10, steps=40000, seed=3, max_pairs=13):
    T = spsub.table(lang)
    codes = spsub.encode(text)
    W = spsub.windows(codes)
    present = sorted(set(int(c) for c in codes if c != 26))
    rng = random.Random(seed)
    out = []
    for r in range(restarts):
        k = np.arange(27)
        cur = T[(k[W] * spsub.POW).sum(1)].sum()
        best, bestk = cur, k.copy()
        for s in range(steps):
            temp = 12.0 * (1 - s / steps) + 0.2
            a = rng.choice(present)
            b = rng.randrange(26)
            if a == b:
                continue
            old = k.copy()
            pa, pb = k[a], k[b]
            if pa == b:          # unpair
                k[a], k[b] = a, b
            else:
                if pa != a:
                    k[pa] = pa
                if pb != b:
                    k[pb] = pb
                k[a], k[b] = b, a
            new = T[(k[W] * spsub.POW).sum(1)].sum()
            if new >= cur or rng.random() < math.exp((new - cur) / temp):
                cur = new
                if cur > best:
                    best, bestk = cur, k.copy()
            else:
                k = old
        pairs = sorted({tuple(sorted((chr(65 + i), chr(65 + bestk[i])))) for i in range(26) if bestk[i] != i})
        out.append((best / len(W), spsub.decode(codes, bestk), " ".join(a + b for a, b in pairs)))
    out.sort(key=lambda x: -x[0])
    return out


if __name__ == "__main__":
    text = sys.argv[1]
    lang = sys.argv[2] if len(sys.argv) > 2 else "french"
    restarts = int(sys.argv[3]) if len(sys.argv) > 3 else 10
    steps = int(sys.argv[4]) if len(sys.argv) > 4 else 40000
    seen = set()
    for sc, p, pairs in solve_invol(text, lang, restarts, steps):
        if p in seen:
            continue
        seen.add(p)
        print(f"{sc:.1f}  {p}   [{pairs}]")
