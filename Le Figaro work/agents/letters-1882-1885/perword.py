"""For each cipher word list Caesar shifts (26 and 25 letters) and Atbash variants that give a dictionary word,
also with the word reversed. python perword.py "words ..." """
import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
from wsolve import load_dict

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
D = load_dict("french", 90000)
DE = load_dict("english", 60000)

for w in re.findall(r"[A-Za-z]+", sys.argv[1]):
    W = w.upper()
    hits = []
    for name, A in (("26", A26), ("25", A25)):
        n = len(A)
        if any(c not in A for c in W):
            continue
        for rev in (0, 1):
            X = W[::-1] if rev else W
            for s in range(n):
                p = "".join(A[(A.index(c) + s) % n] for c in X)
                for dd, tag in ((D, "fr"), (DE, "en")):
                    if p in dd and dd[p] < 40000:
                        hits.append(f"{tag}{name}{'R' if rev else ''}+{s}:{p}({dd[p]})")
                q = "".join(A[(s - A.index(c)) % n] for c in X)
                for dd, tag in ((D, "fr"), (DE, "en")):
                    if q in dd and dd[q] < 40000:
                        hits.append(f"{tag}{name}{'R' if rev else ''}atb{s}:{q}({dd[q]})")
    print(w, " ".join(hits[:14]))
