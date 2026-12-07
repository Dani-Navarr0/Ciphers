import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\number-words")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import figlib as F
from shifts import ADS, words
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"; A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
tests = {"18761114-DEFG": ["DEFG", "GFED"], "18770412-OPQ": ["OPQ", "QPO"], "18771006-OPQ": ["OPQ", "QPO"], "18771009-OPQ": ["OPQ", "QPO"],
         "18821010-LINETTE": ["LINETTE", "LINET"], "18790819-CHARLES": ["CHARLES"], "18930317-EG": ["EG"], "18750826-Souci": ["SOUCI"]}
for ref, keys in tests.items():
    ws = words(ref); res = []
    for kw in keys:
        for al in (A26, A25):
            L = len(al)
            for s in (1, -1):
                for off in range(L):
                    for restart in (0, 1):
                        out = []; gi = 0
                        for w in ws:
                            x = ""
                            for pi, n in enumerate(w):
                                kk = al.index(kw[(pi if restart else gi) % len(kw)])
                                x += al[(n - off - s * kk) % L]; gi += 1
                            out.append(x)
                        txt = "".join(out)
                        sc = F.score(txt); h = sum(len(o) for o in out if len(o) > 1 and F.is_word(o)) / len(txt)
                        res.append((sc + 40 * h, kw, L, s, off, restart, " ".join(out)))
    res.sort(reverse=True)
    print(ref, res[:2])
