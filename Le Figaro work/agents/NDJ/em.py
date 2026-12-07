"""EM decipherment (Knight-style HMM) of the NDJ cluster with a French trigram LM.
Learns P(symbol | plaintext letter): handles simple, homophonic AND polyphonic keys.
Usage: python em.py MODE RESTARTS ITERS SEED
 MODE = A (letters only, separators ignored) | B (space/comma/period = word break) | C (space/period = break, comma ignored)
"""
import sys, re, json, os, collections, time
import numpy as np
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

MODE = sys.argv[1] if len(sys.argv) > 1 else "A"
RESTARTS = int(sys.argv[2]) if len(sys.argv) > 2 else 10
ITERS = int(sys.argv[3]) if len(sys.argv) > 3 else 120
SEED = int(sys.argv[4]) if len(sys.argv) > 4 else 0

REFS = "18790603-NDJ 18790606-NDJ 18800322 18810414 18810424 18820211 18820405 18820407-2 18820415 18820812 18830327 18831115".split()
EXTRA = os.environ.get("EXTRA", "")
if EXTRA:
    REFS += EXTRA.split(",")

def body(ref, ct):
    ct = ct.replace("N. D. J. — ", "").replace("N. D. J. ", "")
    if ref == "18820211":
        ct = ct[2:]          # drop the uncertain initial 'M'
    if ref == "18820407-2":
        ct = ct[2:]          # drop the drop-cap heading '2'
    ct = ct.replace("dnDJA", "dn")  # DJA in capitals: treated as clear signature
    ct = ct.replace(" J. ", " ")     # '061 N. J.' initials in clear
    return ct

ALPH = "ABCDEFGHIJKLMNOPQRSTUVWXYZ_"
def build_lm(with_space):
    path = os.path.join(F.NORM, "French normalization.txt")
    txt = F.strip_accents(open(path, encoding="utf-8", errors="replace").read()).upper()
    txt = re.sub(r"[^A-Z]+", " ", txt)
    V = 27 if with_space else 26
    if with_space:
        seq = [ALPH.index(c) if c != " " else 26 for c in txt]
    else:
        seq = [ALPH.index(c) for c in txt if c != " "]
    seq = np.array(seq)
    C = np.zeros((V, V, V))
    np.add.at(C, (seq[:-2], seq[1:-1], seq[2:]), 1)
    C += 0.05
    T = C / C.sum(axis=2, keepdims=True)
    return T, V

T, V = build_lm(MODE in "BC")
sepset = {"A": "", "B": " ,.;!?'", "C": " .;!?'"}[MODE]
ignore = " ,.;!?'" if MODE == "A" else ("," if MODE == "C" else "")

ads = F.ads(REFS)
seqs = []
for a in ads:
    ct = body(a["ref"], a["ct"])
    toks = []
    for ch in ct:
        if ch in sepset:
            if toks and toks[-1] != "_":
                toks.append("_")
        elif ch in ignore or ch in "—-. " or ch == "…":
            continue
        elif ch.isalnum():
            toks.append(ch.lower())
    while toks and toks[-1] == "_":
        toks.pop()
    seqs.append(toks)
syms = sorted({t for s in seqs for t in s if t != "_"})
S = len(syms) + (1 if MODE in "BC" else 0)
sidx = {s: i for i, s in enumerate(syms)}
if MODE in "BC":
    sidx["_"] = len(syms)
iseqs = [np.array([sidx[t] for t in s]) for s in seqs]
print("symbols", syms, "n", sum(len(s) for s in iseqs))

def fb(E):
    """forward-backward over all ads; returns expected counts (V,S) and loglik."""
    counts = np.zeros((V, S))
    ll = 0.0
    for seq in iseqs:
        n = len(seq)
        em = E[:, seq].T  # (n, V)
        alphas = np.zeros((n, V, V))
        scales = np.zeros(n)
        start = 26 if V == 27 else None
        if start is not None:
            a0 = np.zeros((V, V)); a0[start, :] = T[start, start, :] * em[0]
        else:
            uni = T.sum(axis=(0, 1)); uni /= uni.sum()
            a0 = np.tile(uni * em[0] / V, (V, 1))
        sc = a0.sum(); a0 /= sc; alphas[0] = a0; scales[0] = sc
        for t in range(1, n):
            a = np.einsum("ab,abc->bc", alphas[t - 1], T) * em[t][None, :]
            sc = a.sum(); a /= sc; alphas[t] = a; scales[t] = sc
        ll += np.log(scales).sum()
        beta = np.ones((V, V))
        for t in range(n - 1, -1, -1):
            g = alphas[t] * beta
            g /= g.sum()
            gc = g.sum(axis=0)  # marginal over current letter
            counts[:, seq[t]] += gc
            if t > 0:
                # beta_{t-1}[a,b] = sum_c T[a,b,c] em[t][c] beta_t[b,c] / scale_t
                beta = np.einsum("abc,bc->ab", T, em[t][None, :] * beta) / scales[t]
    return counts, ll

def viterbi(E):
    out = []
    for seq in iseqs:
        n = len(seq)
        em = np.log(E[:, seq].T + 1e-300)
        lT = np.log(T)
        if V == 27:
            d = np.full((V, V), -1e18); d[26, :] = lT[26, 26, :] + em[0]
        else:
            d = np.tile(em[0] - np.log(V), (V, 1))
        bps = []
        for t in range(1, n):
            cand = d[:, :, None] + lT  # (a,b,c)
            bp = cand.argmax(axis=0)   # (b,c) best a
            d = cand.max(axis=0) + em[t][None, :]
            bps.append(bp)
        b, c = np.unravel_index(d.argmax(), d.shape)
        path = [c, b]
        for bp in reversed(bps):
            a = bp[b, c]; path.append(a); c, b = b, a
        path = path[::-1][1:] if n > 1 else [c]
        path = path[-n:]
        out.append("".join(ALPH[i] for i in path).replace("_", " "))
    return out

rng = np.random.default_rng(SEED)
results = []
t0 = time.time()
for r in range(RESTARTS):
    E = rng.dirichlet(np.ones(S) * 0.5, size=V)
    if MODE in "BC":
        E[:, sidx["_"]] = 1e-9; E[26, :] = 1e-9; E[26, sidx["_"]] = 1.0
        E /= E.sum(axis=1, keepdims=True)
    prev = -1e18
    for it in range(ITERS):
        cnt, ll = fb(E)
        E = cnt + 1e-3
        if MODE in "BC":
            E[:, sidx["_"]] = 1e-9; E[26, :] = 1e-9; E[26, sidx["_"]] = 1.0
        E /= E.sum(axis=1, keepdims=True)
        if abs(ll - prev) < 1e-4:
            break
        prev = ll
    results.append((ll, E.copy()))
    print(f"restart {r} ll {ll:.2f} its {it} t {time.time()-t0:.0f}s", flush=True)
results.sort(key=lambda x: -x[0])
for ll, E in results[:3]:
    print("=" * 60, ll)
    # dominant letter(s) per symbol: P(letter|symbol) via counts
    cnt, _ = fb(E)
    for s, i in sidx.items():
        col = cnt[:, i]
        tot = col.sum()
        top = np.argsort(-col)[:4]
        print(s, int(round(tot)), " ".join(f"{ALPH[j]}{col[j]/tot:.2f}" for j in top if col[j] / tot > 0.05))
    for p in viterbi(E):
        print("  ", p)
np.save(f"em_best_{MODE}_{SEED}.npy", results[0][1])
