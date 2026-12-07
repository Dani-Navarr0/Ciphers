"""Injective (simple) substitution annealer scored by telegraphic-lexicon DP + weighted 5-gram score.
usage: python tele2.py calib|new restarts iters [w5]"""
import sys, math, random, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\LC15-late")
import figlib as F
import ngram_scoring as ng
import tele as T

AZ = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
SC = F.model("french").scores
lex = T.build_lex(True)
mode = sys.argv[1]
R = int(sys.argv[2]); ITERS = int(sys.argv[3])
W5 = float(sys.argv[4]) if len(sys.argv) > 4 else 0.02
CAL = ["TRISTEVOUSADTOUJVBDESNOUVMTENBAI", "RECLETRSTEBENTADVBMBREVBIENTPAR", "ECRIVPARPRAVVENDTADVBMBRECLET",
       "PARTLUNDCRAIGNPASECRTADVBMB", "RECLETNULCHASSPENSQTOITADFOLVBMB", "MERCLETAMIADORRENTRLUNDPARVBMB"]
if mode == "calib":
    rnd0 = random.Random(5)
    perm = list(AZ.lower())
    rnd0.shuffle(perm)
    k0 = dict(zip(AZ, perm))
    texts = ["".join(k0[c] for c in p) for p in CAL]
else:
    texts = ["".join(c for c in v if c.isalpha()) for v in T.NEW.values()]
syms = sorted(set("".join(texts)))
sidx = {c: i for i, c in enumerate(syms)}
enc = [[sidx[c] for c in t] for t in texts]
occ = [[k for k, e in enumerate(enc) if i in e] for i in range(len(syms))]


def ad_score(e, key):
    p = "".join(AZ[key[s]] for s in e)
    d = T.dp(p, lex)[0]
    g = ng.ngram_total(ng.text_to_codes(p), SC, 5)
    return d + W5 * g


def run(seed):
    rnd = random.Random(seed)
    key = list(range(26))
    rnd.shuffle(key)  # key[i] for i < len(syms) are symbol letters; rest spare
    part = [ad_score(e, key) for e in enc]
    cur = sum(part)
    best = (cur, key[:])
    T0, T1 = 8.0, 0.3
    ns = len(syms)
    for it in range(ITERS):
        Tt = T0 * (T1 / T0) ** (it / ITERS)
        i = rnd.randrange(ns)
        j = rnd.randrange(26)
        if i == j:
            continue
        key[i], key[j] = key[j], key[i]
        ch = set(occ[i]) | (set(occ[j]) if j < ns else set())
        newp = {k: ad_score(enc[k], key) for k in ch}
        new = cur + sum(newp[k] - part[k] for k in ch)
        if new >= cur or rnd.random() < math.exp((new - cur) / Tt):
            cur = new
            for k, v in newp.items():
                part[k] = v
            if cur > best[0]:
                best = (cur, key[:])
        else:
            key[i], key[j] = key[j], key[i]
    return best


t0 = time.time()
if mode == "calib":
    truth = [AZ.index(next(p for p, c in k0.items() if c == s)) for s in syms]
    truth += [l for l in range(26) if l not in truth]
    print("truth score", round(sum(ad_score(e, truth) for e in enc), 1))
res = []
for r in range(R):
    sc, key = run(r * 31337 + 1)
    res.append((sc, key))
    print("run", r, round(sc, 1), round(time.time() - t0), "s")
    for e in enc:
        p = "".join(AZ[key[s]] for s in e)
        print("    ", T.segment(p, lex)[1])
    sys.stdout.flush()
