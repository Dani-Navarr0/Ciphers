"""Skeptic check 2: is the R1879 key fitted to noise?
(a) parse every enciphered word with the prefix rule into code symbols; count symbols, words, dictionary rate;
(b) rival keys: every pair swap of the claimed key -> dictionary-word rate and 5-gram score;
(c) blind annealer (CCT C engine) on the parsed symbols, relabelled to arbitrary letters: does it find the same key?
(d) the same annealer on the shuffled symbol stream (noise baseline), and on single ads.
"""
import random, re, sys, itertools
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\R1879")
import figlib as F
from solve_R1879 import ADS

CODES = [str(d) for d in "12356789"] + ["0" + d for d in "123456789"] + ["001", "002", "003"]
CLAIM = dict(zip(CODES, "CDABOIFE" + "GJLMNPQRS" + "TUV"))


def parse(g):
    out, i = [], 0
    while i < len(g):
        if g[i].isalpha():
            out.append(g[i].lower()); i += 1; continue
        n = 1 if g[i] != "0" else (2 if g[i + 1] != "0" else 3)
        out.append(g[i:i + n]); i += n
    return out


ads = {}
for ref, t in ADS.items():
    words = []
    for p in re.split(r"(\{[^}]*\})", t):
        if p.startswith("{") or not p.strip():
            continue
        words += [parse(w.replace("+", "")) for w in p.split()]
    ads[ref] = words

allwords = [w for ws in ads.values() for w in ws]
nsym = sum(len(w) for w in allwords)
ncode = sum(1 for w in allwords for s in w if s in CLAIM)
print("enciphered words", len(allwords), " symbols (incl. clear h/x)", nsym, " code symbols", ncode)


def dec(w, key):
    return "".join(key.get(s, s.upper()) for s in w)


def wordrate(key):
    ok = sum(1 for w in allwords if F.is_word(dec(w, key)))
    return ok / len(allwords)


def ngram(key):
    return F.score("".join(dec(w, key) for w in allwords))


base_wr, base_ng = wordrate(CLAIM), ngram(CLAIM)
print(f"claimed key: dictionary words {base_wr:.3f}, 5-gram {base_ng:.1f}")
bad = [dec(w, CLAIM) for w in allwords if not F.is_word(dec(w, CLAIM))]
print("non-dictionary words under the claimed key:", bad)

# (b) rival keys: swap two code assignments, or replace one letter by an unused letter
letters_used = set(CLAIM.values())
unused = [c for c in F.ALPHA if c not in letters_used]
rivals = []
for a, b in itertools.combinations(CODES, 2):
    k = dict(CLAIM); k[a], k[b] = k[b], k[a]
    rivals.append((wordrate(k), ngram(k), f"swap {a}:{CLAIM[a]}<->{b}:{CLAIM[b]}"))
for a in CODES:
    for u in unused:
        k = dict(CLAIM); k[a] = u
        rivals.append((wordrate(k), ngram(k), f"{a}:{CLAIM[a]}->{u}"))
rivals.sort(reverse=True)
print("best rival keys (word rate, 5-gram):")
for r in rivals[:8]:
    print("  %.3f %.1f %s" % r)
print("rivals with word rate >= claimed:", sum(1 for r in rivals if r[0] >= base_wr), "of", len(rivals))

# (c) blind annealer: relabel each symbol with an arbitrary capital letter
syms = sorted({s for w in allwords for s in w})
rng = random.Random(7)
labels = rng.sample(F.ALPHA, len(syms))
lab = dict(zip(syms, labels))
inv = {v: k for k, v in lab.items()}


def texts_of(refs):
    return [" ".join("".join(lab[s] for s in w) for w in ads[r]) for r in refs]


def report(best, refs, title):
    fit, key, plains, alphabet = best[0]
    agree = 0
    for i, sym in enumerate(alphabet):
        s = inv.get(sym)
        if s in CLAIM and F.ALPHA[key[i]] == CLAIM[s]:
            agree += 1
    print(f"{title}: fitness {fit:.1f}; key agrees with claim on {agree} of {sum(1 for a in alphabet if inv.get(a) in CLAIM)} code symbols")
    for p in plains[:4]:
        print("    ", p[:90])


refs = list(ads)
best = F.solve(texts_of(refs), language="french", passes=3, steps=600_000, letters_only=True, seed=11)
report(best, refs, "ALL 19 ADS blind")

# (d) noise baseline: shuffle the symbol stream over all ads, keep lengths
stream = [s for w in allwords for s in w]
rng.shuffle(stream)
sh, i = [], 0
for r in refs:
    n = sum(len(w) for w in ads[r])
    sh.append("".join(lab[s] for s in stream[i:i + n])); i += n
bn = F.solve(sh, language="french", passes=3, steps=600_000, letters_only=True, seed=11)
print(f"SHUFFLED stream: fitness {bn[0][0]:.1f}")
for p in bn[0][2][:4]:
    print("    ", p[:90])
