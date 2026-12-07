"""Lossy hypothesis with class sizes limited (<= MAXC letters per digit), trigram letter model with word
boundaries, vectorised forward algorithm, SA with swap / move moves."""
import sys, math, time, re
import numpy as np
from common import *

lang = sys.argv[1] if len(sys.argv) > 1 else "french"
restarts = int(sys.argv[2]) if len(sys.argv) > 2 else 4
steps = int(sys.argv[3]) if len(sys.argv) > 3 else 6000
MAXC = int(sys.argv[4]) if len(sys.argv) > 4 else 3
seed0 = int(sys.argv[5]) if len(sys.argv) > 5 else 0

txt = open(os.path.join(CCT, "N-grams", "N-gram normalization", lang.capitalize() + " normalization.txt"), encoding="utf-8", errors="replace").read()
txt = F.strip_accents(txt).upper()
cnt = np.full((27, 27, 27), 0.05)
def add(w, n=1):
    s = [26, 26] + [ord(c) - 65 for c in w] + [26]
    for i in range(2, len(s)):
        cnt[s[i - 2], s[i - 1], s[i]] += n
for w in re.findall(r"[A-Z]+", txt):
    add(w)
if lang == "french":
    for w, n in domain_counts().items():
        add(w, 3 * n)
T = cnt / cnt.sum(2, keepdims=True)
TE = T[:, :, 26]
Tb = np.ascontiguousarray(T.transpose(1, 0, 2))

MODE = os.environ.get("XFORM", "diff")
def xform(w):
    d = [int(c) for c in w]
    if MODE == "diff":
        return "".join(str(d[0] if i == 0 else (d[i] - d[i - 1]) % 10) for i in range(len(d)))
    if MODE == "sum":
        s, o = 0, []
        for x in d:
            s = (s + x) % 10; o.append(str(s))
        return "".join(o)
    if MODE == "rdiff":
        return "".join(str(d[0] if i == 0 else (d[i - 1] - d[i]) % 10) for i in range(len(d)))
    return w
toks = [xform(w) for ref, t in ad_tokens() for w in t if "?" not in w]
print(collections.Counter("".join(toks)).most_common())
byL = {}
for t in toks:
    byL.setdefault(len(t), []).append([int(c) for c in t])
byL = {L: np.array(v) for L, v in byL.items()}


def score(f):
    M = np.zeros((10, 27))
    M[f, np.arange(26)] = 1.0
    tot = 0.0
    for L, arr in byL.items():
        n = arr.shape[0]
        a = np.zeros((n, 27, 27)); a[:, 26, 26] = 1.0
        for i in range(L):
            new = np.matmul(a.transpose(2, 0, 1), Tb).transpose(1, 0, 2) * M[arr[:, i]][:, None, :]
            s = new.sum((1, 2))
            s = np.maximum(s, 1e-300)
            tot += np.log(s).sum()
            a = new / s[:, None, None]
        e = np.einsum("nab,ab->n", a, TE)
        tot += np.log(np.maximum(e, 1e-300)).sum()
    return tot


def viterbi(f, t):
    best = {(26, 26): (0.0, "")}
    for d in t:
        nb = {}
        for (a, b), (lp, s) in best.items():
            for c in range(26):
                if f[c] == d:
                    v = lp + math.log(T[a, b, c])
                    if (b, c) not in nb or nb[(b, c)][0] < v:
                        nb[(b, c)] = (v, s + chr(65 + c))
        best = nb
    return max(((lp + math.log(T[a, b, 26]), s) for (a, b), (lp, s) in best.items()))[1]


def classes(f):
    return " ".join("%d:%s" % (d, "".join(chr(65 + i) for i in range(26) if f[i] == d)) for d in range(10))

if __name__ == "__main__":
    t0 = time.time()
    res = []
    for r in range(restarts):
        rng = np.random.default_rng(seed0 + r)
        sizes = [3] * 6 + [2] * 4
        rng.shuffle(sizes)
        f = np.array(sum(([d] * s for d, s in enumerate(sizes)), []))
        rng.shuffle(f)
        cur = score(f); best = (cur, f.copy())
        for it in range(steps):
            Tt = 10.0 * (0.3 / 10.0) ** (it / steps)
            g = f.copy()
            if rng.random() < 0.6:
                a, b = rng.integers(26, size=2); g[a], g[b] = g[b], g[a]
            else:
                a = rng.integers(26); d = rng.integers(10)
                if (g == d).sum() >= MAXC:
                    continue
                g[a] = d
            s = score(g)
            if s >= cur or rng.random() < math.exp((s - cur) / Tt):
                f, cur = g, s
                if cur > best[0]:
                    best = (cur, f.copy())
        res.append(best)
        print("restart", r, round(best[0], 1), "".join(map(str, best[1])), classes(best[1]), round(time.time() - t0), "s", flush=True)
    res.sort(key=lambda x: -x[0])
    f = res[0][1]
    for ref, t in ad_tokens():
        print(" ", ref, " ".join(viterbi(f, [int(c) for c in xform(w)]) if "?" not in w else w for w in t))
