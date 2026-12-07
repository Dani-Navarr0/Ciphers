"""Skeptic test for the 'Simple keys' 1882-1884 claim.
For each ad: decode the claimed enciphered tokens with every simple key (Caesar 1..24 on 25 letters
without W, Caesar 1..25 on 26 letters, Atbash 25, Atbash 26) and count the letters explained
(token decodes to a French word, or for length>=3 to a prefix of a French word = abbreviation).
Null model: same token lengths, tokens drawn at random from cipher-looking tokens of the corpus
(tokens that are not French words/prefixes in clear), best key over all 51 keys.
"""
import json
import random
import re
import sys
import unicodedata

A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
NTOP = int(sys.argv[1]) if len(sys.argv) > 1 else 30000


def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


fr = [strip(w.strip()).upper() for w in open(
    r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\french.txt",
    encoding="utf-8")][:NTOP]
WORDS = set(w for w in fr if w.isalpha())
PREF = set()
for w in WORDS:
    for i in range(3, len(w)):
        PREF.add(w[:i])


def keys():
    ks = []
    for s in range(1, 25):
        ks.append(("C25%+d" % s, lambda t, s=s: "".join(A25[(A25.index(c) - s) % 25] if c in A25 else "?" for c in t)))
    for s in range(1, 26):
        ks.append(("C26%+d" % s, lambda t, s=s: "".join(A26[(A26.index(c) - s) % 26] for c in t)))
    ks.append(("Atb25", lambda t: "".join(A25[24 - A25.index(c)] if c in A25 else "?" for c in t)))
    ks.append(("Atb26", lambda t: "".join(A26[25 - A26.index(c)] for c in t)))
    return ks


KEYS = keys()


def ok(d):
    if "?" in d:
        return False
    if len(d) <= 2:
        return d in WORDS
    return d in WORDS or d in PREF


def score(tokens, f):
    return sum(len(t) for t in tokens if ok(f(t)))


def best(tokens):
    res = sorted(((score(tokens, f), name) for name, f in KEYS), reverse=True)
    return res


corpus = json.load(open(r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json", encoding="utf-8"))
CLAIM = {
    "18820406": ["jqfqu", "lux", "j"],
    "18820413": ["qlef", "uxhqh"],
    "18820418": ["ke", "jz", "lq", "jnefk", "zdzl"],
    "18840520-AZ15": ["dvlj", "R", "Navff", "hgmj", "Egkrjl"],
    "18840806-ArH": ["gpvx", "bmmfs", "nfsdsf"],
    "18830725": ["Aszhvemx", "ehvixxi", "azkzi"],
}
EXCL = set(CLAIM) | {"18801203-EFGH", "18801125-7", "18811016-J"}
pool = {}
for ad in corpus:
    if ad["ref"] in EXCL:
        continue
    for t in re.findall(r"[A-Za-z]+", strip(ad["ct"])):
        T = t.upper()
        if len(T) >= 2 and T not in WORDS and T not in PREF:
            pool.setdefault(len(T), []).append(T)
print("pool sizes", {k: len(v) for k, v in sorted(pool.items())})

rng = random.Random(1)
N = int(sys.argv[2]) if len(sys.argv) > 2 else 2000
for ref, toks in CLAIM.items():
    T = [t.upper() for t in toks]
    T = [t for t in T if len(t) >= 2]  # single letters excluded from the test (any key gives a letter)
    b = best(T)
    obs = b[0][0]
    tot = sum(len(t) for t in T)
    print("\n", ref, T, "total letters", tot)
    for sc, name in b[:5]:
        f = dict(KEYS)[name]
        print("   %-7s %2d  %s" % (name, sc, " ".join(f(t) for t in T)))
    ge = 0
    ge_full = 0
    for _ in range(N):
        R = [rng.choice(pool[len(t)]) for t in T]
        m = max(score(R, f) for _, f in KEYS)
        ge += m >= obs
        ge_full += m >= tot
    print("   null: P(best key explains >= %d letters) = %.4f ; P(all %d) = %.4f" % (obs, ge / N, tot, ge_full / N))

# Joint Atbash group (one key for 3 ads)
G = [t.upper() for r in ("18820406", "18820413", "18820418") for t in CLAIM[r] if len(t) >= 2]
b = best(G)
print("\nAtbash group joint", G, "total", sum(map(len, G)))
for sc, name in b[:4]:
    print("   %-7s %2d" % (name, sc))
obs = b[0][0]
ge = 0
for _ in range(N):
    R = [rng.choice(pool[len(t)]) for t in G]
    ge += max(score(R, f) for _, f in KEYS) >= obs
print("   null joint P(>= %d) = %.4f" % (obs, ge / N))
