"""Homophonic SA with spaced 5-grams + unigram KL penalty against French letter frequencies.
usage: homsa.py restarts iters lam adsel [fix]  (fix: comma list like 3=E,5=A)"""
import gzip, sys, time, math, glob, os
import numpy as np
RESTARTS = int(sys.argv[1]); ITERS = int(sys.argv[2]); LAM = float(sys.argv[3])
SEL = [int(i) for i in sys.argv[4].split(",")]
FIX = {}
if len(sys.argv) > 5 and sys.argv[5]:
    for kv in sys.argv[5].split(","):
        k, v = kv.split("=")
        FIX[k] = ord(v) - 65
base = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\N-grams\Spaces"
M = np.frombuffer(gzip.open(glob.glob(os.path.join(base, "French", "*.gz"))[0]).read(), dtype=np.uint8).astype(np.float32)
T = ["P5p5 1f6o3 v5pl4fa g8l1 eg81z3g3 p 85g g1nfi3co5o p7di2 3p3v g7u3 g1p3go 6i5p5a f8v2g53 fgo1l3ov 1l2 p1u1o53o",
     "P5p5 i3ov5 beo g1p3go gei7cao 1ge1 v5 p fez g8l1pu1 3v5ps51 cie 1 f2 pv2g53 1l2 p1u1o53o p3v g7u3 8s p3go",
     "P5P5 MGLEJ VEL2 MV3C6I2G8L1 I3ML3 L3SI2 GEP3P9F5 OSF8I15P G8S3CO5 S5SF3Z5O 6C8SP3GO 3VCLESI3I3 F3M1BP8"]
T = [T[i] for i in SEL]
words = [w for t in T for w in t.lower().split()]
syms = sorted(set("".join(words)))
S = len(syms); sidx = {c: i for i, c in enumerate(syms)}
seq = []
for w in words:
    seq.append(-1); seq.extend(sidx[c] for c in w)
seq.append(-1); seq = np.array(seq)
cnt = np.bincount(seq[seq >= 0], minlength=S).astype(np.float64)
N = cnt.sum()
FR = np.array([7.6, 0.9, 3.3, 3.7, 14.7, 1.1, 0.9, 0.7, 7.5, 0.5, 0.1, 5.5, 3.0, 7.1, 5.4, 3.0, 1.4, 6.6, 7.9, 7.2, 6.3, 1.6, 0.1, 0.4, 0.3, 0.1])
FR = FR / FR.sum()
W = [27 ** 4, 27 ** 3, 27 ** 2, 27, 1]

def ng(key):
    c = np.append(key, 26)[seq]
    return M[c[:-4] * W[0] + c[1:-3] * W[1] + c[2:-2] * W[2] + c[3:-1] * W[3] + c[4:]].sum()

def kl(key):
    q = np.bincount(key, weights=cnt, minlength=26) / N
    m = q > 0
    return (q[m] * np.log(q[m] / FR[m])).sum()

def score(key):
    return ng(key) - LAM * 59.5 * N * kl(key)

def decode(key):
    return " ".join("".join(chr(65 + key[sidx[c]]) for c in w) for w in words)

rng = np.random.default_rng(int(time.time() * 1000) % 2**32)
free = [i for i in range(S) if syms[i] not in FIX]
res = []
for r in range(RESTARTS):
    key = rng.integers(0, 26, S)
    for k, v in FIX.items():
        if k in sidx: key[sidx[k]] = v
    cur = score(key); best, bk = cur, key.copy()
    for it in range(ITERS):
        temp = 40.0 * (1 - it / ITERS) + 0.3
        k2 = key.copy()
        if rng.random() < 0.3:
            a, b = rng.choice(free, 2, replace=False); k2[a], k2[b] = k2[b], k2[a]
        else:
            k2[rng.choice(free)] = rng.integers(0, 26)
        s2 = score(k2)
        if s2 >= cur or rng.random() < math.exp((s2 - cur) / temp):
            key, cur = k2, s2
            if cur > best: best, bk = cur, key.copy()
    res.append((best, bk))
    print(f"r{r} {best:.0f} ng={ng(bk):.0f} kl={kl(bk):.3f}", decode(bk)[:170], flush=True)
res.sort(key=lambda x: -x[0])
b, k = res[0]
print(" ".join(f"{syms[i]}={chr(65+k[i])}" for i in range(S)))
print(decode(k))
