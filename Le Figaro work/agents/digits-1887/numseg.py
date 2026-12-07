"""Hypothesis C: letters written as their (shifted) alphabet numbers, concatenated without separators.
For each offset k and direction, segment each token into valid numbers and look up dictionary words."""
from common import *

P = word_probs(domain_weight=0.5)
toks = [w for ref, t in ad_tokens() for w in t if "?" not in w]
utoks = sorted(set(toks), key=toks.index)


def segs(t, valid):
    if not t:
        yield []
        return
    for L in (1, 2):
        if len(t) >= L:
            n = t[:L]
            if L == 2 and n[0] == "0":
                continue
            if n in valid:
                for rest in segs(t[L:], valid):
                    yield [valid[n]] + rest

res = []
for alpha_name, alpha in (("26", "ABCDEFGHIJKLMNOPQRSTUVWXYZ"), ("25", "ABCDEFGHIJKLMNOPQRSTUVXYZ")):
    for direction in (1, -1):
        for k in range(0, 40):
            valid = {}
            for i, c in enumerate(alpha if direction == 1 else alpha[::-1]):
                n = (i + k)
                if n < 100:
                    valid[str(n)] = c
            matched, segable, score, ex = 0, 0, 0.0, []
            for t in utoks:
                cands = ["".join(s) for s in segs(t, valid)]
                if cands:
                    segable += toks.count(t)
                words = sorted(((P.get(c, 0), c) for c in cands if c in P), reverse=True)
                if words:
                    matched += toks.count(t)
                    ex.append(t + "=" + words[0][1])
            res.append((matched, segable, alpha_name, direction, k, ex[:12]))
res.sort(key=lambda r: -r[0])
for r in res[:10]:
    print(r)
print("tokens", len(toks))
