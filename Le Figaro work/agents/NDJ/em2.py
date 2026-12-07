"""EM with anchored initialisation (polyphonic hypothesis).
python em2.py MODE ITERS  (MODE A: letters only; C: spaces/periods = word break, commas null)
Anchors given as letter->symbol (several letters may share a symbol)."""
import sys, re, os, time
import numpy as np
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\NDJ")
from common import F, texts, REFS

MODE = sys.argv[1] if len(sys.argv) > 1 else "A"
ITERS = int(sys.argv[2]) if len(sys.argv) > 2 else 100
ANCH = dict(x.split("=") for x in (sys.argv[3] if len(sys.argv) > 3 else
            "A=n,B=9,C=4,E=1,I=5,L=2,M=d,N=3,O=8,R=0,S=j,U=6,Z=i,T=2,J=8,D=7").split(","))
ALPH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ_"


def build_lm(with_space):
    path = os.path.join(F.NORM, "French normalization.txt")
    txt = F.strip_accents(open(path, encoding="utf-8", errors="replace").read()).upper()
    txt = re.sub(r"[^A-Z]+", " ", txt)
    V = 27 if with_space else 26
    seq = [ALPH.index(c) if c != " " else 26 for c in txt] if with_space else [ALPH.index(c) for c in txt if c != " "]
    seq = np.array(seq)
    C = np.zeros((V, V, V))
    np.add.at(C, (seq[:-2], seq[1:-1], seq[2:]), 1)
    C += 0.05
    return C / C.sum(axis=2, keepdims=True), V


T, V = build_lm(MODE == "C")
seqs = []
for ct in texts():
    toks = []
    for ch in ct:
        if MODE == "C" and ch in " .;!?'":
            if toks and toks[-1] != "_":
                toks.append("_")
        elif ch.isalnum():
            toks.append(ch.lower())
    while toks and toks[-1] == "_":
        toks.pop()
    seqs.append(toks)
syms = sorted({t for s in seqs for t in s if t != "_"})
if MODE == "C":
    syms.append("_")
S = len(syms)
sidx = {s: i for i, s in enumerate(syms)}
iseqs = [np.array([sidx[t] for t in s]) for s in seqs]


def fb(E):
    counts = np.zeros((V, S)); ll = 0.0
    for seq in iseqs:
        n = len(seq); em = E[:, seq].T
        alphas = np.zeros((n, V, V)); scales = np.zeros(n)
        if V == 27:
            a0 = np.zeros((V, V)); a0[26, :] = T[26, 26, :] * em[0]
        else:
            uni = T.sum(axis=(0, 1)); uni /= uni.sum(); a0 = np.tile(uni * em[0] / V, (V, 1))
        sc = a0.sum(); alphas[0] = a0 / sc; scales[0] = sc
        for t in range(1, n):
            a = np.einsum("ab,abc->bc", alphas[t - 1], T) * em[t][None, :]
            sc = a.sum(); alphas[t] = a / sc; scales[t] = sc
        ll += np.log(scales).sum()
        beta = np.ones((V, V))
        for t in range(n - 1, -1, -1):
            g = alphas[t] * beta; g /= g.sum()
            counts[:, seq[t]] += g.sum(axis=0)
            if t > 0:
                beta = np.einsum("abc,bc->ab", T, em[t][None, :] * beta) / scales[t]
    return counts, ll


def viterbi(E):
    out = []; lT = np.log(T)
    for seq in iseqs:
        n = len(seq); em = np.log(E[:, seq].T + 1e-300)
        if V == 27:
            d = np.full((V, V), -1e18); d[26, :] = lT[26, 26, :] + em[0]
        else:
            d = np.tile(em[0] - np.log(V), (V, 1))
        bps = []
        for t in range(1, n):
            cand = d[:, :, None] + lT
            bps.append(cand.argmax(axis=0)); d = cand.max(axis=0) + em[t][None, :]
        b, c = np.unravel_index(d.argmax(), d.shape)
        path = [c, b]
        for bp in reversed(bps):
            a = bp[b, c]; path.append(a); c, b = b, a
        path = path[::-1][-n:]
        out.append("".join(ALPH[i] for i in path).replace("_", " "))
    return out


MASK = None
def fix(E):
    if MASK is not None:
        E = E * MASK + 1e-12
    if MODE == "C":
        E[:, sidx["_"]] = 1e-12; E[26, :] = 1e-12; E[26, sidx["_"]] = 1.0
    return E / E.sum(axis=1, keepdims=True)


E = np.full((V, S), 1.0 / S)
MASK = np.ones((V, S))
FREE = os.environ.get("FREE", "")   # symbols the free letters may use, e.g. "3456 0ndj"
for L, s in ANCH.items():
    MASK[ALPH.index(L)] = 0.0
    for x in s.split("/"):
        MASK[ALPH.index(L), sidx[x]] = 1.0
if FREE:
    for j in range(26):
        if ALPH[j] not in ANCH:
            MASK[j] = 0.0
            for x in FREE:
                if x in sidx: MASK[j, sidx[x]] = 1.0
rng = np.random.default_rng(int(os.environ.get("SEED", "0")))
E = rng.dirichlet(np.ones(S), size=V)
E = fix(E)
prev = -1e18
for it in range(ITERS):
    cnt, ll = fb(E)
    E = fix(cnt + 1e-4)
    if abs(ll - prev) < 1e-3:
        break
    prev = ll
print("ll", ll, "iters", it)
cnt, _ = fb(E)
print("letter -> symbol (P(sym|letter) > .15), expected count")
for j in range(26):
    row = E[j]; tot = cnt[j].sum()
    top = [f"{syms[i]}:{row[i]:.2f}" for i in np.argsort(-row)[:3] if row[i] > 0.15]
    print(ALPH[j], f"{tot:5.1f}", " ".join(top))
for t, p in zip(texts(), viterbi(E)):
    print(t); print("   ", p)
