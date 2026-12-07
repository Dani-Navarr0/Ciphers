"""Synthetic test: can lossy2's annealer recover a lossy map (26 letters -> 10 digits) from ~95 words of real
Figaro ad French? Replaces the ad tokens by an encoded known text, then runs the same SA."""
import sys, re, random, math, time
import numpy as np
sys.argv = [sys.argv[0], "french"] + sys.argv[1:]
src = open(__file__.replace("synth_lossy.py", "lossy2.py")).read()
head, main = src.split("if __name__")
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
rng = np.random.default_rng(7)
sizes = [3] * 6 + [2] * 4
ftrue = np.array(sum(([d] * s for d, s in enumerate(sizes)), [])); rng.shuffle(ftrue)
enc = ["".join(str(ftrue[ord(c) - 65]) for c in w) for w in sel]
print(" ".join(sel)); print(" ".join(enc))
byL = {}
for t in enc:
    byL.setdefault(len(t), []).append([int(c) for c in t])
byL = {L: np.array(v) for L, v in byL.items()}
print("true score", round(score(ftrue), 1), classes(ftrue))
t0 = time.time()
best = None
for r in range(2):
    rng = np.random.default_rng(100 + r)
    f = np.array(sum(([d] * s for d, s in enumerate(sizes)), [])); rng.shuffle(f)
    cur = score(f); b = (cur, f.copy())
    for it in range(8000):
        Tt = 10.0 * (0.3 / 10.0) ** (it / 8000)
        g = f.copy()
        if rng.random() < 0.6:
            a, c = rng.integers(26, size=2); g[a], g[c] = g[c], g[a]
        else:
            a = rng.integers(26); d = rng.integers(10)
            if (g == d).sum() >= 3:
                continue
            g[a] = d
        s = score(g)
        if s >= cur or rng.random() < math.exp((s - cur) / Tt):
            f, cur = g, s
            if cur > b[0]:
                b = (cur, f.copy())
    print("restart", r, round(b[0], 1), classes(b[1]), round(time.time() - t0), "s", flush=True)
    if best is None or b[0] > best[0]:
        best = b
print(" ".join(viterbi(best[1], [int(c) for c in w]) for w in enc))
