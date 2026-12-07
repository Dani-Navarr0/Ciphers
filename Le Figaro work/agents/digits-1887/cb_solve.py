"""Hypothesis B: straddling-checkerboard-like code: digits in PREF are row prefixes (prefix + digit = one letter),
other digits are single letters. Parse, relabel symbols as letters, run the CCT substitution annealer."""
import sys, time
from common import *

pref = sys.argv[1]
lang = sys.argv[2] if len(sys.argv) > 2 else "french"
passes = int(sys.argv[3]) if len(sys.argv) > 3 else 3
steps = int(sys.argv[4]) if len(sys.argv) > 4 else 600000
homo = len(sys.argv) > 5 and sys.argv[5] == "h"


def parse(w):
    out, i = [], 0
    while i < len(w):
        if w[i] in pref and i + 1 < len(w):
            out.append(w[i:i + 2]); i += 2
        else:
            out.append(w[i]); i += 1
    return out

data = ad_tokens()
syms = {}
texts = []
for ref, t in data:
    words = []
    for w in t:
        w = w.replace("?", "")
        p = parse(w)
        if len(sys.argv) > 6 and sys.argv[6] == "rev":
            p = p[::-1]
        for s in p:
            syms.setdefault(s, None)
        words.append(p)
    texts.append(words)
order = sorted(syms, key=lambda s: (len(s), s))
LET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
lab = {s: LET[i] for i, s in enumerate(order)}
print("symbols", len(order), " ".join("%s=%s" % (s, lab[s]) for s in order))
ltexts = [" ".join("".join(lab[s] for s in w) for w in words) for words in texts]
t0 = time.time()
best = F.solve(ltexts, language=lang, homophonic=homo, passes=passes, steps=steps, letters_only=True)
print("time", round(time.time() - t0, 1))
for fit, key, plains, alphabet in best[:3]:
    print("fit", round(fit, 1))
    print("  key:", " ".join("%s=%s" % (s, LET[key[alphabet.index(lab[s])]] if lab[s] in alphabet else "?") for s in order))
    for words, pl in zip(texts, plains):
        out, k = [], 0
        for w in words:
            out.append(pl[k:k + len(w)].lower()); k += len(w)
        print("   ", " ".join(out))
