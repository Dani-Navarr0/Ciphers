"""K2K: digits = vowels, consonants in clear (and tried with shifts). Try every assignment of the
digits 2 3 4 5 7 to vowels a e i o u (and y), count dictionary words in several languages."""
import itertools, re, sys
sys.stdout.reconfigure(encoding="utf-8")
D = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries"
langs = ["spanish", "italian", "portuguese", "french"]
W = {}
for l in langs:
    W[l] = set(x.strip() for x in open(D + "\\" + l + ".txt", encoding="utf-8", errors="replace") if x.strip())
ct = "q72n3s g3n3s t2nch d5v4r3rt5 h333m f57 er27 3mb42s5".split()
digits = "23457"
res = []
for perm in itertools.permutations("aeiouy", 5):
    m = dict(zip(digits, perm))
    for shift in [0]:
        words = ["".join(m.get(c, c) for c in w) for w in ct]
        for l in langs:
            sc = sum(len(w) for w in words if w in W[l])
            res.append((sc, l, perm, " ".join(words)))
res.sort(reverse=True)
for r in res[:25]:
    print(r)
