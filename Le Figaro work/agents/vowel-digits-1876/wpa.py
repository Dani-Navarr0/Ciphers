"""Word-pattern attack for one simple-substitution key over a set of tokens.
python wpa.py [--case] [--min N] TOKEN ...   -> best consistent assignments (tokens may stay unread)."""
import sys
from collections import defaultdict
from common import load_words

W = load_words()
case = "--case" in sys.argv
args = sys.argv[1:]
minlen = 4
if "--min" in args:
    minlen = int(args[args.index("--min") + 1])
toks = [a for a in args if not a.startswith("--") and not a.isdigit() or (a.isdigit() and len(a) > 3)]
toks = [t if case else t.lower() for t in toks if not t.startswith("--")]


def pat(s):
    m = {}
    return tuple(m.setdefault(c, len(m)) for c in s)


bypat = defaultdict(list)
for w in W:
    bypat[pat(w)].append(w)
cands = {t: bypat.get(pat(t), []) for t in toks}
long_toks = sorted([t for t in toks if len(t) >= minlen and cands[t]], key=lambda t: len(cands[t]))
short = [t for t in toks if t not in long_toks]
print("candidates:", {t: len(cands[t]) for t in toks})

best = []


def consistent(m, inv, t, w):
    add = []
    for c, x in zip(t, w):
        if c in m:
            if m[c] != x:
                return None
        elif x in inv and inv[x] != c:
            return None
        else:
            if c not in [a for a, _ in add]:
                add.append((c, x))
    return add


def rec(i, m, inv, reads, score):
    global best
    if i == len(long_toks):
        # bonus: how many short tokens become words
        sb = 0
        for t in short:
            if all(c in m for c in t) and "".join(m[c] for c in t) in W:
                sb += len(t)
        best.append((score + sb, dict(m), list(reads)))
        return
    t = long_toks[i]
    # option: leave unread
    rec(i + 1, m, inv, reads + [(t, "?")], score)
    for w in cands[t]:
        add = consistent(m, inv, t, w)
        if add is None:
            continue
        for c, x in add:
            m[c] = x
            inv[x] = c
        rec(i + 1, m, inv, reads + [(t, w)], score + len(t))
        for c, x in add:
            del m[c]
            del inv[x]


rec(0, {}, {}, [], 0)
best.sort(key=lambda r: -r[0])
seen = set()
n = 0
for sc, m, reads in best:
    key = tuple(sorted(m.items()))
    if key in seen:
        continue
    seen.add(key)
    shorts = " ".join(f"{t}={''.join(m.get(c, '?') for c in t)}" for t in short)
    print(sc, " ".join(f"{t}={w}" for t, w in reads), "|", shorts)
    n += 1
    if n > 25:
        break
