"""Periodic polyalphabetic tests: every key of length 1..4 (Vigenere, Beaufort, variant), 26 and 25-letter
alphabets, digits dropped, key restarting at each ad (and, optionally, at each ; or ?). Scored by French
5-grams; prints the best keys. Also explicit keys from the heading (LC, LC15 -> 11 2 1 5, 15 -> 1 5)."""
import sys, itertools, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
import ngram_scoring as ng
from tele import NEW

SC = F.model("french").scores
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
seg = "seg" in sys.argv
maxL = int(sys.argv[1]) if len(sys.argv) > 1 else 3


def passages(alpha):
    out = []
    for v in NEW.values():
        parts = re.split(r"[;?]", v) if seg else [v]
        for p in parts:
            s = [alpha.index(c.upper()) for c in p if c.isalpha() and c.upper() in alpha]
            if s:
                out.append(s)
    return out


res = []
for alpha in (A26, A25):
    n = len(alpha)
    P = passages(alpha)
    for L in range(1, maxL + 1):
        for key in itertools.product(range(n), repeat=L):
            for mode in ("vig", "beau", "var"):
                tot = 0
                cnt = 0
                for s in P:
                    if mode == "vig":
                        d = [(c - key[i % L]) % n for i, c in enumerate(s)]
                    elif mode == "beau":
                        d = [(key[i % L] - c) % n for i, c in enumerate(s)]
                    else:
                        d = [(c + key[i % L]) % n for i, c in enumerate(s)]
                    txt = "".join(alpha[x] for x in d)
                    codes = ng.text_to_codes(txt)
                    if len(codes) >= 5:
                        tot += ng.ngram_total(codes, SC, 5)
                        cnt += len(codes) - 4
                res.append((tot / cnt, len(alpha), mode, key))
res.sort(reverse=True)
for r in res[:12]:
    print(round(r[0], 1), r[1:], "".join(A26[k] for k in r[3]))
