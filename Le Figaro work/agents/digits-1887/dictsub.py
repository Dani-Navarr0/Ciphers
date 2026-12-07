"""Dictionary-driven simple substitution on a parsed symbol stream (word breaks kept).
Map symbols -> letters injectively (or not, flag 'multi'), score = sum log P(word) (unigram, domain+general)."""
import sys, math, time
import numpy as np
from common import *

pref = sys.argv[1] if len(sys.argv) > 1 else "6"
lang = sys.argv[2] if len(sys.argv) > 2 else "french"
restarts = int(sys.argv[3]) if len(sys.argv) > 3 else 5
steps = int(sys.argv[4]) if len(sys.argv) > 4 else 20000
mode = sys.argv[5] if len(sys.argv) > 5 else "inj"


def parse(w):
    out, i = [], 0
    while i < len(w):
        if w[i] in pref and i + 1 < len(w):
            out.append(w[i:i + 2]); i += 2
        else:
            out.append(w[i]); i += 1
    return out

data = ad_tokens()
parsed = [(ref, [parse(w) for w in t if "?" not in w]) for ref, t in data]
syms = sorted({s for _, ws in parsed for w in ws for s in w}, key=lambda s: (len(s), s))
sid = {s: i for i, s in enumerate(syms)}
NS = len(syms)
words = [[sid[s] for s in w] for _, ws in parsed for w in ws]

P = word_probs(domain_weight=0.5, lang=lang)
EPS = 1e-8
lex = {}
for w, p in P.items():
    lex.setdefault(len(w), {})[w] = p
# precompute per word token: candidate dictionary words with the same letter-repetition pattern
def pattern(seq):
    m = {}
    return tuple(m.setdefault(x, len(m)) for x in seq)
cands = []
for w in words:
    pat = pattern(w)
    L = len(w)
    lst = [(x, p) for x, p in lex.get(L, {}).items() if (mode != "inj" or pattern(x) == pat)]
    cands.append(lst)


def score(key):
    s = 0.0
    for w, lst in zip(words, cands):
        pl = "".join(key[c] for c in w)
        p = lex.get(len(w), {}).get(pl, 0.0)
        s += math.log(p + EPS)
    return s

LET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
results = []
t0 = time.time()
for r in range(restarts):
    rng = np.random.default_rng(r)
    if mode == "inj":
        perm = list(rng.permutation(26))
        key = [LET[perm[i]] for i in range(NS)]
        spare = [LET[perm[i]] for i in range(NS, 26)]
    else:
        key = [LET[rng.integers(26)] for _ in range(NS)]
        spare = []
    cur = score(key); best = (cur, key[:])
    for it in range(steps):
        T = 6.0 * (0.05 / 6.0) ** (it / steps)
        k2 = key[:]; sp2 = spare[:]
        if mode == "inj":
            a = rng.integers(NS)
            if spare and rng.random() < 0.3:
                b = rng.integers(len(spare)); k2[a], sp2[b] = sp2[b], k2[a]
            else:
                b = rng.integers(NS); k2[a], k2[b] = k2[b], k2[a]
        else:
            k2[rng.integers(NS)] = LET[rng.integers(26)]
        s = score(k2)
        if s >= cur or rng.random() < math.exp((s - cur) / T):
            key, spare, cur = k2, sp2, s
            if cur > best[0]:
                best = (cur, key[:])
    results.append(best)
    print("restart", r, round(best[0], 1), round(time.time() - t0), "s", flush=True)
results.sort(key=lambda x: -x[0])
for sc, key in results[:2]:
    print("score", round(sc, 1), " ".join("%s=%s" % (s, key[i]) for i, s in enumerate(syms)))
    for ref, t in data:
        out = []
        for w in t:
            if "?" in w:
                out.append(w); continue
            pl = "".join(key[sid[s]] for s in parse(w))
            out.append(pl if pl in P else pl.lower())
        print(" ", ref, " ".join(out))
