"""18781126 under the R-1879 grid STRUCTURE with a different key: digits 1-9 = nine keyword letters,
0+digit and 00+digit = the remaining letters in alphabetical order (as in R 1879, where the 0-row is
G J L M N P Q R S and the 00-row T U V). Search the nine keyword letters/order by hill climbing
(French 5-grams). Exploratory: the constraint is strong but the key has ~9 free letters."""
import random
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

ct = "045091300108295821732161640293202610328181045902"
AL = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def parse(s):
    out, i = [], 0
    while i < len(s):
        if s[i] != "0":
            out.append(s[i]); i += 1
        elif s[i + 1] != "0":
            out.append(s[i:i + 2]); i += 2
        else:
            out.append(s[i:i + 3]); i += 3
    return out


toks = parse(ct)


def decode(first, skip):
    rest = [c for c in AL if c not in first and c not in skip]
    m = {str(d + 1): first[d] for d in range(9)}
    for j in range(9):
        if j < len(rest):
            m["0" + str(j + 1)] = rest[j]
    for j in range(9):
        if 9 + j < len(rest):
            m["00" + str(j + 1)] = rest[9 + j]
    return "".join(m.get(t, "?") for t in toks)


best_all = []
rng = random.Random(1)
for skip in ("HKX", "HKWXYZ", "KW", "W", ""):
    for restart in range(40):
        first = rng.sample(AL, 9)
        cur = decode(first, skip)
        cs = F.score(cur.replace("?", ""))
        for it in range(3000):
            f2 = list(first)
            if rng.random() < 0.5:
                i, j = rng.sample(range(9), 2)
                f2[i], f2[j] = f2[j], f2[i]
            else:
                i = rng.randrange(9)
                c = rng.choice([x for x in AL if x not in f2])
                f2[i] = c
            t = decode(f2, skip)
            s = F.score(t.replace("?", "")) - 5 * t.count("?")
            if s >= cs:
                first, cur, cs = f2, t, s
        best_all.append((cs, skip, "".join(first), cur))
best_all.sort(reverse=True)
for r in best_all[:15]:
    print(round(r[0], 1), r[1], r[2], r[3])
