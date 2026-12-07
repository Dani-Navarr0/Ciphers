"""Hypothesis E: letters numbered 0..25 (or base..base+25) in a KEYED order, numbers concatenated without
separators inside a word. Score = log P(digit string) summed over all segmentations (trigram letter model)."""
import sys, math, time, re
import numpy as np
from common import *

lang = sys.argv[1] if len(sys.argv) > 1 else "french"
restarts = int(sys.argv[2]) if len(sys.argv) > 2 else 3
steps = int(sys.argv[3]) if len(sys.argv) > 3 else 8000
base = int(sys.argv[4]) if len(sys.argv) > 4 else 0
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
toks = [w for ref, t in ad_tokens() for w in t if "?" not in w]
NUMS = list(range(base, base + 26))


VARIANT = os.environ.get("NUMVAR", "rev")
def code_of(n):
    s = str(n)
    if VARIANT == "rev" and len(s) == 2:
        s = s[::-1]
    return s
CODE2NUM = {code_of(n): n for n in NUMS}


def seg_options(t):
    """for each start position: list of (length, number)"""
    opts = []
    for i in range(len(t)):
        o = []
        if t[i] in CODE2NUM:
            o.append((1, CODE2NUM[t[i]]))
        if i + 1 < len(t) and t[i:i + 2] in CODE2NUM:
            o.append((2, CODE2NUM[t[i:i + 2]]))
        opts.append(o)
    return opts
TOK = [(t, seg_options(t)) for t in toks]


def score(inv, detail=False):
    """inv[number] = letter index or -1"""
    tot = 0.0
    for t, opts in TOK:
        L = len(t)
        alpha = [None] * (L + 1)
        a0 = np.zeros((27, 27)); a0[26, 26] = 1.0
        alpha[0] = a0
        logsc = [0.0] * (L + 1)
        for i in range(L):
            if alpha[i] is None:
                continue
            for ln, num in opts[i]:
                if i + ln > L:
                    continue
                c = inv.get(num, -1)
                if c < 0:
                    continue
                v = (alpha[i] * T[:, :, c]).sum(0)
                if alpha[i + ln] is None:
                    alpha[i + ln] = np.zeros((27, 27))
                alpha[i + ln][:, c] += v
            # normalise later positions lazily: keep raw (short tokens, no underflow)
        if alpha[L] is None:
            tot += -60.0
            continue
        e = (alpha[L] * TE).sum()
        tot += math.log(max(e, 1e-300))
    return tot


def best_parse(inv, t):
    opts = seg_options(t)
    L = len(t)
    best = {0: {(26, 26): (0.0, "")}}
    for i in range(L):
        if i not in best:
            continue
        for ln, num in opts[i]:
            if i + ln > L or num not in inv:
                continue
            c = inv[num]
            for (a, b), (lp, s) in best[i].items():
                v = lp + math.log(T[a, b, c])
                d = best.setdefault(i + ln, {})
                if (b, c) not in d or d[(b, c)][0] < v:
                    d[(b, c)] = (v, s + chr(65 + c))
    if L not in best:
        return t
    return max(((lp + math.log(TE[a, b]), s) for (a, b), (lp, s) in best[L].items()))[1]

if __name__ == "__main__":
    t0 = time.time()
    res = []
    for r in range(restarts):
        rng = np.random.default_rng(seed0 + r)
        perm = list(rng.permutation(26))  # perm[k] = letter for number NUMS[k]
        inv = {NUMS[k]: perm[k] for k in range(26)}
        cur = score(inv); best = (cur, dict(inv))
        for it in range(steps):
            Tt = 10.0 * (0.3 / 10.0) ** (it / steps)
            a, b = rng.integers(26, size=2)
            inv2 = dict(inv)
            inv2[NUMS[a]], inv2[NUMS[b]] = inv[NUMS[b]], inv[NUMS[a]]
            s = score(inv2)
            if s >= cur or rng.random() < math.exp((s - cur) / Tt):
                inv, cur = inv2, s
                if cur > best[0]:
                    best = (cur, dict(inv))
        res.append(best)
        print("restart", r, round(best[0], 1), " ".join("%d=%s" % (n, chr(65 + best[1][n])) for n in NUMS), round(time.time() - t0), "s", flush=True)
    res.sort(key=lambda x: -x[0])
    inv = res[0][1]
    for ref, t in ad_tokens():
        print(" ", ref, " ".join(best_parse(inv, w) if "?" not in w else w for w in t))
