"""Periodic Vigenere / Beaufort / variant on the 1881-82 LC15 ads (letters only, digits dropped or kept as
separators), one key for all ads, key restarting at each ad. Hill climbing on French 5-gram score."""
import sys, re, random
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

refs = ["18810816-LC15", "18810830-LC15", "18810918-LC15", "18810928-LC15", "18811018-LC15", "18820702-LC15"]
raw = [re.sub(r"^.*?15\.\s*(—\s*)?", "", a["ct"]).lower() for a in F.ads(refs)]
mode_digits = sys.argv[1] if len(sys.argv) > 1 else "drop"
A26 = "abcdefghijklmnopqrstuvwxyz"
A25 = "abcdefghijklmnopqrstuvxyz"


def prep(t, al):
    if mode_digits == "drop":
        return [c for c in t if c in al]
    return [c for c in t if c in al or c.isdigit()]  # digits occupy key positions


def dec(texts, key, al, kind):
    n = len(al)
    outs = []
    for t in texts:
        o = []
        j = 0
        for c in t:
            if c in al:
                x = al.index(c)
                k = key[j % len(key)]
                if kind == "vig":
                    y = (x - k) % n
                elif kind == "beau":
                    y = (k - x) % n
                else:
                    y = (x + k) % n
                o.append(al[y].upper())
            j += 1
        outs.append("".join(o))
    return outs


def fit(outs):
    return sum(F.score(o) * len(o) for o in outs) / sum(len(o) for o in outs)


rng = random.Random(1)
best_all = []
for al in (A26, A25):
    texts = [prep(t, al) for t in raw]
    for kind in ("vig", "beau"):
        for p in range(1, 9):
            best = (-1, None)
            for restart in range(6):
                key = [rng.randrange(len(al)) for _ in range(p)]
                cur = fit(dec(texts, key, al, kind))
                improved = True
                while improved:
                    improved = False
                    for i in range(p):
                        for v in range(len(al)):
                            if v == key[i]:
                                continue
                            k2 = key[:]; k2[i] = v
                            f = fit(dec(texts, k2, al, kind))
                            if f > cur:
                                cur, key, improved = f, k2, True
                if cur > best[0]:
                    best = (cur, key)
            outs = dec(texts, best[1], al, kind)
            best_all.append((best[0], len(al), kind, p, "".join(al[k] for k in best[1]), outs))
            print(round(best[0], 1), len(al), kind, p, "".join(al[k] for k in best[1]), outs[0], outs[3], flush=True)
best_all.sort(key=lambda r: -r[0])
for r in best_all[:5]:
    print(r[:5])
    for o in r[5]:
        print("   ", o)
