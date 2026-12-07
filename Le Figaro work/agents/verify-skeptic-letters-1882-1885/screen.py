"""Corpus-wide multiplicity check: for every ad, take the tokens (len>=2) that are not French words or
prefixes in clear, and find the best of 51 simple keys (Caesar 25/26, Atbash 25/26). How many ads reach
the level of the claimed ones? (Shows the false-positive rate of 'a simple key reads some words'.)
Score = letters in tokens that decode to a French word (len 2: word only; len>=3: word or prefix)."""
import json
import re
import unicodedata

A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def strip(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


fr = [strip(w.strip()).upper() for w in open(
    r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\french.txt",
    encoding="utf-8")][:30000]
WORDS = set(w for w in fr if w.isalpha())
PREF = set(w[:i] for w in WORDS for i in range(3, len(w)))


def mk():
    ks = []
    for s in range(1, 25):
        ks.append(("C25%+d" % s, lambda t, s=s: "".join(A25[(A25.index(c) - s) % 25] if c in A25 else "?" for c in t)))
    for s in range(1, 26):
        ks.append(("C26%+d" % s, lambda t, s=s: "".join(A26[(A26.index(c) - s) % 26] for c in t)))
    ks.append(("Atb25", lambda t: "".join(A25[24 - A25.index(c)] if c in A25 else "?" for c in t)))
    ks.append(("Atb26", lambda t: "".join(A26[25 - A26.index(c)] for c in t)))
    return ks


KEYS = mk()


def ok(d):
    if "?" in d:
        return False
    return d in WORDS if len(d) <= 2 else (d in WORDS or d in PREF)


corpus = json.load(open(r"C:\Users\daniel.navarro\Documents\Figaro_work\corpus.json", encoding="utf-8"))
rows = []
for ad in corpus:
    T = [t.upper() for t in re.findall(r"[A-Za-z]+", strip(ad["ct"]))]
    T = [t for t in T if len(t) >= 2 and t not in WORDS and t not in PREF]
    tot = sum(map(len, T))
    if tot < 6:
        continue
    best = max(((sum(len(t) for t in T if ok(f(t))), n) for n, f in KEYS))
    long_hits = sum(1 for t in T if len(t) >= 4 and ok(dict(KEYS)[best[1]](t)))
    rows.append((best[0] / tot, best[0], tot, long_hits, best[1], ad["ref"],
                 " ".join(dict(KEYS)[best[1]](t) for t in T)[:110]))
rows.sort(reverse=True)
print("ads screened:", len(rows))
for r in rows:
    if r[0] >= 0.5 and r[1] >= 8:
        print("%.2f %3d/%3d long=%d %-7s %-16s %s" % r)
