"""Cumulative / difference / autokey tests: letter_i = f(numbers) mod L, per word restart or running."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\number-words")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import figlib as F
from shifts import ADS, words

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
for ref in (sys.argv[1].split(",") if len(sys.argv) > 1 else ADS):
    ws = words(ref)
    res = []
    for al in (A26, A25):
        L = len(al)
        for s in (1, -1):
            for k in range(L):
                for restart in (0, 1):
                    for mode in ("cum", "diff", "autokey_p"):
                        out = []
                        acc = 0
                        prev_n = 0
                        prev_p = 0
                        for w in ws:
                            if restart:
                                acc = 0; prev_n = 0; prev_p = 0
                            x = ""
                            for n in w:
                                if mode == "cum":
                                    acc += n
                                    v = s * acc + k
                                elif mode == "diff":
                                    v = s * (n - prev_n) + k
                                    prev_n = n
                                else:
                                    v = s * n + prev_p + k
                                    prev_p = v % L
                                x += al[v % L]
                            out.append(x)
                        txt = "".join(out)
                        sc = F.score(txt)
                        hits = sum(len(o) for o in out if len(o) > 1 and F.is_word(o)) / len(txt)
                        res.append((sc + 40 * hits, round(sc, 1), round(hits, 2), L, s, k, restart, mode, " ".join(out)))
    res.sort(reverse=True)
    print("==", ref)
    for r in res[:3]:
        print("  ", r)
