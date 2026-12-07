"""Digit-only ads signed 8471/4718/7184: test 'number = alphabet position + k' (26 and 25 letters,
forward and backward) with every segmentation of each word into numbers; best segmentation per word
by French 5-gram score + word bonus."""
import re, sys, itertools
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

ADS = {"DIA1": "811634951 0181633 821452390384 531847019 8090 1638137096473464 035454197480370", "DIA2": "824811 64805273811"}
OLD = {
    "18781214": "71818 1930 141172426 71818 1930 18212811",
    "18781227": "1372010 2811201024 191518 87 72410",
    "18790115": "1372010 1611271015 222421878189 19 15 18 87",
}
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"


def segs(w, maxn):
    if not w:
        yield []
        return
    for L in (1, 2, 3):
        if len(w) >= L:
            p = w[:L]
            if False:
                continue
            n = int(p)
            if n in M_ALLOWED:
                for rest in segs(w[L:], maxn):
                    yield [n] + rest


def mapping(alpha, k, back):
    m = {}
    for i, ch in enumerate(alpha):
        n = (len(alpha) - i if back else i + 1) + k
        m[n] = ch
    return m


results = []
M_ALLOWED = set()
for alpha in (A26, A25):
    for back in (False, True):
        for k in range(-9, 40):
            m = mapping(alpha, k, back)
            maxn = max(m)
            out = []
            total = 0
            ok = True
            for ref, t in ADS.items():
                words = []
                for w in t.split():
                    best = None
                    M_ALLOWED.clear(); M_ALLOWED.update(m)
                    for s in segs(w, maxn):
                        if all(n in m for n in s):
                            pw = "".join(m[n] for n in s)
                            sc = (3 if F.is_word(pw) else 0) + F.score(pw) / 40 if len(pw) >= 1 else 0
                            if best is None or sc > best[0]:
                                best = (sc, pw)
                    if best is None:
                        ok = False
                        words.append("#")
                    else:
                        total += best[0]
                        words.append(best[1])
                out.append(" ".join(words))
            results.append((total if ok else total - 50, len(alpha), back, k, out))
results.sort(key=lambda r: -r[0])
for r in results[:12]:
    print(round(r[0], 1), r[1], "back" if r[2] else "fwd", r[3])
    for o in r[4]:
        print("    ", o)
