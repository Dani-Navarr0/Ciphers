"""Reciprocal (involutory) substitution test on the 1881-82 LC15 ads: each cipher letter is either itself or
swapped with one partner; digits map to letters freely. Simulated annealing on French 5-gram score."""
import sys, re, random, math
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

refs = ["18810816-LC15", "18810830-LC15", "18810918-LC15", "18810928-LC15", "18811018-LC15", "18820702-LC15"]
texts = [re.sub(r"[^0-9a-z]", "", re.sub(r"^.*?15\.\s*(—\s*)?", "", a["ct"]).lower()) for a in F.ads(refs)]
L = "abcdefghijklmnopqrstuvwxyz"
digits = sorted(set("".join(texts)) - set(L))
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 0)


def decrypt(perm, dmap):
    return ["".join((perm[L.index(c)] if c in L else dmap[c]).upper() for c in t) for t in texts]


def fitness(perm, dmap):
    outs = decrypt(perm, dmap)
    return sum(F.score(o) * len(o) for o in outs) / sum(len(o) for o in outs)


best_overall = (-1, None)
for restart in range(4):
    perm = list(L)
    dmap = {d: rng.choice(L) for d in digits}
    cur = fitness(perm, dmap)
    T = 6.0
    for step in range(12000):
        p2, d2 = perm[:], dict(dmap)
        if rng.random() < 0.7:
            a, b = rng.sample(range(26), 2)
            # undo existing pairs of a and b, then pair a<->b (or unpair)
            pa, pb = L.index(p2[a]), L.index(p2[b])
            p2[a], p2[pa] = L[a], L[pa]
            p2[b], p2[pb] = L[b], L[pb]
            if rng.random() < 0.85:
                p2[a], p2[b] = L[b], L[a]
        else:
            d2[rng.choice(digits)] = rng.choice(L)
        f = fitness(p2, d2)
        if f > cur or rng.random() < math.exp((f - cur) / T):
            perm, dmap, cur = p2, d2, f
        T = max(0.3, T * 0.9996)
    if cur > best_overall[0]:
        best_overall = (cur, (perm[:], dict(dmap)))
    print(round(cur, 1), "".join(perm), dmap, flush=True)
perm, dmap = best_overall[1]
for o in decrypt(perm, dmap):
    print("   ", o)
