"""18781126: straddling-checkerboard parses (1 or 2 prefix digits; prefix + digit = one letter,
other digits single letters; R1879-style 0/00 escape too) + free-key annealing (exploratory only:
a free key on ~30 letters is NOT proof)."""
import itertools
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

ct = "045091300108295821732161640293202610328181045902"
SYM = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"


def parse(s, prefixes, escape3=False):
    out, i = [], 0
    while i < len(s):
        c = s[i]
        if c in prefixes:
            if i + 1 >= len(s):
                return None
            if escape3 and s[i + 1] == c and i + 2 < len(s):
                out.append(s[i:i + 3]); i += 3
            else:
                out.append(s[i:i + 2]); i += 2
        else:
            out.append(c); i += 1
    return out


cands = []
for n in (1, 2):
    for pre in itertools.combinations("0123456789", n):
        for e3 in ((False, True) if n == 1 else (False,)):
            toks = parse(ct, set(pre), e3)
            if toks is None:
                continue
            cands.append((pre, e3, toks))
print(len(cands), "parses")
res = []
for pre, e3, toks in cands:
    codes = sorted(set(toks))
    m = {c: SYM[i] for i, c in enumerate(codes)}
    text = "".join(m[t] for t in toks)
    best = F.solve([text], language="french", homophonic=False, passes=2, steps=200_000, case_sensitive=True,
                   letters_only=True)
    fit, key, plains, alpha = best[0]
    res.append((fit, pre, e3, len(toks), len(codes), plains[0]))
    print(round(fit, 1), pre, e3, len(toks), len(codes), plains[0], flush=True)
res.sort(reverse=True)
print("---- best")
for r in res[:10]:
    print(r)
