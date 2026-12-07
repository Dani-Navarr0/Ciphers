"""Annealer on real vs shuffled Jane text; and the Jane rule applied to every numeric ad in the corpus."""
import random
import re
import sys
import time

sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def rule(n):
    if 1 <= n <= 24:
        return ALPHA[n]
    if n == 25:
        return "A"
    t = n // 10
    return "AEIOU"[t - 3] if 3 <= t <= 7 else "?"


by = {a["ref"]: a for a in F.corpus()}
b6 = by["18860906-Jane"]["ct"].rpartition("—")[0].replace("1925", "")
b8 = by["18860908-Jane"]["ct"].rpartition("—")[0].replace("1 1.46.", "11.46.", 1)
n6 = re.findall(r"\d+", b6)
n8 = re.findall(r"\d+", b8)
t6 = ".".join(n6)
t8 = ".".join(n8)

claim = "".join(rule(int(x)) for x in n6 + n8)
t0 = time.time()
real = F.solve([t6, t8], homophonic=True, passes=2, steps=600_000, digits="numbers")
print("time %.1fs" % (time.time() - t0))
fit, key, plains, alph = real[0]
got = "".join(plains).replace(" ", "")
print("REAL fit", round(fit, 1), "score", round(F.score(got), 1))
print(" ", plains[0][:120]); print(" ", plains[1][:120])
diff = sum(a != b for a, b in zip(got, claim)) if len(got) == len(claim) else None
print(" letters differing from claimed rule:", diff, "/", len(claim))
print(" claimed-rule text score:", round(F.score(claim), 1))

random.seed(7)
for i in range(3):
    s = n6 + n8
    random.shuffle(s)
    r = F.solve([".".join(s)], homophonic=True, passes=2, steps=600_000, digits="numbers")
    p = "".join(r[0][2]).replace(" ", "")
    print("SHUFFLED %d fit %.1f score %.1f  %s" % (i, r[0][0], F.score(p), p[:90]))

# Jane rule on every corpus ad that is mostly dotted numbers <= 79
print("\nJane rule over corpus (ads with >=15 numbers, all <= 79):")
rows = []
for a in F.corpus():
    ns = [int(x) for x in re.findall(r"\d+", a["ct"])]
    if len(ns) < 15 or max(ns) > 79 or a["ref"].endswith("Jane"):
        continue
    txt = "".join(rule(n) for n in ns)
    rows.append((F.score(txt.replace("?", "")), a["ref"], txt[:70]))
rows.sort(reverse=True)
for r in rows[:12]:
    print(" %.1f %s %s" % r)
