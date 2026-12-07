"""Skeptic test for 18770621-LABUNOW (claimed: reciprocal pairs MA GE RO LI PU TY, Polish).
1. Word hits of the claimed key in the CCT Polish list (Leipzig news, accents folded).
2. Null: 200,000 random reciprocal keys with 6 pairs -> best word-hit count.
3. Simulated annealing over ALL reciprocal keys (0-13 pairs) with a Polish quadgram model built
   from the word list (Zipf weights): real ciphertext vs 8 letter-shuffled ciphertexts
   (same letters, same word lengths). Does SA recover the claimed key on the real text, and do the
   shuffled texts reach equally good scores / word hits?"""
import math
import random
import time

DICT = r"C:\Users\daniel.navarro\Documents\Cipher-Cracker-Toolkit-CCT-\Dictionaries\polish.txt"
CT = ("Urstima arjgj nmjdorzszgj zrngczcg l dzlgclpira ur eromcta bpslmkp ilsyrw wtsimiga dr "
      "Clgblg szgsc").upper().split()       # printed digit 1 taken as l
AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

words = [w.strip().upper() for w in open(DICT, encoding="ascii", errors="ignore")]
words = [w for w in words if w.isalpha()]
WSET = set(words)

# quadgram model on "_word_" with Zipf weights (rank r -> 1/r), top 60k words
cnt = {}
for r, w in enumerate(words[:60000], 1):
    s = "_" + w + "_"
    wt = 1.0 / r
    for i in range(len(s) - 3):
        g = s[i:i + 4]
        cnt[g] = cnt.get(g, 0.0) + wt
tot = sum(cnt.values())
LOGP = {g: math.log10(v / tot) for g, v in cnt.items()}
FLOOR = math.log10((1.0 / 60000) * 0.1 / tot)   # below the rarest seen quadgram


def score_words(ws):
    s = 0.0
    for w in ws:
        t = "_" + w + "_"
        for i in range(len(t) - 3):
            s += LOGP.get(t[i:i + 4], FLOOR)
    return s


def apply(p, ws):
    return ["".join(AZ[p[AZ.index(c)]] for c in w) for w in ws]


def hits(ws):
    return sum(1 for w in ws if w in WSET)


def key_from_pairs(pairs):
    p = list(range(26))
    for a, b in pairs:
        ia, ib = AZ.index(a), AZ.index(b)
        p[ia], p[ib] = ib, ia
    return p


def pairs_of(p):
    return " ".join(AZ[i] + AZ[p[i]] for i in range(26) if p[i] > i)


claimed = key_from_pairs(["MA", "GE", "RO", "LI", "PU", "TY"])
pt = apply(claimed, CT)
print("claimed key:", pairs_of(claimed))
print("reading    :", " ".join(pt))
print(f"word hits  : {hits(pt)}/{len(pt)}   quadgram score {score_words(pt):.1f}")
print("not in list:", [w for w in pt if w not in WSET])

# 2. random 6-pair keys
rng = random.Random(1)
best = (0, None)
t0 = time.time()
for _ in range(200000):
    letters = rng.sample(range(26), 12)
    p = list(range(26))
    for i in range(0, 12, 2):
        a, b = letters[i], letters[i + 1]
        p[a], p[b] = b, a
    h = hits(apply(p, CT))
    if h > best[0]:
        best = (h, p)
print(f"\nrandom 6-pair keys (200k): best word hits {best[0]}/{len(CT)} -> {' '.join(apply(best[1], CT))}"
      f"  [{time.time() - t0:.0f}s]")


# 3. SA over involutions
def sa(ws, seed, iters=20000, T0=8.0):
    r = random.Random(seed)
    p = list(range(26))
    cur = score_words(apply(p, ws))
    bestp, bests = p[:], cur
    for it in range(iters):
        T = T0 * (1 - it / iters) + 0.05
        a, b = r.sample(range(26), 2)
        q = p[:]
        pa, pb = q[a], q[b]
        was_pair = (pa == b)
        q[pa] = pa; q[a] = a
        q[pb] = pb; q[b] = b
        if not was_pair:
            q[a], q[b] = b, a
        s = score_words(apply(q, ws))
        if s >= cur or r.random() < math.exp((s - cur) / T):
            p, cur = q, s
            if cur > bests:
                bestp, bests = p[:], cur
    return bests, bestp


t0 = time.time()
real = max((sa(CT, s) for s in range(6)), key=lambda x: x[0])
print(f"\nSA real text   : score {real[0]:.1f}  hits {hits(apply(real[1], CT))}/{len(CT)}  pairs {pairs_of(real[1])}"
      f"\n                 {' '.join(apply(real[1], CT))}   [{time.time() - t0:.0f}s]")

letters = [c for w in CT for c in w]
lens = [len(w) for w in CT]
for k in range(8):
    rr = random.Random(100 + k)
    sh = letters[:]
    rr.shuffle(sh)
    ws, i = [], 0
    for L in lens:
        ws.append("".join(sh[i:i + L])); i += L
    b = max((sa(ws, 1000 * k + s) for s in range(3)), key=lambda x: x[0])
    print(f"SA shuffled {k}  : score {b[0]:.1f}  hits {hits(apply(b[1], ws))}/{len(ws)}  {' '.join(apply(b[1], ws))}")
print(f"[total {time.time() - t0:.0f}s]")
