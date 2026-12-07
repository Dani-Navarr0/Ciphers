"""Synthetic control for numkey.py: encode real ad French with a random keyed numbering 0..25 (numbers
concatenated inside words) and check whether the same annealer recovers it."""
import sys, re, random, math, time
import numpy as np
sys.argv = [sys.argv[0], "french"]
src = open(__file__.replace("synth_numkey.py", "numkey.py")).read()
head = src.split("if __name__")[0]
exec(head)
lines = []
for line in open(os.path.join(SOLVED, "solutions_list.txt"), encoding="utf-8"):
    m = re.search(r'"(.*)"', line)
    if m and line[:4] in ("1883", "1884"):
        lines.append(F.strip_accents(re.sub(r"\[[^\]]*\]", "", m.group(1))).upper())
words = re.findall(r"[A-Z]+", " ".join(lines))
random.seed(5)
st = random.randrange(len(words) - 100)
sel = words[st:st + 98]
rng = np.random.default_rng(3)
perm = list(rng.permutation(26))           # number k -> letter perm[k]
num_of = {perm[k]: k for k in range(26)}
enc = ["".join(str(num_of[ord(c) - 65]) for c in w) for w in sel]
print(" ".join(enc)[:300])
TOK[:] = [(t, seg_options(t)) for t in enc]
true_inv = {k: perm[k] for k in range(26)}
print("true score", round(score(true_inv), 1))
t0 = time.time()
rng = np.random.default_rng(11)
p0 = list(rng.permutation(26))
inv = {NUMS[k]: p0[k] for k in range(26)}
cur = score(inv); best = (cur, dict(inv))
steps = 9000
for it in range(steps):
    Tt = 10.0 * (0.3 / 10.0) ** (it / steps)
    a, b = rng.integers(26, size=2)
    inv2 = dict(inv); inv2[NUMS[a]], inv2[NUMS[b]] = inv[NUMS[b]], inv[NUMS[a]]
    s = score(inv2)
    if s >= cur or rng.random() < math.exp((s - cur) / Tt):
        inv, cur = inv2, s
        if cur > best[0]:
            best = (cur, dict(inv))
print("found", round(best[0], 1), round(time.time() - t0), "s")
print(" ".join(best_parse(best[1], w) for w in enc))
