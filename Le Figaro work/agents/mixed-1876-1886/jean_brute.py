"""18760902-Jean: try (a) letters shifted by k on 26 or 25 letters (or reversed), digits = vowels
(every permutation), a = è, f = é; score French words + 5-grams."""
import itertools, sys, string
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8")
import figlib as F

D = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries"
FR = set(x.strip().upper() for x in open(D + "\\french.txt", encoding="utf-8") if x.strip())
ct = "zaev 7q m46qn m646mvqvafv 7n 7nqfm 46qvaqscm5z"
A26 = string.ascii_lowercase
A25 = A26.replace("w", "")
res = []
for alpha in (A26, A25):
    n = len(alpha)
    for k in range(n):
        for rev in (False, True):
            lm = {}
            for i, c in enumerate(alpha):
                j = ((n - 1 - i) + k) % n if rev else (i + k) % n
                lm[c] = alpha[j].upper()
            lm["a"] = "E"; lm["f"] = "E"  # accents read as E
            for perm in itertools.permutations("AEIOUY", 4):
                dm = dict(zip("4567", perm))
                m = dict(lm); m.update(dm)
                words = ["".join(m[c] for c in w) for w in ct.split()]
                cov = sum(len(w) for w in words if w in FR)
                res.append((cov, len(alpha), k, rev, perm, " ".join(words)))
res.sort(key=lambda r: -r[0])
seen = set()
for r in res[:40]:
    print(r)
