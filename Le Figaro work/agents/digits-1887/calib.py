"""Calibration: fitness of the CCT annealer on real French ad text of ~330 letters, randomly substituted."""
import random, re
from common import *
lines = []
for line in open(os.path.join(SOLVED, "solutions_list.txt"), encoding="utf-8"):
    m = re.search(r'"(.*)"', line)
    if m and line.startswith("1885") or (m and line.startswith("1886")):
        lines.append(F.strip_accents(re.sub(r"\[[^\]]*\]", "", m.group(1))).upper())
txt = " ".join(lines)
words = re.findall(r"[A-Z]+", txt)
random.seed(1)
start = random.randrange(len(words) - 120)
sel = words[start:start + 95]
pt = " ".join(sel)
print(len(pt.replace(" ", "")), pt[:300])
key = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"); random.shuffle(key)
ct = pt.translate(str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "".join(key)))
# split into 11 texts
n = len(sel) // 11 + 1
texts = [" ".join(ct.split()[i:i + n]) for i in range(0, len(sel), n)]
best = F.solve(texts, language="french", passes=2, steps=400000, letters_only=True)
for fit, k, plains, alph in best[:1]:
    print(fit); print(plains)
