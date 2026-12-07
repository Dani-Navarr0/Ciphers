"""18800229: word-pattern search. Each cipher word must be a French dictionary word (top N by frequency);
one symbol = one letter throughout (bijective), except that the v of 'zv10989' is a free wildcard
(the hand reading needs v = H in two words and v = I in BIENTOT). Lists ALL consistent readings."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work\agents\family-leftovers")
import seg

N = int(sys.argv[1]) if len(sys.argv) > 1 else 30000
lex = seg.lexicon("french", maxrank=N)
words = [w for w in lex if w.isalpha() and len(w) <= 8]
cws = ["z80v1dh", "zv10989", "2v1h", "5031", "98d9", "s80", "i71", "s5", "5"]
WILD = {("zv10989", 1)}


def pattern_ok(cw, w):
    if len(cw) != len(w):
        return False
    m = {}
    for i, (c, p) in enumerate(zip(cw, w)):
        if (cw, i) in WILD:
            continue
        if m.setdefault(c, p) != p:
            return False
    rev = {}
    for i, (c, p) in enumerate(zip(cw, w)):
        if (cw, i) in WILD:
            continue
        if rev.setdefault(p, c) != c:
            return False
    return True


cands = {cw: [w for w in words if pattern_ok(cw, w)] for cw in cws}
cands["5"] = ["A", "Y", "O"]
for cw in cws:
    print(cw, len(cands[cw]))

sols = []


def rec(i, fwd, rev, acc):
    if i == len(cws):
        sols.append(list(acc))
        return
    cw = cws[i]
    for w in cands[cw]:
        f2, r2, ok = dict(fwd), dict(rev), True
        for j, (c, p) in enumerate(zip(cw, w)):
            if (cw, j) in WILD:
                continue
            if f2.setdefault(c, p) != p or r2.setdefault(p, c) != c:
                ok = False
                break
        if ok:
            acc.append(w)
            rec(i + 1, f2, r2, acc)
            acc.pop()


rec(0, {}, {}, [])
print("solutions:", len(sols))
score = lambda s: sum(lex[w] for w in s)
sols.sort(key=score)
for s in sols[:40]:
    d = dict(zip(cws, s))
    print(round(score(s), 1), " ".join(d[c] for c in ["2v1h", "5031", "98d9", "s80", "z80v1dh", "s5", "i71", "5", "zv10989"]))
