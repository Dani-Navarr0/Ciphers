"""Caesar shift (26 or 25 letters) followed by columnar transposition / rail fence / reversal scan.
python colscan.py TEXT lang maxwidth shifts(comma)"""
import sys, itertools
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
import ngram_scoring as ng

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
text = "".join(c for c in F.strip_accents(sys.argv[1]).upper() if c.isalpha())
lang = sys.argv[2]
maxw = int(sys.argv[3])
shifts = [int(x) for x in sys.argv[4].split(",")]
m = F.model(lang)
sc = m.scores
N = len(text)


def score(s):
    return ng.ngram_total(bytes(A26.index(c) for c in s), sc, 5) / max(1, len(s) - 4)


def col_decrypt(ct, perm):
    """ct written in columns read in order perm (perm[k] = column index read k-th); rows filled left->right."""
    w = len(perm)
    rows = -(-len(ct) // w)
    full = len(ct) % w or w
    lens = [rows if c < full else rows - 1 for c in range(w)]
    cols = {}
    i = 0
    for c in perm:
        cols[c] = ct[i:i + lens[c]]
        i += lens[c]
    out = []
    for r in range(rows):
        for c in range(w):
            if r < len(cols[c]):
                out.append(cols[c][r])
    return "".join(out)


def col_encrypt_read(ct, perm):
    """Inverse direction: treat ct as written row-wise, read columns in perm order."""
    w = len(perm)
    return "".join(ct[c::w] for c in perm)


def rail(ct, r):
    n = len(ct)
    pattern = list(range(r)) + list(range(r - 2, 0, -1))
    idx = [pattern[i % len(pattern)] for i in range(n)]
    order = sorted(range(n), key=lambda i: (idx[i], i))
    out = [""] * n
    for k, i in enumerate(order):
        out[i] = ct[k]
    return "".join(out)


res = []
for s in shifts:
    t = "".join(A26[(A26.index(c) - s) % 26] for c in text)
    for base in (t, t[::-1]):
        res.append((score(base), s, "plain", base))
        for r in range(2, 8):
            p = rail(base, r)
            res.append((score(p), s, f"rail{r}", p))
        for w in range(2, maxw + 1):
            for perm in itertools.permutations(range(w)):
                p1 = col_decrypt(base, perm)
                p2 = col_encrypt_read(base, perm)
                res.append((score(p1), s, f"colD{perm}", p1))
                res.append((score(p2), s, f"colE{perm}", p2))
        res.sort(key=lambda x: -x[0])
        del res[200:]
res.sort(key=lambda x: -x[0])
for r in res[:15]:
    print(f"{r[0]:6.1f} sh={r[1]} {r[2]:28s} {r[3]}")
