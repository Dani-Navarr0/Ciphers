"""Fill unknown cipher letters so that the plaintext segments into French words (DP over a word list).
python segfill.py PATTERN unknowns   e.g.  "AVECU{e}ES{r}{y}TVENA{y}SPORTUGAL" ery"""
import sys, re, math, itertools
from collections import Counter
from lib import *

NORM = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\N-grams\N-gram normalization"
text = open(NORM + "\\French normalization.txt", encoding="utf-8", errors="replace").read()
freq = Counter(re.findall(r"[A-Z]+", F.strip_accents(text).upper()))
tot = sum(freq.values())
cost = {w: -math.log(n / tot) for w, n in freq.items() if len(w) > 1 or w in ("A", "Y")}
maxlen = 15


def seg(s):
    n = len(s)
    best = [0.0] + [1e9] * n
    back = [0] * (n + 1)
    for i in range(1, n + 1):
        for j in range(max(0, i - maxlen), i):
            w = s[j:i]
            c = cost.get(w)
            if c is None:
                c = 25.0 + 6.0 * len(w)   # unknown chunk
            if best[j] + c < best[i]:
                best[i] = best[j] + c
                back[i] = j
    words = []
    i = n
    while i > 0:
        words.append(s[back[i]:i])
        i = back[i]
    return best[n], " ".join(reversed(words))


pat = sys.argv[1]
unk = list(sys.argv[2])
res = []
for combo in itertools.product("ABCDEFGHIJKLMNOPQRSTUVXYZ", repeat=len(unk)):
    s = pat
    for u, v in zip(unk, combo):
        s = s.replace("{" + u + "}", v)
    c, w = seg(s)
    res.append((c, " ".join(f"{u}={v}" for u, v in zip(unk, combo)), w))
res.sort()
for r in res[:25]:
    print(f"{r[0]:7.1f} {r[1]}  {r[2]}")
