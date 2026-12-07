"""Skeptic checks for the claimed VESPER (18780201) and K. Y. (18780223) readings.

A. mechanical decode with the claimed keys, weekday of 23 Feb 1878, n-gram scores.
B. noise test: hill-climb an injective digit->letter map (clear letters fixed, digits may not be
   letters printed in clear) on the real token and on shuffles of the digit positions; compare best scores.
"""
import sys, random, datetime
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F
import ngram_scoring as ng

M = F.model("french")
N = 5

def sc(text):
    codes = ng.text_to_codes(text)
    return ng.ngram_total(codes, M.scores, N) / (len(codes) - N + 1)

VESPER = dict(zip("123456789", "LANDRECIS"))
KY = {"0": "D", "2": "I", "3": "O", "4": "A", "5": "U", "6": "E", "8": "M"}

def read(tok, key):
    return "".join(key.get(c, c.upper()) for c in tok)

vt = "56v8639469u8t6769t12f83"
kt = "4835 s48602 p4l r3y g4l v2tr".split()
print("A. VESPER:", read(vt, VESPER), round(sc(read(vt, VESPER)), 1))
kyp = "".join(read(t, KY) for t in kt)
print("A. KY:", " ".join(read(t, KY) for t in kt), round(sc(kyp), 1))
print("A. 23 Feb 1878 weekday:", datetime.date(1878, 2, 23).strftime("%A"))
print("A. 1 Feb 1878 weekday:", datetime.date(1878, 2, 1).strftime("%A"))
print("A. reference French sentence:", round(sc("JETAIMEETJEVIENSTEVOIRDEMAINSOIRAPRESLETHEATRE"), 1))

def climb(seq, restarts=60, iters=2500, seed=0):
    """seq: list of symbols; digits are unknown, letters fixed (upper). Injective digit map
    into letters not printed in clear in this token."""
    rnd = random.Random(seed)
    digs = sorted(set(c for c in seq if c.isdigit()))
    clear = set(c for c in seq if not c.isdigit())
    pool = [c for c in "ABCDEFGHIJKLMNOPQRSTUVXYZ" if c not in clear]  # no W, as in most ads
    best = (-1e9, None)
    for r in range(restarts):
        letters = rnd.sample(pool, len(digs))
        m = dict(zip(digs, letters))
        cur = sc("".join(m.get(c, c) for c in seq))
        T = 6.0
        for i in range(iters):
            T = 6.0 * (1 - i / iters) + 0.05
            m2 = dict(m)
            d = rnd.choice(digs)
            if rnd.random() < 0.5:
                e = rnd.choice(digs)
                m2[d], m2[e] = m2[e], m2[d]
            else:
                unused = [c for c in pool if c not in m2.values()]
                m2[d] = rnd.choice(unused)
            s2 = sc("".join(m2.get(c, c) for c in seq))
            if s2 >= cur or rnd.random() < pow(2.718, (s2 - cur) / T):
                m, cur = m2, s2
            if cur > best[0]:
                best = (cur, dict(m))
    txt = "".join(best[1].get(c, c) for c in seq)
    return best[0], txt, "".join(best[1][d] for d in digs)

def shuffle_digits(seq, rnd):
    pos = [i for i, c in enumerate(seq) if c.isdigit()]
    vals = [seq[i] for i in pos]
    rnd.shuffle(vals)
    out = list(seq)
    for i, v in zip(pos, vals):
        out[i] = v
    return out

def run(name, seq, nshuf=12):
    seq = [c.upper() if c.isalpha() else c for c in seq]
    s, t, k = climb(seq, seed=1)
    print(f"B. {name} real: best {s:.1f} {t} digits->{k}")
    rnd = random.Random(99)
    res = []
    for j in range(nshuf):
        sh = shuffle_digits(seq, rnd)
        s2, t2, k2 = climb(sh, seed=10 + j)
        res.append(s2)
        print(f"   shuffle {j}: {s2:.1f} {t2}  ({''.join(sh)})")
    print(f"   {name} shuffles: max {max(res):.1f} mean {sum(res)/len(res):.1f}")

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "both"
    if which in ("both", "vesper"):
        run("VESPER", list(vt))
    if which in ("both", "ky"):
        run("KY", list("".join(kt)))
