"""Per-token progressive / Vigenere-like tests. For each token, letters get shift s_i = k + d*i (i = position
in token, or position among letters only), digits are wildcards. Report dictionary hits with k,d."""
import sys
from collections import defaultdict
from common import FAM, load_words

W = load_words()
A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
bylen = defaultdict(list)
for w in W:
    bylen[len(w)].append(w)

fams = sys.argv[1].split(",")
minlen = int(sys.argv[2]) if len(sys.argv) > 2 else 5
for f in fams:
    for t in FAM[f]:
        t = t.replace(".", "")
        if len(t) < minlen:
            continue
        out = []
        for d in range(-3, 4):
            for k in range(26):
                for mode in ("pos", "letters"):
                    if d == 0 and mode == "letters":
                        continue
                    s = []
                    li = 0
                    for i, c in enumerate(t):
                        if c.isdigit():
                            s.append(c)
                        else:
                            j = i if mode == "pos" else li
                            s.append(A[(A.index(c.upper()) - k - d * j) % 26])
                            li += 1
                    for w in bylen[len(t)]:
                        dm = {}
                        ok = True
                        for c, x in zip(s, w):
                            if c.isdigit():
                                if dm.setdefault(c, x) != x or x not in "AEIOUY":
                                    ok = False
                                    break
                            elif c != x:
                                ok = False
                                break
                        if ok:
                            out.append(f"{w}(k{k},d{d},{mode})")
        print(f, t, len(out), " ".join(out[:20]))
