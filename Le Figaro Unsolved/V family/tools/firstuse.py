"""Does a code word's slot follow the order in which it first appears in the ads? (book built during use?)
python -I firstuse.py v_ads.txt [perms]"""
import re, sys, random
CONS = "bcdfgjklmnprstvxz"
STEMS = {"lar": r"lar([%s])o", "dri": r"dri([%s])[oa]", "fra": r"fra([%s])as?", "mi": r"mi([%s])o",
         "er": r"er([%s])o", "fle": r"fle([%s])os?", "gal": r"gal([%s])[ao]", "nu": r"nu([%s])a"}
ads = [l.split("|", 1) for l in open(sys.argv[1], encoding="utf8")]
first = {}
pos = 0
for ref, text in ads:
    for w in text.split():
        w = w.strip(".,;:!?—-").lower().replace("é", "e")
        for st, pat in STEMS.items():
            m = re.fullmatch(pat % CONS, w)
            if m:
                first.setdefault((st, m.group(1)), pos)
        pos += 1
def spearman(xs, ys):
    n = len(xs)
    rx = {v: i for i, v in enumerate(sorted(range(n), key=lambda i: xs[i]))}
    ry = {v: i for i, v in enumerate(sorted(range(n), key=lambda i: ys[i]))}
    d = sum((rx[i] - ry[i]) ** 2 for i in range(n))
    return 1 - 6 * d / (n * (n * n - 1))
groups = {}
for (st, c), p in first.items():
    groups.setdefault(st, []).append((CONS.index(c) + 1, p))
tot = 0.0
for st, g in sorted(groups.items()):
    if len(g) < 5: continue
    r = spearman([s for s, _ in g], [p for _, p in g]); tot += r
    print(f"{st:4} entries {len(g):2}  spearman(slot, first-use) = {r:+.2f}")
perms = int(sys.argv[2]) if len(sys.argv) > 2 else 20000
rng = random.Random(1); hits = 0
for _ in range(perms):
    s = 0.0
    for st, g in groups.items():
        if len(g) < 5: continue
        sl = [x for x, _ in g]; rng.shuffle(sl)
        s += spearman(sl, [p for _, p in g])
    hits += s >= tot
print(f"sum of rho = {tot:+.2f}; one-sided permutation p(sum >= obs) = {hits / perms:.4f} ({perms} perms)")
