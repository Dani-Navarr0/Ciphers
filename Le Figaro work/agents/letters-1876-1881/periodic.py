"""Exhaustive periodic Vigenere / Beaufort / variant-Beaufort on 26 or 25 letters (no W), numpy 5-gram scoring.
Key running on across words (restart=False) or restarting at each word (restart=True).
python periodic.py REF maxperiod [lang]"""
import sys, itertools
import numpy as np
from lib import *

POW5 = np.array([26 ** 4, 26 ** 3, 26 ** 2, 26, 1], dtype=np.int64)
_TAB = {}


def tab(lang):
    if lang not in _TAB:
        m = F.model(lang)
        _TAB[lang] = np.frombuffer(bytes(m.scores), dtype=np.uint8).astype(np.int32)
    return _TAB[lang]


def prep(text, alpha):
    words = [w for w in text.upper().split()]
    letters, pos_in_word = [], []
    for w in words:
        j = 0
        for c in w:
            if c in alpha:
                letters.append(alpha.index(c))
                pos_in_word.append(j)
                j += 1
    return np.array(letters), np.array(pos_in_word)


def run(text, maxp=4, lang="french", top=8, chunk=40000):
    T = tab(lang)
    res = []
    for alpha in (A26, A25):
        n = len(alpha)
        a26 = np.array([ord(c) - 65 for c in alpha])
        ct, piw = prep(text, alpha)
        L = len(ct)
        if L < 6:
            continue
        for p in range(1, maxp + 1):
            for restart in (False, True):
                if restart and p == 1:
                    continue
                kidx = (piw % p) if restart else (np.arange(L) % p)
                allkeys = np.array(list(itertools.product(range(n), repeat=p)), dtype=np.int64)
                for s in range(0, len(allkeys), chunk):
                    K = allkeys[s:s + chunk]
                    ks = K[:, kidx]  # (nk, L)
                    for mode in ("vig", "beau", "var"):
                        if mode == "vig":
                            pl = (ct[None, :] - ks) % n
                        elif mode == "beau":
                            pl = (ks - ct[None, :]) % n
                        else:
                            pl = (ct[None, :] + ks) % n
                        pl26 = a26[pl]
                        idx = sum(pl26[:, i:L - 4 + i] * POW5[i] for i in range(5))
                        sc = T[idx].sum(1) / (L - 4)
                        best = np.argsort(-sc)[:top]
                        for b in best:
                            key = "".join(alpha[x] for x in K[b])
                            res.append((float(sc[b]), f"{mode}{n} p={p} restart={restart} key={key}",
                                        "".join(alpha[x] for x in pl[b])))
    res.sort(key=lambda r: -r[0])
    return res


if __name__ == "__main__":
    from enc import ENC
    ref = sys.argv[1]
    maxp = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    lang = sys.argv[3] if len(sys.argv) > 3 else "french"
    text = ENC.get(ref, ref)
    for sc, d, pl in run(text, maxp, lang)[:15]:
        print(f"{sc:6.1f} {d:40s} {pl}")
