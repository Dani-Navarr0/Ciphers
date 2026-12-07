"""Progressive / periodic shift tests on numbers: letter = (s*(n - k) - d*f(i)) mod L, with f = position in word,
word index, global index; plus periodic (Gronsfeld/Vigenere) keys of period 2-4 found by hill-climb."""
import sys, itertools, random
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\number-words")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import figlib as F
from shifts import ADS, words

A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"


def run(ref, only=None):
    ws = words(ref)
    flat = [(n, wi, pi) for wi, w in enumerate(ws) for pi, n in enumerate(w)]
    res = []
    for al in (A26, A25):
        L = len(al)
        for s in (1, -1):
            for k in range(L):
                for mode in ("pos", "word", "glob"):
                    for d in (1, -1, 2, -2, 3, -3):
                        out = []
                        for gi, (n, wi, pi) in enumerate(flat):
                            f = {"pos": pi, "word": wi, "glob": gi}[mode]
                            out.append(al[(s * (n - k) - d * f) % L])
                        txt = "".join(out)
                        # rebuild words
                        o, j = [], 0
                        for w in ws:
                            o.append(txt[j:j + len(w)]); j += len(w)
                        sc = F.score(txt)
                        hits = sum(len(x) for x in o if len(x) > 1 and F.is_word(x)) / len(txt)
                        res.append((sc + 40 * hits, sc, hits, len(al), s, k, mode, d, " ".join(o)))
    res.sort(reverse=True)
    print("=" * 10, ref)
    for r in res[:4]:
        print(f"{r[0]:6.1f} sc={r[1]:5.1f} hits={r[2]:.2f} L={r[3]} s={r[4]} k={r[5]} {r[6]} d={r[7]} | {r[8]}")


def periodic(ref, periods=(2, 3, 4), restart_words=False, iters=3000):
    ws = words(ref)
    best_all = []
    for al in (A26, A25):
        L = len(al)
        for s in (1, -1):
            for p in periods:
                rng = random.Random(1)
                best = None
                for rs in range(20):
                    key = [rng.randrange(L) for _ in range(p)]

                    def dec(key):
                        o = []
                        gi = 0
                        for w in ws:
                            x = ""
                            for pi, n in enumerate(w):
                                kk = key[(pi if restart_words else gi) % p]
                                x += al[(s * n - kk) % L]
                                gi += 1
                            o.append(x)
                        return o

                    def sc(key):
                        o = dec(key)
                        return F.score("".join(o)) + 40 * sum(len(x) for x in o if len(x) > 1 and F.is_word(x)) / sum(map(len, o))

                    cur = sc(key)
                    improved = True
                    while improved:
                        improved = False
                        for i in range(p):
                            for v in range(L):
                                if v == key[i]:
                                    continue
                                k2 = key[:]; k2[i] = v
                                c2 = sc(k2)
                                if c2 > cur:
                                    cur, key, improved = c2, k2, True
                    if best is None or cur > best[0]:
                        best = (cur, key, " ".join(dec(key)))
                best_all.append((best[0], len(al), s, p, best[1], best[2]))
    best_all.sort(reverse=True)
    print("== periodic", ref, "restart" if restart_words else "running")
    for r in best_all[:3]:
        print(f"  {r[0]:6.1f} L={r[1]} s={r[2]} p={r[3]} key={r[4]} | {r[5]}")


if __name__ == "__main__":
    refs = sys.argv[1].split(",") if len(sys.argv) > 1 else list(ADS)
    for ref in refs:
        run(ref)
        if len(sys.argv) > 2:
            periodic(ref)
            periodic(ref, restart_words=True)
