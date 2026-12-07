"""Keyword-alphabet scan: for each dictionary word as keyword, build mixed alphabets
(keyword + rest of alphabet in order; or rest continuing after the last keyword letter),
use as plain->cipher or cipher->plain, with all 26 shifts of alignment; score decryption.
python kwscan.py "ciphertext" [lang-of-keywords] [top]"""
import sys, re
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
import ngram_scoring as ng

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
DICT = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries"


def mixed(kw, cont=False):
    seen = []
    for c in kw:
        if c not in seen:
            seen.append(c)
    if cont:
        start = A.index(seen[-1]) + 1
        rest = [A[(start + i) % 26] for i in range(26)]
    else:
        rest = list(A)
    for c in rest:
        if c not in seen:
            seen.append(c)
    return "".join(seen)


def main():
    ct = F.strip_accents(sys.argv[1]).upper()
    kwlang = sys.argv[2] if len(sys.argv) > 2 else "french"
    top = int(sys.argv[3]) if len(sys.argv) > 3 else 15
    global SHIFTS
    SHIFTS = range(26) if (len(sys.argv) > 4 and sys.argv[4] == 'all') else [0]
    nkw = int(sys.argv[5]) if len(sys.argv) > 5 else 60000
    letters = "".join(c for c in ct if c.isalpha())
    codes = [A.index(c) for c in letters]
    m = F.model("french")
    sc = m.scores
    kws = set()
    for i, w in enumerate(open(f"{DICT}\\{kwlang}.txt", encoding="utf-8", errors="replace")):
        w = F.strip_accents(w.strip()).upper()
        if w.isalpha() and len(w) >= 3:
            kws.add(w)
        if i > nkw:
            break
    res = []
    seen_alpha = set()
    for kw in kws:
        for cont in (False, True):
            mx = mixed(kw, cont)
            if mx in seen_alpha:
                continue
            seen_alpha.add(mx)
            pos = {c: i for i, c in enumerate(mx)}
            for sh in SHIFTS:
                # direction 1: plain A..Z (shifted) -> cipher mx ; decrypt: plain = A[(pos[c]-sh)%26]
                p1 = [(pos[A[c]] - sh) % 26 for c in codes]
                # direction 2: cipher A..Z -> plain mx ; plain = mx[(c+sh)%26]
                p2 = [A.index(mx[(c + sh) % 26]) for c in codes]
                for d, p in ((1, p1), (2, p2)):
                    s = ng.ngram_total(bytes(p), sc, 5) / max(1, len(p) - 4)
                    res.append((s, kw, cont, sh, d, p))
        if len(res) > 400000:
            res.sort(key=lambda r: -r[0])
            del res[2000:]
    res.sort(key=lambda r: -r[0])
    for s, kw, cont, sh, d, p in res[:top]:
        print(f"{s:6.1f} {kw:14s} cont={int(cont)} sh={sh:2d} dir={d} {''.join(A[x] for x in p)[:90]}")


if __name__ == "__main__":
    main()
