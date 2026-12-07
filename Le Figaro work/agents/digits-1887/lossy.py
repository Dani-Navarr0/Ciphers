"""Hypothesis A: each digit stands for a class of letters (many letters -> one digit, one digit per letter).
Find f: A-Z -> 0-9 maximising sum over tokens log P(token), P(t) = sum of word probs w with f(w) = t."""
import sys, math, random, time
import numpy as np
from common import *

lang = sys.argv[1] if len(sys.argv) > 1 else "french"
restarts = int(sys.argv[2]) if len(sys.argv) > 2 else 6
steps = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
dw = float(sys.argv[4]) if len(sys.argv) > 4 else 0.5

P = word_probs(domain_weight=dw, lang=lang)
toks = [w for ref, t in ad_tokens() for w in t if "?" not in w]
maxL = max(len(t) for t in toks)
groups = {}
for w, p in P.items():
    L = len(w)
    if L > maxL:
        continue
    groups.setdefault(L, []).append((w, p))
G = {}
for L, lst in groups.items():
    W = np.array([[ord(c) - 65 for c in w] for w, _ in lst], dtype=np.int64)
    p = np.array([p for _, p in lst])
    G[L] = (W, p, [w for w, _ in lst])
tokL = {}
for t in toks:
    tokL.setdefault(len(t), []).append(int(t))
tokL = {L: np.array(v, dtype=np.int64) for L, v in tokL.items()}
EPS = 1e-9


def score(f, detail=False):
    s = 0.0
    det = {}
    for L, tv in tokL.items():
        if L not in G:
            s += len(tv) * math.log(EPS)
            continue
        W, p, names = G[L]
        pw = 10 ** np.arange(L - 1, -1, -1, dtype=np.int64)
        H = (f[W] * pw).sum(1)
        idx = np.argsort(H, kind="stable")
        Hs = H[idx]
        cum = np.concatenate([[0.0], np.cumsum(p[idx])])
        lo = np.searchsorted(Hs, tv, "left")
        hi = np.searchsorted(Hs, tv, "right")
        m = cum[hi] - cum[lo]
        s += np.log(m + EPS).sum()
        if detail:
            for t, a, b in zip(tv, lo, hi):
                cands = sorted([(p[idx[k]], names[idx[k]]) for k in range(a, b)], reverse=True)[:4]
                det[str(t).zfill(L)] = cands
    return (s, det) if detail else s


best_all = []
t0 = time.time()
for r in range(restarts):
    rng = np.random.default_rng(r)
    f = rng.integers(0, 10, 26)
    cur = score(f)
    best = (cur, f.copy())
    T0, T1 = 3.0, 0.05
    for it in range(steps):
        T = T0 * (T1 / T0) ** (it / steps)
        g = f.copy()
        if rng.random() < 0.7:
            g[rng.integers(26)] = rng.integers(10)
        else:
            a, b = rng.integers(26, size=2)
            g[a], g[b] = g[b], g[a]
        s = score(g)
        if s >= cur or rng.random() < math.exp((s - cur) / T):
            f, cur = g, s
            if cur > best[0]:
                best = (cur, f.copy())
    best_all.append(best)
    print("restart", r, round(best[0], 1), "".join(str(d) for d in best[1]), round(time.time() - t0), "s", flush=True)

best_all.sort(key=lambda x: -x[0])
for s, f in best_all[:3]:
    print("score", round(s, 1))
    for d in range(10):
        print(" ", d, "".join(chr(65 + i) for i in range(26) if f[i] == d))
    _, det = score(f, True)
    for ref, t in ad_tokens():
        print(ref, " | ".join("%s=%s" % (w, "/".join(n for _, n in det.get(w, [])[:3]) or "-") for w in t))
