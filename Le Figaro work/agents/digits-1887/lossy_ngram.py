"""Hypothesis A (many letters -> one digit), scored with a letter trigram model with word boundaries:
log P(token) = log sum over letter strings w consistent with the digits of P_trigram(^ w $)."""
import sys, math, time, re
import numpy as np
from common import *

lang = sys.argv[1] if len(sys.argv) > 1 else "french"
restarts = int(sys.argv[2]) if len(sys.argv) > 2 else 3
steps = int(sys.argv[3]) if len(sys.argv) > 3 else 4000
seed0 = int(sys.argv[4]) if len(sys.argv) > 4 else 0

# ---- trigram model, symbols 0-25 letters, 26 = boundary
txt = open(os.path.join(CCT, "N-grams", "N-gram normalization", lang.capitalize() + " normalization.txt"), encoding="utf-8", errors="replace").read()
txt = F.strip_accents(txt).upper()
dom = domain_counts()
words = re.findall(r"[A-Z]+", txt)
cnt = np.full((27, 27, 27), 0.1)
def add(w, n=1):
    s = [26, 26] + [ord(c) - 65 for c in w] + [26]
    for i in range(2, len(s)):
        cnt[s[i - 2], s[i - 1], s[i]] += n
for w in words:
    add(w)
for w, n in dom.items():
    add(w, 3 * n)
T = cnt / cnt.sum(2, keepdims=True)  # P(c | a, b)

toks = [w for ref, t in ad_tokens() for w in t if "?" not in w]
tokd = [np.array([int(c) for c in t]) for t in toks]


def score(f, per=False):
    # masks[d] = letters with digit d
    M = np.zeros((10, 27))
    for l in range(26):
        M[f[l], l] = 1.0
    endv = np.zeros(27); endv[26] = 1
    tot = 0.0
    out = []
    for t in tokd:
        # alpha over (prev2, prev1)
        a = np.zeros((27, 27)); a[26, 26] = 1.0
        lp = 0.0
        for d in t:
            # new[b, c] = sum_a a[a,b] * T[a,b,c] * M[d,c]
            new = np.einsum("ab,abc->bc", a, T) * M[d][None, :]
            s = new.sum()
            if s <= 0:
                lp += -50; a = np.full((27, 27), 1.0 / 729); continue
            lp += math.log(s); a = new / s
        e = np.einsum("ab,ab->", a, T[:, :, 26])
        lp += math.log(max(e, 1e-30))
        tot += lp
        out.append(lp)
    return (tot, out) if per else tot


def viterbi(f, t):
    M = np.zeros((10, 27))
    for l in range(26):
        M[f[l], l] = 1.0
    best = {(26, 26): (0.0, "")}
    for d in t:
        nb = {}
        for (a, b), (lp, s) in best.items():
            for c in range(26):
                if M[d, c]:
                    v = lp + math.log(T[a, b, c])
                    if (b, c) not in nb or nb[(b, c)][0] < v:
                        nb[(b, c)] = (v, s + chr(65 + c))
        best = nb
    return max(((lp + math.log(T[a, b, 26]), s) for (a, b), (lp, s) in best.items()))[1]

if __name__ == "__main__":
    t0 = time.time()
    results = []
    for r in range(restarts):
        rng = np.random.default_rng(seed0 + r)
        f = rng.integers(0, 10, 26)
        cur = score(f); best = (cur, f.copy())
        T0, T1 = 8.0, 0.2
        for it in range(steps):
            Tt = T0 * (T1 / T0) ** (it / steps)
            g = f.copy()
            if rng.random() < 0.7:
                g[rng.integers(26)] = rng.integers(10)
            else:
                a, b = rng.integers(26, size=2); g[a], g[b] = g[b], g[a]
            s = score(g)
            if s >= cur or rng.random() < math.exp((s - cur) / Tt):
                f, cur = g, s
                if cur > best[0]:
                    best = (cur, f.copy())
        results.append(best)
        print("restart", r, round(best[0], 1), "".join(map(str, best[1])), round(time.time() - t0), "s", flush=True)
    results.sort(key=lambda x: -x[0])
    for s, f in results[:2]:
        print("score", round(s, 1), " ".join("%d:%s" % (d, "".join(chr(65 + i) for i in range(26) if f[i] == d)) for d in range(10)))
        for ref, t in ad_tokens():
            print(" ", ref, " ".join(viterbi(f, [int(c) for c in w]) if "?" not in w else w for w in t))
