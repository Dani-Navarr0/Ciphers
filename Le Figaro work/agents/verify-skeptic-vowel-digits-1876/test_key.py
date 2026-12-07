"""Adversarial checks of the claimed Bonjour key (18760206-bonjour, 18760213-bonjour).

1. Claimed key: n-gram score and dictionary hits.
2. Structured rival keys: vowels A E I O U -> 1-5 in any order (120) x a run of 4 consecutive consonants
   -> 6-9 x a run of 4 consecutive consonants -> a-d. Rank the claimed key; repeat on shuffled ciphertext.
3. Free annealer (14 cipher symbols, injective, clear letters h j l m n fixed) on the real text, on each ad
   alone, and on shuffled text: do equally good n-gram readings appear?
"""
import itertools
import random
import sys
import time

sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
import ngram_scoring as ng

AD1 = "L5n83 92n2c M1a83 13a2 9 C5 2 m1 d3 j2 613b2 c c2 7h1am".split()
AD2 = "613b2ab e1ac454 c45j45a m38m".split()
CLEAR = set("hjlmn")
SYMS = list("123456789abcde")
CLAIM = dict(zip("123456789abcde", "AEIOUBCDFRSTVP"))

# Clear context around the tokens (scored with them, fixed).
LAYOUT = [("BONJOUR", None)] + [(None, t) for t in AD1] + \
         [("BONJOUR ECR VITE A P AMI", None)] + [(None, t) for t in AD2[:2]] + [("JE T A", None)] + \
         [(None, t) for t in AD2[2:]]

WORDS = F.words()
PREFIX = set()
for w in WORDS:
    for k in range(3, len(w)):
        PREFIX.add(w[:k])

M = F.model("french")
SC = M.scores


def dec_token(tok, key):
    out = []
    for ch in tok.lower():
        if ch in CLEAR:
            out.append(ch.upper())
        else:
            out.append(key.get(ch, "?"))
    return "".join(out)


def full_text(key, layout=LAYOUT):
    parts = []
    for clear, tok in layout:
        parts.append(clear if clear else dec_token(tok, key))
    return " ".join(parts)


def ngram(key, layout=LAYOUT):
    codes = ng.text_to_codes(full_text(key, layout).replace("?", ""))
    return ng.ngram_total(codes, SC, 5) / max(1, len(codes) - 4)


def hits(key, toks):
    exact = pref = 0
    for t in toks:
        p = dec_token(t, key)
        if "?" in p:
            continue
        if p in WORDS and len(p) >= 2:
            exact += 1
        elif len(p) >= 3 and p in PREFIX:
            pref += 1
    return exact, pref


ALLTOK = AD1 + AD2
n_cipher = sum(1 for t in ALLTOK for c in t.lower() if c not in CLEAR)
n_clear = sum(1 for t in ALLTOK for c in t.lower() if c in CLEAR)
print("enciphered tokens:", len(ALLTOK), " cipher symbols:", n_cipher, " clear letters inside tokens:", n_clear)
from collections import Counter
print("symbol counts:", sorted(Counter(c for t in ALLTOK for c in t.lower() if c not in CLEAR).items()))

print("\n== 1. claimed key ==")
print(full_text(CLAIM))
print("ngram/letter %.1f   hits(exact,prefix) %s" % (ngram(CLAIM), hits(CLAIM, ALLTOK)))
for t in ALLTOK:
    print(" ", t, dec_token(t, CLAIM))

# ---------- 2. structured rivals ----------
CONS = [c for c in "BCDFGHJKLMNPQRSTVWXYZ"]
RUNS = [CONS[i:i + 4] for i in range(len(CONS) - 3)]


def structured_keys():
    for vp in itertools.permutations("AEIOU"):
        for r1 in RUNS:
            for r2 in RUNS:
                if set(r1) & set(r2):
                    continue
                k = dict(zip("12345", vp))
                k.update(zip("6789", r1))
                k.update(zip("abcd", r2))
                yield k


