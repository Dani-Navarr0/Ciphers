"""Vigenere / Beaufort with short keys restarting at each word (or running across words):
count dictionary words among the enciphered tokens of each ad.
usage: python vig_words.py REF maxlen"""
import itertools
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from screen1 import ADS, A26, A25

W = F.words()
ref = sys.argv[1]
maxlen = int(sys.argv[2])
toks = ADS[ref].split()
res = []
for alpha in (A26, A25):
    n = len(alpha)
    if any(ch not in alpha for t in toks for ch in t.upper()):
        continue
    idx = [[alpha.index(ch) for ch in t.upper()] for t in toks]
    for L in range(1, maxlen + 1):
        for key in itertools.product(range(n), repeat=L):
            for mode in ("vig", "beau", "vig-run", "beau-run"):
                pos = 0
                words = []
                score = 0
                for t in idx:
                    if not mode.endswith("run"):
                        pos = 0
                    w = []
                    for c in t:
                        k = key[pos % L]
                        w.append(alpha[(c - k) % n] if mode.startswith("vig") else alpha[(k - c) % n])
                        pos += 1
                    w = "".join(w)
                    words.append(w)
                    if w in W and len(w) >= 2:
                        score += len(w)
                res.append((score, n, mode, "".join(alpha[k] for k in key), " ".join(words)))
res.sort(key=lambda r: -r[0])
for r in res[:25]:
    print(*r)
