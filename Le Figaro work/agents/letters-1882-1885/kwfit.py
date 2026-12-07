"""Find keyword-mixed alphabets consistent with known plain->cipher pairs.
python kwfit.py "B=r,C=k,..." [minhits]
Constructions: keyword then remaining letters A-Z in order (or continuing after the last keyword letter,
or the remaining letters reversed); used as cipher alphabet under plain A-Z, or as plain alphabet over
cipher A-Z; all 26 rotations; 26 and 25 (no W) letter alphabets."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

DICT = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries"
pairs = [kv.split("=") for kv in sys.argv[1].split(",")]
pairs = [(p.upper(), c.upper()) for p, c in pairs]
minhits = int(sys.argv[2]) if len(sys.argv) > 2 else len(pairs)
NW = int(sys.argv[3]) if len(sys.argv) > 3 else 30000
ALLROT = len(sys.argv) > 4 and sys.argv[4] == "all"
LANGS = sys.argv[5].split(",") if len(sys.argv) > 5 else ["french", "english"]
ALPHAS = ["ABCDEFGHIJKLMNOPQRSTUVWXYZ"] + (["ABCDEFGHIJKLMNOPQRSTUVXYZ"] if len(sys.argv) > 6 else [])


def mixed(kw, A, mode):
    seen = []
    for c in kw:
        if c in A and c not in seen:
            seen.append(c)
    if mode == 0:
        rest = list(A)
    elif mode == 1:
        st = A.index(seen[-1]) + 1
        rest = [A[(st + i) % len(A)] for i in range(len(A))]
    else:
        rest = list(reversed(A))
    for c in rest:
        if c not in seen:
            seen.append(c)
    return "".join(seen)


out = []
for lang in LANGS:
    path = f"{DICT}\\{lang}.txt"
    try:
        words = [F.strip_accents(w.strip()).upper() for w in open(path, encoding="utf-8", errors="replace")]
    except FileNotFoundError:
        continue
    words = [w for w in words if w.isalpha() and len(w) >= 3][:NW]
    for A in ALPHAS:
        n = len(A)
        if any(p not in A or c not in A for p, c in pairs):
            continue
        for w in words:
            for mode in (0, 1, 2):
                mx = mixed(w, A, mode)
                pos = {c: i for i, c in enumerate(mx)}
                for r in (range(n) if ALLROT else [0]):
                    # plain A[i] -> cipher mx[(i+r)%n]
                    h1 = sum(mx[(A.index(p) + r) % n] == c for p, c in pairs)
                    # cipher A[i] -> plain mx[(i+r)%n]  i.e. plain p at mx index j -> cipher A[(j-r)%n]
                    h2 = sum(A[(pos[p] - r) % n] == c for p, c in pairs)
                    if h1 >= minhits:
                        out.append((h1, lang, n, w, mode, r, "p->c", mx))
                    if h2 >= minhits:
                        out.append((h2, lang, n, w, mode, r, "c->p", mx))
out.sort(key=lambda x: -x[0])
for o in out[:40]:
    print(o)
print(len(out))