def rank_structured(toks, label):
    t0 = time.time()
    res = []
    for k in structured_keys():
        e, p = hits(k, toks)
        res.append((2 * e + p, e, p, "".join(k[s] for s in "123456789abcd")))
    res.sort(reverse=True)
    print(f"[{label}] {len(res)} structured keys, {time.time() - t0:.1f}s; top 5:")
    for r in res[:5]:
        print("   ", r)
    return res


print("\n== 2. structured rival keys (score = 2*exact + prefix; tokens with 'e' skipped) ==")
real = rank_structured(ALLTOK, "real")
claim_str = "AEIOUBCDFRSTV"
pos = [i for i, r in enumerate(real) if r[3] == claim_str]
print("claimed key rank:", pos[0] + 1 if pos else None, real[pos[0]] if pos else None)


def shuffled(toks, rng):
    syms = [c for t in toks for c in t.lower() if c not in CLEAR]
    rng.shuffle(syms)
    it = iter(syms)
    out = []
    for t in toks:
        out.append("".join(c if c.lower() in CLEAR else next(it) for c in t.lower()))
    return out


rng = random.Random(1)
tops = []
for i in range(8):
    sh = shuffled(ALLTOK, rng)
    r = rank_structured(sh, f"shuffle {i}")
    tops.append(r[0][0])
print("best structured score on shuffles:", tops, " real best:", real[0][0])

# ---------- 3. free annealer ----------
LETTERS = [c for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" if c.lower() not in CLEAR]


def anneal(layout, syms, steps=60000, seed=0):
    r = random.Random(seed)
    pool = LETTERS[:]
    r.shuffle(pool)
    key = dict(zip(syms, pool))
    unused = pool[len(syms):]
    cur = ngram(key, layout)
    best, bkey = cur, dict(key)
    T0 = 6.0
    for s in range(steps):
        T = T0 * (1 - s / steps) + 0.05
        a = r.choice(syms)
        if r.random() < 0.5 and unused:
            j = r.randrange(len(unused))
            old = key[a]
            key[a], unused[j] = unused[j], old
            new = ngram(key, layout)
            if new >= cur or r.random() < pow(2.718, (new - cur) / T):
                cur = new
            else:
                unused[j], key[a] = key[a], old
        else:
            b = r.choice(syms)
            if a == b:
                continue
            key[a], key[b] = key[b], key[a]
            new = ngram(key, layout)
            if new >= cur or r.random() < pow(2.718, (new - cur) / T):
                cur = new
            else:
                key[a], key[b] = key[b], key[a]
        if cur > best:
            best, bkey = cur, dict(key)
    return best, bkey


def syms_of(layout):
    return sorted({c for _, t in layout if t for c in t.lower() if c not in CLEAR})


def run(layout, label, restarts=3, steps=60000):
    t0 = time.time()
    syms = syms_of(layout)
    out = []
    for s in range(restarts):
        out.append(anneal(layout, syms, steps, seed=s))
    out.sort(key=lambda x: -x[0])
    b, k = out[0]
    toks = [t for _, t in layout if t]
    print(f"[{label}] best ngram {b:.1f} (claimed key {ngram(CLAIM, layout):.1f}) hits {hits(k, toks)} "
          f"vs claimed {hits(CLAIM, toks)}  {time.time() - t0:.0f}s")
    print("    ", " ".join(dec_token(t, k) for t in toks))
    print("     key:", " ".join(f"{s}={k[s]}" for s in syms))
    return b


print("\n== 3. free annealer (n-gram) ==")
run(LAYOUT, "both ads")
L1 = [x for x in LAYOUT if x[1] in AD1 or x[0] == "BONJOUR"][:len(AD1) + 1]
L2 = [("BONJOUR ECR VITE A P AMI", None)] + [(None, t) for t in AD2[:2]] + [("JE T A", None)] + [(None, t) for t in AD2[2:]]
run(L1, "ad 1 alone")
run(L2, "ad 2 alone")
rng = random.Random(7)
for i in range(3):
    sh = shuffled(ALLTOK, rng)
    it = iter(sh)
    lay = [(c, next(it) if t else None) if t else (c, None) for c, t in LAYOUT]
    run(lay, f"shuffle {i}", restarts=2)
