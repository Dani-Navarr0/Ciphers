"""Simulated annealing substitution solver with the French+spaces 5-gram model (word breaks used).
usage: spsa.py [lang] [restarts] [iters] [homopen] [mode]
mode: plain | revword (each cipher word reversed before solving)"""
import gzip, sys, time, math, random
import numpy as np

LANG = sys.argv[1] if len(sys.argv) > 1 else "French"
RESTARTS = int(sys.argv[2]) if len(sys.argv) > 2 else 10
ITERS = int(sys.argv[3]) if len(sys.argv) > 3 else 60000
HOMPEN = float(sys.argv[4]) if len(sys.argv) > 4 else 3.0
MODE = sys.argv[5] if len(sys.argv) > 5 else "plain"

base = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\N-grams\Spaces"
import glob, os
path = glob.glob(os.path.join(base, LANG, "*.gz"))[0]
M = np.frombuffer(gzip.open(path).read(), dtype=np.uint8).astype(np.float32)

T = ["P5p5 1f6o3 v5pl4fa g8l1 eg81z3g3 p 85g g1nfi3co5o p7di2 3p3v g7u3 g1p3go 6i5p5a f8v2g53 fgo1l3ov 1l2 p1u1o53o",
     "P5p5 i3ov5 beo g1p3go gei7cao 1ge1 v5 p fez g8l1pu1 3v5ps51 cie 1 f2 pv2g53 1l2 p1u1o53o p3v g7u3 8s p3go",
     "P5P5 MGLEJ VEL2 MV3C6I2G8L1 I3ML3 L3SI2 GEP3P9F5 OSF8I15P G8S3CO5 S5SF3Z5O 6C8SP3GO 3VCLESI3I3 F3M1BP8"]
if len(sys.argv) > 6:
    T = [T[int(i)] for i in sys.argv[6].split(",")]
words = []
for t in T:
    for w in t.lower().split():
        if MODE == "revword":
            w = w[::-1]
        elif MODE == "swap":
            w = "".join(w[i+1] + w[i] if i + 1 < len(w) else w[i] for i in range(0, len(w), 2))
        elif MODE == "rotl":
            w = w[1:] + w[:1]
        elif MODE == "rotr":
            w = w[-1:] + w[:-1]
        elif MODE == "unrail":  # cipher = odd letters then even letters -> undo
            h = (len(w) + 1) // 2
            a, b = w[:h], w[h:]
            w = "".join(a[i] + (b[i] if i < len(b) else "") for i in range(h))
        elif MODE == "rail":  # plain = cipher's odd positions then even positions
            w = w[0::2] + w[1::2]
        words.append(w)
syms = sorted(set("".join(words)))
S = len(syms)
sidx = {c: i for i, c in enumerate(syms)}
seq = []
for w in words:
    seq.append(-1)
    seq.extend(sidx[c] for c in w)
seq.append(-1)
seq = np.array(seq)
SP = 26
W = [27 ** 4, 27 ** 3, 27 ** 2, 27, 1]
n = len(seq)


def score(key):
    full = np.append(key, SP)  # index -1 -> space
    c = full[seq]
    idx = c[:-4] * W[0] + c[1:-3] * W[1] + c[2:-2] * W[2] + c[3:-1] * W[3] + c[4:] * W[4]
    return M[idx].sum()


def penalty(key):
    used = len(set(key.tolist()))
    return HOMPEN * (S - used)


def decode(key):
    out = []
    for w in words:
        out.append("".join(chr(65 + key[sidx[c]]) for c in w))
    return " ".join(out)

freq_order = np.array([ord(c) - 65 for c in "EASITNRULODCMPVQFBGHJXYZKW"])
rng = np.random.default_rng(int(time.time()))
best_all = []
t0 = time.time()
for r in range(RESTARTS):
    perm = rng.permutation(26); key = perm[:S].copy(); spare = list(perm[S:])
    cur = score(key) - penalty(key)
    best, bkey = cur, key.copy()
    T0 = 60.0
    for it in range(ITERS):
        temp = T0 * (1 - it / ITERS) + 0.5
        k2 = key.copy()
        if rng.random() < 0.5:
            a, b = rng.integers(0, S, 2)
            k2[a], k2[b] = k2[b], k2[a]
        else:
            j = rng.integers(0, S); u = [x for x in range(26) if x not in k2]
            if u: k2[j] = u[rng.integers(0, len(u))]
        s2 = score(k2) - penalty(k2)
        if s2 >= cur or rng.random() < math.exp((s2 - cur) / temp):
            key, cur = k2, s2
            if cur > best:
                best, bkey = cur, key.copy()
    best_all.append((best, bkey))
    print(f"restart {r} best {best:.0f} ({time.time()-t0:.0f}s)", decode(bkey)[:150], flush=True)
best_all.sort(key=lambda x: -x[0])
for b, k in best_all[:3]:
    print("\n", b, " ".join(f"{syms[i]}={chr(65+k[i])}" for i in range(S)))
    print(decode(k))
