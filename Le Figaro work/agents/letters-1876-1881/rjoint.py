"""Joint solve of the three R ads: one mixed alphabet, each ad with its own Caesar offset (or periodic offsets),
offset applied before (A) or after (B) the mixed alphabet.
  A: plain = D[c] - s      B: plain = D[(c - s) % 26]
python rjoint.py VARIANT LANG RESTARTS STEPS [fixshifts]"""
import sys, math, random
import numpy as np
from lib import *

ADS = ["Uml lvclm bfvn nvcf mdsxvsf vt Bevc rygf vlsy ckmagbxsn",
       "jaicr vbxus ilcui vljsc blsoi vlbio magvn",
       "cmbhs igevg sombac vgvoi nvusi cvac gsrmav"]
NUMS = [[4], [2], [3, 8, 9]]

variant = sys.argv[1] if len(sys.argv) > 1 else "A"
lang = sys.argv[2] if len(sys.argv) > 2 else "french"
restarts = int(sys.argv[3]) if len(sys.argv) > 3 else 6
steps = int(sys.argv[4]) if len(sys.argv) > 4 else 100000
mode = sys.argv[5] if len(sys.argv) > 5 else "free"   # free | given | given-periodic

POW5 = np.array([26 ** 4, 26 ** 3, 26 ** 2, 26, 1], dtype=np.int64)
T = np.frombuffer(bytes(F.model(lang).scores), dtype=np.uint8).astype(np.int64)
cts = [np.array([ord(c) - 97 for c in a.lower() if c.isalpha()]) for a in ADS]


def shifts_for(k, sh):
    n = len(cts[k])
    if mode == "given-periodic":
        key = NUMS[k]
        return np.array([key[i % len(key)] for i in range(n)])
    return np.full(n, sh[k])


def plains(D, sh):
    out = []
    for k, c in enumerate(cts):
        s = shifts_for(k, sh)
        if variant == "A":
            p = (D[c] - s) % 26
        else:
            p = D[(c - s) % 26]
        out.append(p)
    return out


def score(D, sh):
    tot = 0
    for p in plains(D, sh):
        L = len(p)
        idx = sum(p[i:L - 4 + i] * POW5[i] for i in range(5))
        tot += T[idx].sum()
    return tot


rng = random.Random(7)
best_all = []
for r in range(restarts):
    D = np.arange(26)
    rng.shuffle(D)
    sh = [rng.randrange(26) for _ in range(3)] if mode == "free" else [4, 2, 3]
    cur = score(D, sh)
    best = (cur, D.copy(), list(sh))
    for st in range(steps):
        temp = 30 * (1 - st / steps) + 0.5
        if mode == "free" and rng.random() < 0.1:
            k = rng.randrange(3)
            old = sh[k]
            sh[k] = rng.randrange(26)
            new = score(D, sh)
            if new >= cur or rng.random() < math.exp((new - cur) / temp):
                cur = new
            else:
                sh[k] = old
        else:
            a, b = rng.randrange(26), rng.randrange(26)
            D[a], D[b] = D[b], D[a]
            new = score(D, sh)
            if new >= cur or rng.random() < math.exp((new - cur) / temp):
                cur = new
            else:
                D[a], D[b] = D[b], D[a]
        if cur > best[0]:
            best = (cur, D.copy(), list(sh))
    best_all.append(best)
    ps = plains(best[1], best[2])
    print(f"{best[0] / 117:.1f} shifts={best[2]} ", " | ".join("".join(chr(65 + x) for x in p) for p in ps), flush=True)
