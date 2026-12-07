"""Length-weighted version of the structured-rival test, 50 shuffles.
score = sum of lengths of tokens (len>=3) that are words, + sum of lengths of tokens (len>=4) that are a
prefix of a word (abbreviations). Tokens holding 'e' are skipped."""
import random
import sys
import time

sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-skeptic-vowel-digits-1876")
import io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    src = open(r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\verify-skeptic-vowel-digits-1876\test_key.py").read()
    src = src.split("print(\"\\n== 1. claimed key ==\")")[0]
    exec(src)

def shuffled(toks, rng):
    syms = [c for t in toks for c in t.lower() if c not in CLEAR]
    rng.shuffle(syms)
    it = iter(syms)
    return ["".join(c if c.lower() in CLEAR else next(it) for c in t.lower()) for t in toks]


CONS = list("BCDFGHJKLMNPQRSTVWXYZ")
RUNS = [CONS[i:i + 4] for i in range(len(CONS) - 3)]
import itertools


def keys():
    for vp in itertools.permutations("AEIOU"):
        for r1 in RUNS:
            for r2 in RUNS:
                if set(r1) & set(r2):
                    continue
                k = dict(zip("12345", vp)); k.update(zip("6789", r1)); k.update(zip("abcd", r2))
                yield k


KEYS = list(keys())


def wscore(k, toks):
    s = 0
    for t in toks:
        p = dec_token(t, k)
        if "?" in p:
            continue
        if len(p) >= 3 and p in WORDS:
            s += len(p)
        elif len(p) >= 4 and p in PREFIX:
            s += len(p)
    return s


def best(toks):
    return max((wscore(k, toks), "".join(k[c] for c in "123456789abcd")) for k in KEYS)


t0 = time.time()
real = best(ALLTOK)
claim = wscore(CLAIM, ALLTOK)
print("real best", real, " claimed key score", claim)
rng = random.Random(11)
sh = [best(shuffled(ALLTOK, rng))[0] for _ in range(50)]
sh.sort()
print("50 shuffles best scores:", sh)
print("shuffles >= real:", sum(1 for x in sh if x >= real[0]), f" ({time.time() - t0:.0f}s)")
# Same with only ad 1 tokens
r1 = best(AD1)
sh1 = sorted(best(shuffled(AD1, rng))[0] for _ in range(30))
print("ad1 real best", r1, " 30 shuffles:", sh1)
