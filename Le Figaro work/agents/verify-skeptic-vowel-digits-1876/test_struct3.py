"""Structured-rival test with the CCT French word list (Dictionaries/french.txt, 90k words).
score = sum of lengths of tokens that are French words (len>=2) + lengths of tokens (len>=4) that are a
proper prefix of a French word (abbreviation). Tokens holding 'e' skipped. 50 shuffles of the symbols."""
import itertools, random, sys, io, contextlib, time
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    src = open("test_key.py").read().split('print("\n== 1. claimed key ==")')[0]
    exec(src)
FR = [w.strip().upper() for w in open(r"C:/Users/daniel.navarro/Documents/Cipher-Cracker-Toolkit-CCT-/Dictionaries/french.txt", encoding="utf-8")]
FR = [w for w in FR if w.isalpha()]
for N in (20000, 90731):
    W = set(FR[:N])
    P = set(w[:k] for w in W for k in range(4, len(w)))
    def ws(k, toks):
        s = 0
        for t in toks:
            p = dec_token(t, k)
            if "?" in p: continue
            if len(p) >= 2 and p in W: s += len(p)
            elif len(p) >= 4 and p in P: s += len(p)
        return s
    CONS = list("BCDFGHJKLMNPQRSTVWXYZ"); RUNS = [CONS[i:i+4] for i in range(len(CONS)-3)]
    KEYS = []
    for vp in itertools.permutations("AEIOU"):
        for r1 in RUNS:
            for r2 in RUNS:
                if set(r1) & set(r2): continue
                k = dict(zip("12345", vp)); k.update(zip("6789", r1)); k.update(zip("abcd", r2)); KEYS.append(k)
    def best(toks):
        return sorted(((ws(k, toks), "".join(k[c] for c in "123456789abcd")) for k in KEYS), reverse=True)[:3]
    def shuffled(toks, rng):
        syms = [c for t in toks for c in t.lower() if c not in CLEAR]; rng.shuffle(syms); it = iter(syms)
        return ["".join(c if c.lower() in CLEAR else next(it) for c in t.lower()) for t in toks]
    t0 = time.time()
    print(f"--- top {N} French words ---")
    print("real top3:", best(ALLTOK), " claimed:", ws(CLAIM, ALLTOK))
    print("claimed reading:", " ".join(dec_token(t, CLAIM) + ("/W" if dec_token(t, CLAIM) in W else "/P" if dec_token(t, CLAIM) in P else "") for t in ALLTOK))
    rng = random.Random(5)
    sh = sorted(best(shuffled(ALLTOK, rng))[0][0] for _ in range(50))
    print("50 shuffles best:", sh, f"({time.time()-t0:.0f}s)")
    print("ad1 real top3:", best(AD1))
    sh1 = sorted(best(shuffled(AD1, rng))[0][0] for _ in range(30))
    print("ad1 30 shuffles best:", sh1)
