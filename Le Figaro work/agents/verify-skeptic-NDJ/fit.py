"""Skeptic test for the NDJ polyphonic key: anneal a 13-pair key (26 letters split into 13 pairs, one pair
per cipher symbol) scored by batched binary Viterbi over the CCT French 5-gram model. Compare real ads vs
symbol-shuffled ads (same lengths, same symbol counts per ad).
python fit.py MODE SEED STEPS
  MODE real | shuf | claimed | holdout
"""
import sys, random, time
import numpy as np
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\NDJ")
from common import F, texts, REFS

A = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SYMS = list("1234567890ndj")
M = None


def load_model():
    global M
    m = F.model("french", 5)
    M = np.frombuffer(bytes(m.scores), dtype=np.uint8).astype(np.float32).reshape((26,) * 5)


def seqs_of(tx):
    out = []
    for ct in tx:
        s = []
        for ch in ct:
            if not ch.isalnum():
                continue
            c = ch.lower()
            if c == "o":
                c = "0"
            if c in SYMS:
                s.append(SYMS.index(c))
        out.append(s)
    return out


class Scorer:
    def __init__(self, seqs):
        self.seqs = seqs
        self.n = len(seqs)
        self.T = max(len(s) for s in seqs)
        S = np.zeros((self.n, self.T), dtype=np.int64)
        valid = np.zeros((self.n, self.T), dtype=bool)
        for i, s in enumerate(seqs):
            S[i, :len(s)] = s
            valid[i, :len(s)] = True
        self.S, self.valid = S, valid
        # 5-gram validity: window ending at t valid if t < len
        self.v5 = valid[:, 4:]
        self.n5 = int(self.v5.sum())

    def letters(self, perm):
        P = np.asarray(perm).reshape(13, 2)
        return P[self.S]                       # (n, T, 2)

    def score(self, perm, per_ad=False):
        L = self.letters(perm)
        T = self.T
        i0 = L[:, 0:T - 4, :, None, None, None, None]
        i1 = L[:, 1:T - 3, None, :, None, None, None]
        i2 = L[:, 2:T - 2, None, None, :, None, None]
        i3 = L[:, 3:T - 1, None, None, None, :, None]
        i4 = L[:, 4:T, None, None, None, None, :]
        G = M[i0, i1, i2, i3, i4]              # (n, T-4, 2,2,2,2,2)
        G = G * self.v5[:, :, None, None, None, None, None]
        V = np.zeros((self.n, 2, 2, 2, 2), dtype=np.float32)
        for t in range(T - 4):
            V = (V[:, :, :, :, :, None] + G[:, t]).max(axis=1)
        best = V.reshape(self.n, 16).max(axis=1)
        if per_ad:
            return best
        return float(best.sum()) / self.n5

    def decode(self, perm, i):
        """Viterbi path for ad i (letters)."""
        s = self.seqs[i]
        P = np.asarray(perm).reshape(13, 2)
        L = P[np.array(s)]
        n = len(s)
        V = {(): (0.0, [])}
        for t in range(n):
            nv = {}
            for st, (sc, path) in V.items():
                for b in (0, 1):
                    c = int(L[t, b])
                    ns = st + (c,)
                    add = 0.0
                    if len(ns) == 5:
                        add = float(M[ns]); ns = ns[1:]
                    if ns not in nv or nv[ns][0] < sc + add:
                        nv[ns] = (sc + add, path + [c])
            V = nv
        return "".join(A[c] for c in max(V.values(), key=lambda x: x[0])[1])


def claimed_perm():
    pairs = {"1": "EV", "2": "LT", "3": "NH", "4": "CW", "5": "IX", "6": "UF", "7": "DP", "8": "OJ",
             "9": "BQ", "0": "RG", "n": "AY", "d": "MZ", "j": "SK"}
    perm = []
    for s in SYMS:
        perm += [A.index(c) for c in pairs[s]]
    assert sorted(perm) == list(range(26))
    return perm


def anneal(sc, steps, seed, T0=3.0, T1=0.05):
    rng = random.Random(seed)
    perm = list(range(26)); rng.shuffle(perm)
    cur = sc.score(perm); best, bestp = cur, perm[:]
    for k in range(steps):
        T = T0 * (T1 / T0) ** (k / steps)
        i, j = rng.sample(range(26), 2)
        if i // 2 == j // 2:
            continue
        perm[i], perm[j] = perm[j], perm[i]
        new = sc.score(perm)
        if new >= cur or rng.random() < np.exp((new - cur) / T):
            cur = new
            if cur > best:
                best, bestp = cur, perm[:]
        else:
            perm[i], perm[j] = perm[j], perm[i]
    return best, bestp


def show_key(perm):
    P = np.asarray(perm).reshape(13, 2)
    return " ".join(f"{s}={''.join(sorted(A[P[k,0]] + A[P[k,1]]))}" for k, s in enumerate(SYMS))


if __name__ == "__main__":
    mode = sys.argv[1]
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    steps = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
    load_model()
    seqs = seqs_of(texts())
    if mode == "shuf":
        rng = random.Random(1000 + seed)
        seqs = [rng.sample(s, len(s)) for s in seqs]
    sc = Scorer(seqs)
    t = time.time()
    cs = sc.score(claimed_perm())
    print(f"symbols={sum(len(s) for s in seqs)} 5grams={sc.n5} claimed-key score={cs:.2f}  ({time.time()-t:.4f}s/eval)")
    if mode == "claimed":
        for i, r in enumerate(REFS):
            print(r, sc.decode(claimed_perm(), i))
        sys.exit()
    for rs in range(int(sys.argv[4]) if len(sys.argv) > 4 else 3):
        t = time.time()
        b, p = anneal(sc, steps, seed * 100 + rs)
        print(f"restart {rs}: best={b:.2f}  ({time.time()-t:.0f}s)  {show_key(p)}")
        for i, r in enumerate(REFS[:12]):
            print(f"   {r:12s} {sc.decode(p, i)}")
        sys.stdout.flush()


def holdout(seed, steps, shuffle=False):
    load_model()
    seqs = seqs_of(texts())
    if shuffle:
        rng = random.Random(500 + seed)
        seqs = [rng.sample(s, len(s)) for s in seqs]
    rng = random.Random(seed)
    idx = list(range(len(seqs))); rng.shuffle(idx)
    tr, te = sorted(idx[:6]), sorted(idx[6:])
    str_, ste = Scorer([seqs[i] for i in tr]), Scorer([seqs[i] for i in te])
    b, p = anneal(str_, steps, seed)
    print(f"train={[REFS[i] for i in tr]} train-score={b:.2f} held-out score={ste.score(p):.2f} "
          f"(claimed key on held-out {ste.score(claimed_perm()):.2f})  {show_key(p)}")
    for k, i in enumerate(te):
        print(f"   held-out {REFS[i]:12s} {ste.decode(p, k)}")
