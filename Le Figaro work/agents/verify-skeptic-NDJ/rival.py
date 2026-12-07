"""Rival-key check: for every letter slot of the claimed 13-pair key, swap it with every other letter
and report the score change (French 5-gram binary Viterbi, all 12 ads). Negative = the claimed key is better."""
import fit
from fit import A, SYMS
fit.load_model()
sc = fit.Scorer(fit.seqs_of(fit.texts()))
base = fit.claimed_perm()
b0 = sc.score(base)
print(f"claimed key score {b0:.2f}")
for pos in range(26):
    best = None
    for q in range(26):
        if q == pos or q // 2 == pos // 2:
            continue
        p = base[:]; p[pos], p[q] = p[q], p[pos]
        s = sc.score(p)
        if best is None or s > best[0]:
            best = (s, q)
    s, q = best
    print(f"symbol {SYMS[pos//2]} letter {A[base[pos]]}: best swap with {A[base[q]]} (of symbol {SYMS[q//2]}) -> {s-b0:+.2f}")
