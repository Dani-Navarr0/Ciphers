"""A B M digit ads: read digit runs as alphabet positions (every possible split into 1- or 2-digit
numbers), letters Caesar-shifted, forward or reversed text, A = 0/1/2 or backward numbering,
26- or 25-letter alphabets. Prints the best readings by 5-gram score."""
import itertools
import re
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

ADS = {"18820304-ABM": "3an1821d10x42172u6329", "18830830-ABM": "n4r1umea18s8n861a61803y"}
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"


def splits(run):
    if not run:
        yield []
        return
    for L in (1, 2):
        if len(run) >= L:
            head = run[:L]
            if L == 2 and head[0] == "0":
                continue
            for rest in splits(run[L:]):
                yield [int(head)] + rest


best = []
for ref, ct in ADS.items():
    for rev in (False, True):
        c = ct[::-1] if rev else ct
        parts = re.findall(r"\d+|[a-z]+", c)
        runs = [p for p in parts if p[0].isdigit()]
        opts = [list(splits(r)) for r in runs]
        for alpha in (A26, A25):
            n = len(alpha)
            for k in (0, 1, 2, 3):          # number of A
                for back in (False, True):
                    for j in range(n):       # letter shift
                        letters_cache = {}
                        for combo in itertools.product(*opts):
                            out, ok, ri = [], True, 0
                            for p in parts:
                                if p[0].isdigit():
                                    for v in combo[ri]:
                                        idx = v - k
                                        if not 0 <= idx < n:
                                            ok = False
                                            break
                                        out.append(alpha[n - 1 - idx] if back else alpha[idx])
                                    ri += 1
                                    if not ok:
                                        break
                                else:
                                    for ch in p.upper():
                                        out.append(alpha[(alpha.index(ch) + j) % n] if ch in alpha else "?")
                            if not ok:
                                continue
                            t = "".join(out)
                            s = max(F.score(t, "french"), F.score(t, "english"))
                            best.append((s, ref, rev, n, k, back, j, t))
best.sort(reverse=True)
for b in best[:40]:
    print(round(b[0], 1), *b[1:])
